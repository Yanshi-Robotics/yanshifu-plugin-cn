# 算法规约：训练配置雷区审计与训练日志精确解析（Run & Log Analysis）

> **规约性质**：本文件沉淀具身策略（重点覆盖 LeRobot `0.6.1` 及主流模仿学习/VLA 框架）在训练配置与日志中已实证的高频陷阱与解析算法，不包含写死的解析脚本。Agent 在排障或核对训练实验前，应读取用户实际的 `train_config.json`、`config.json`、`policy_preprocessor.json`、启动脚本与训练日志，按本规约现场编写最小只读检查代码。

## 一、训练配置九大已知雷区（按优先级核查）

现场脚本读取 `train_config.json`（或命令行/YAML 配置）与 `pretrained_model/config.json`，逐条核验：

### 雷区 1：`RandomAffine` 空间仿射破坏手眼标定
- **机理**：在固定俯视相机桌面抓取任务中开启 `RandomAffine`（平移/旋转/缩放图像但不同步变换关节角标签），会凭空引入数厘米级虚假手眼偏移（实测在 SO-101 俯视视野下达 `2.80–3.13 cm`，大于目标包装缝隙）。
- **判据**：`dataset.image_transforms.enable == true` 且 `tfs.affine.weight > 0` → `FAIL`。

### 雷区 2：`draccus` CLI 单键覆盖静默清空其余 5 项光度增强
- **机理**：LeRobot `0.6.1` 使用 `draccus` 解析命令行字典。若用户在 CLI 仅传入 `--dataset.image_transforms.tfs='{"affine":{"weight":0.0}}'`，整个 `tfs` 字典会被替换成只剩 `affine: 0.0` 一项，原本的亮度、对比度、饱和度、色调、锐度 5 项光度增强全部被静默清空，整个增强管线退化为恒等映射（Identity）。
- **判据**：`image_transforms.enable == true` 但 `tfs` 中 `weight > 0` 的有效变换数为 `0` → `FAIL (IDENTITY_AUGMENTATION_TRAP)`。正确做法是通过完整 JSON 配置文件同时声明 5 项光度增强与 `affine.weight = 0.0`。

### 雷区 3：视觉编码器冻结、LoRA 漏层与纯 BF16 抹零（SmolVLA / π₀.₅）
- **冻结范围取舍**：`SmolVLAConfig` 默认 `freeze_vision_encoder=True`、`train_state_proj=True`，示范 `< 150` 条时冻结视觉语言主干可保住语言跟随并大幅省显存（16 GB 实测 `8.06 GiB`）；80 GB 跑 π₀.₅ 全参时顺手冻结 3 个闲置词表头可省 `19.6 GiB`；24–48 GB 显卡在 LeRobot `0.6.1` 下训 π₀.₅ 应优先 `--policy.train_expert_only=true`，避开默认 LoRA 漏层掉点。
- **纯 BF16 抹零与 `--use_amp` 坑**：严禁用纯 BF16 存可训练权重（AdamW 后期小步幅更新会被四舍五入抹成 0；早期 18 条 dev 实测将 SmolVLA 动作专家切回 FP32 后首步误差从 `2.41°` 降到 `1.05°`，直降 `56.6%`）。SmolVLA 推荐 FP32 `lm_expert` 配合冻结视觉，π₀.₅ 推荐选择性 BF16（FP32 主权重 + BF16 混精），且模型含冻结 BF16 模块时不要手滑开 `--use_amp=true`。

### 雷区 4：`n_obs_steps >= 2` 引发历史状态 Copycat
- **机理**：`DiffusionConfig` 默认 `n_obs_steps = 2`（ACT / SmolVLA / π₀.₅ / GR00T 默认 `n_obs_steps = 1`）。多步历史状态直接把一阶速度 $s_t - s_{t-1}$ 暴露给策略，如果训练数据位置覆盖窄或来自刚性脚本，模型极易忽略图像只做运动学外推。
- **判据**：`policy.type == "diffusion"` 且 `n_obs_steps >= 2`，配合用户反映「不看图像 / 抓偏」→ 标记 `HIGH_COPYCAT_SUSPECT`，优先做视觉换图反事实探针。

### 雷区 5：`state_dropout_prob` 框架能力差异（反对拍脑袋「抹除 50% 本体」）
- **源码实证（LeRobot `0.6.1`）**：
  - 仅 **GR00T N1.7**（`policies/groot/groot_n1_7.py`）原生实现了 `state_dropout_prob = 0.2`（训练期按 20% 样本概率将 `state_features` 整条置零），且在其 `processor_groot.py` 中需检查是否被显式透传；
  - **ACT / Diffusion / SmolVLA / π₀.₅** 均无内置 `state_dropout_prob` 参数；
  - 在无多帧历史、无绝对视觉自定位的单臂抓取中，粗暴「抹除 50% 本体状态」会摧毁模型对当前机械臂所处关节角的锚定（尤其腕部和夹爪开合状态），导致动作块首步剧烈跳变甚至撞桌；即便要引入状态正则，也应先排清数据问题，再尝试轻度高斯噪声扰动或温和丢弃（如 `10%–20%`）并配对照消融。

### 雷区 6：改批量四联动遗漏、`--optimizer.lr` 静默覆盖与余弦退火错配
- **源码实证（LeRobot `0.6.1` `optim/schedulers.py` 与配置解析）**：
  - **无梯度累积**：LeRobot `0.6.1` 不支持梯度累积，单卡有效批量等于 `--batch_size`，必须按总样本步 `batch_size × steps` 守恒核算等效轮数，并在改批量时四项联动：步数按反比调、学习率按 `sqrt(B_new / B_old)` 缩放、退火步数锁等于总步数、`--save_freq` 按总步数除以 10 等距留 8–10 档；
  - **`--optimizer.lr` 静默覆盖陷阱**：启用策略预设时顶层 `--optimizer.lr` 会被静默盖掉，手动改学习率必须写 `--policy.optimizer_lr`（或通过准备脚本落盘完整配置 JSON）；
  - **`CosineDecayWithWarmupSchedulerConfig` 反向陷阱（`steps > num_decay_steps`）**：超过 `scheduler_decay_steps`（默认 `30,000`）后不会自动拉长 decay，学习率直接锁死在极低 `decay_lr`（`2.5e-6`）空转浪费算力；
  - **π₀.₅ 与 GR00T 专属键**：π₀.₅ 须用 `--policy.type=pi05` + `--policy.pretrained_path=lerobot/pi05_base`（不要用 `--policy.path` 避相机名冲突），固定桌面锁 `use_relative_actions=false`，冒烟排障先关 `compile_model`；GR00T N1.7 须同步对齐 `policy.max_steps == steps`、初次微调传 `policy.base_model_path`、锁定 `use_flash_attention=false` 与 `use_relative_actions=false`。
- **判据**：检查 `steps`、`scheduler_decay_steps`（或 `policy.max_steps`）、实际生效 `optimizer_lr`、`save_freq` 与 `batch_size × steps`；发现 `steps > scheduler_decay_steps` 或顶层 `--optimizer.lr` 未生效 → `FAIL / LR_FLOOR_LOCK_OR_OVERRIDE`；并核对换卡/改批前是否先过 50 步冒烟 4 判据（显存 `<=90%`、读盘不卡、Loss 下降、第 50 步完整存盘）。

### 雷区 7：跨机绝对路径残留与相机 `rename_map` 错位
- 检查 `pretrained_model/config.json` 中的 `vlm_model_name` / `base_model_path`，以及 `policy_preprocessor.json` 中的 `tokenizer_name` 是否残留另一台训练机的本地路径（如 `/content/...`、`/root/...`、`/workspace/...`）。
- 检查 `rename_observations_processor` 或 `input_features` 中的相机键（如 `camera1`/`camera2` vs `top`/`wrist`）是否与部署侧一致。

### 雷区 8：π₀.₅ 分位缺失与状态归一化模式错误
- 检查 `policy_preprocessor.json` 中 `observation.state` 与 `action` 的 `normalization_mapping` 是否与数据集 `meta/stats.json` 的 `q01`/`q99` 匹配；检查是否缺少 `global_quantiles_patch.json` 导致大比例状态帧被离散成 `"-1"` OOD。

### 雷区 9：HF 门控仓与多任务指令配置遗漏
- 检查是否遗漏前置 HF 门控授权（π₀.₅ 需 `google/paligemma-3b-pt-224`；GR00T N1.7 需 `nvidia/GR00T-N1.7-3B` 与 `nvidia/Cosmos-Reason2-2B` 双仓）；检查推理脚本 `--task` 字符串是否和训练集逐字符一致（含大小写与句末句号）。

## 二、`lerobot-train` 日志精确解析算法（避开 `step:19K` 舍入陷阱）

LeRobot `0.6.1` 的 `MetricsTracker.__str__` 使用 `format_big_number(self.steps)` 输出文本日志，超过 1,000 步后会把精确步数舍入成两位有效数字（例如 `19,200` 与 `19,400` 全部打印为 `step:19K`）。直接用正则抓 `step:` 画曲线会导致横坐标阶梯状堆叠和步数失真。

现场解析日志代码按以下 4 步还原精确步数与健康指标：

1. **正确切分 `\r` 进度条行**：不要只按 `\n` 拆行！`tqdm` 与控制台日志常在同一行内用 `\r` 覆盖刷新。先按 `[\r\n]+` 切分为逻辑记录，过滤空行并剥离 ANSI 转义色码（`\x1b\[[0-9;]*[A-Za-z]`）。
2. **三优先精确步数还原**：
   - **优先 1（最优）**：若存在 TensorBoard `events.out.tfevents*`、W&B `wandb-history.jsonl` 或显式 `training_state/training_step.json`，直接读取精确整数 `step`；
   - **优先 2（从 `epch` 与 `train_config.json` 反算）**：日志同时打印 `epch:<float>`（保留两位小数）与 `smpl:<big>`。已知精确总帧数 `N_frames` 与有效批大小 `B_eff = batch_size × num_processes`，先由 `step_est = round(epch * N_frames / B_eff)` 估算，再对齐 `log_freq` 整数倍（如每 200 步打一行，则第 $k$ 条日志精确步数为 `initial_step + k * log_freq`，并校验与 `step:XXK` 字符串及 `epch` 误差在容差内）；
   - **优先 3（退化提示）**：若无 `log_freq` 且无事件文件，利用 `tqdm` 进度条中的 `19200/25000` 精确分数提取步数；实在只剩 `step:19K` 时，在报告中显式标注横坐标存在舍入不确定度。
3. **关键异常指标自动检测**：
   - **NaN / Inf**：检索 `loss:nan`、`grad_n:inf` 或非有限值，立刻标出首次发生步数与前 5 条上下文；
   - **梯度尖峰（Grad Norm Spike）**：统计 `grad_n` 滚动中位数，检出超过滚动中位数 `5×` 的突发尖峰步数；
   - **数据加载 I/O 瓶颈**：提取 `data_s`（数据加载耗时）与 `updt_s`（前向反向耗时），若 `median(data_s) / median(updt_s) > 0.5` → 标记 `DATALOADER_IO_BOTTLENECK`（优先检查是否打开 `--dataset.return_uint8=true` 并配好 `num_workers`：实测 SmolVLA 开启后视频解码耗时占比从 `57.3%` 降至 `3.5%`；π₀.₅ 约 `99.7%` 在 GPU 计算，不在读盘）。
   - **长训恢复与磁盘保护核查**：检查中断恢复是否走原目录 `checkpoints/last/pretrained_model/train_config.json` + `--resume=true`（不清空目录重来）；3B 全参单档检查点 `35–45 GB`，核查是否确认传完 HF 再滚删本地旧档（本地留 `<= 2` 档，禁直写挂载 Google Drive），Colab 过夜是否收进单格且完训自动 `runtime.unassign()`。
   - **过拟合与 U 型早停信号**：若同时有独立验证集 `dev` 曲线，找出 `h15_arm5_mae` 谷底检查点；对比 `train_loss` 持续下降而 `dev_mae` 反弹的区间，给出最佳选点而非 `last`。

## 三、输出契约

现场脚本输出必须包含：① 配置文件关键字段回显（策略、步数、批大小、学习率、增强、相机键）；② 九大雷区逐项状态（`PASS / WARN / FAIL`）；③ 精确步数还原方式与训练曲线统计摘要（起止 loss、最终 loss、梯度尖峰数、`data_s/updt_s` 比、是否出现 NaN）；④ 明确下一步操作建议。
