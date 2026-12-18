# 第一季 SO-101 · VLA 零食分拣 V2、分拣工厂与乒乓球 RL 速查

本文件同步第一季模块 4（已播 EP17–EP21 + EP22–EP23 预习资料）与模块 5 公开测试台的最新验证口径，涵盖 **120 条 V2 数据集清洗整理、EP20 三模型训练调参配方、EP21 离线三门禁选点、Alice Harness 实机部署与 System 0 硬安全监督**、**`alice-sorting-factory v3.0.0`** 以及 **`PingPong-RL-Sim2Real v0.2.0`**。所有指标严格区分离线评估与物理真机测试。

## 一、EP17–EP21 与 V2 零食分拣（120 条数据 · 清洗整理 · 训练调参 · 实机部署与 S0 安全）

### 1. 基线与三条锁死英文指令
- **基线锁定**：`LeRobot 0.6.1` + `Python 3.12` + `LeRobotDataset v3.0` + SO-101 `7629d2a`。
- **任务简化与采集预算**：从 9 包混堆 `0/5` 失败收口为绿垫单包 + 远端左/中/右 3 只白盒（工作区距四边留 `>= 6%` 边距）；V2 总计采集 **120 条（96 条训练 `so101-snack-sorting-v2-train` + 24 条重摆分层验证 `so101-snack-sorting-v2-dev`，每品约 32 训 + 8 验）**；夹爪贴海绵套防滑指套，常规偏航保持 `-48°` 到 `+60°`，大角度统一顶视逆时针翻到 `+120°` 以内防双峰冲突；录制强制 `--display_data=false`。
- **三条锁死英文指令（逐字符一致，含句末句号）**：
  - 左盒（棕袋夏威夷果仁酥）：`Put the brown macadamia snack into the left box.`
  - 中盒（绿袋南瓜仁酥）：`Put the pumpkin seed crisp into the middle box.`
  - 右盒（黄袋小麻花）：`Put the yellow twist snack into the right box.`

### 2. EP19 离线 CPU 数据清洗与整理（4+2 流程与 π₀.₅ 真全局分位数）
- **原始录件只读隔离**：全程断电在电脑 CPU 上离线处理，不碰机械臂、不开显卡，所有删改、裁切和导出均写入新目录，原目录只读留档。
- **第一步清洗（4 步）**：
  1. **查硬伤删坏条**：跑 `VLA/collection/audit_dataset.py`（`--protocol snack-sorting-v1`，其他桌面任务可用 `--protocol generic`）与 `make_contact_sheet.py` 终态拼图，用 `lerobot-edit-dataset --operation.type=delete_episodes` 写入新目录剔除漏录空条、抓滑掉出、放错盒、人手入画与正反拧腕超 `155°` 红线的坏条；
  2. **无损剪裁头尾发呆帧**：跑 `trim_idle_frames.py --units deg --keep-lead 5 --keep-tail 10` 只切 Parquet 并平移视频时间戳（不重编码原视频）；120 条实录开场发呆中位数从 `34–43 帧` 降到 `5 帧`，净剪 `4,338` 帧，统计漂移 `0`（开头留 5 帧起步前导，结尾留 10 帧停稳）；
  3. **看分布图定向补录**：按顶摄空间与手腕旋转角分布图定向补空白区（小麻花定向补 7 条收齐 41 / 39 / 40，大角度翻腕 `> +55°` 占比由 `12%` 提至 `18%`）；
  4. **保留自然纠偏**：抓偏 1–3 cm 后机械臂自行微调对正并入盒的回合主动保留，切勿误删。
- **第二步整理（2 步）**：
  1. **核对英文指令与整条切分**：早期中文标签用 `relabel_dual_tasks.py --mode en_explicit` 无损派生英文副本；用 `handover_v3.py`（`declare-settings` → `select --dev-start 32` → `plan` → `verify`）按整条回合切分 `sort_train`（`96` 条 / `28,434` 帧）与 `sort_dev`（`24` 条 / `7,464` 帧），严禁按帧随机打散防 30 FPS 相邻帧泄漏；
  2. **为 π₀.₅ 重算真全局分位数**：LeRobot `0.6.1` 按条平均分位会把 `shoulder_pan` 真实行程 `[-53.2°, +30.9°]` 挤成 `[-19.8°, +8.4°]`，造成 `36.39%` 状态帧和 `34.81%` 动作帧越界，在真实样本 `ep=5 frame=152` 上直接溢出成 `-1`。跑 `recompute_global_quantiles.py` 单独派生 `datasets/vla/snack_sorting_pi05/sort_train` 后，越界率降回正常的 `2.001%`，跨训验 `35,898` 帧零 `-1` OOD（详见 `so101-guide.md` EP19）。

### 3. EP20 三模型训练调参、默认参数速配与云端长程断点恢复
- **第一步环境准备与 50 步冒烟**：优先单张大显存卡（禁拼小卡，3B 模型避开无原生 BF16 的 Colab T4）；96 条三品（32/33/31）必须混采联合微调防遗忘；开卡前 CPU 核对四项（数据目录与 `total_tasks=3`、HF 门控与写权限 `HF_TOKEN`、磁盘 `>= 120 GB` 与 HF 免费私有库 `100 GB` 上限曾实测撞到 `98.6 GB`、四类文件分目录存放）；每次换卡或改批量必先跑 50 步冒烟（显存 `<=90%`、读盘不卡、Loss 下降、第 50 步完整存盘）。
- **第二步冻结、四联动超参与默认参数速配**：
  - 冻结取舍：只训动作专家（样本 `<150` 保预训练视觉与听指令；SmolVLA 16 GB 实测 `8.06 GiB`）；80 GB 全参精度最高（π₀.₅ 冻 3 闲置词表头省 `19.6 GiB`）；24–48 GB 训 π₀.₅ 优先 `--policy.train_expert_only=true`，避 LeRobot `0.6.1` 默认 LoRA 漏层掉点。
  - 改批量四联动（LeRobot `0.6.1` 无梯度累积，按 `batch_size × steps` 总样本步核算）：① `--steps` 按反比调；② 学习率按 `sqrt(新批量/旧批量)` 缩放且手动改写 `--policy.optimizer_lr`（防顶层 `--optimizer.lr` 被预设覆盖）；③ 余弦退火锁等总步数 `--policy.scheduler_decay_steps == steps`（GR00T 为 `--policy.max_steps == steps`）；④ `--save_freq` 等距留 8–10 档交 EP21 选优。
  - 两大实测开关：坚持 FP32 主权重 + BF16 混精防纯 BF16 抹零（早期 18 条 dev 上 SmolVLA 切回 FP32 首步误差 `2.41° → 1.05°` 直降 `56.6%`，含冻结 BF16 模块禁开 `--use_amp=true`）；开 `--dataset.return_uint8=true` 将 SmolVLA 解码占比 `57.3% → 3.5%`（π₀.₅ `99.7%` 在 GPU 计算）。
  - 6 档默认参数速配（标「估算」须先过 50 步冒烟）：
    - **SmolVLA**：16 GB 专家 `32 × 40k / 1.0e-4`（实测 `8.06 GiB`，FP32 专家）；80 GB 专家 `128 × 25k / 1.4e-4`（实测 `40.41 GiB`，留 10 档）；
    - **π₀.₅**（必读全局分位派生集）：24–48 GB 专家估算 `8 × 60k (1.25e-5)` 或 `16 × 30k (1.8e-5)`；80 GB 全参 `32 × 30k / 2.5e-5`（实测 `53.78 GiB`，冻 3 闲置词表头省 `19.6 GiB`）；
    - **GR00T N1.7**（原生集）：24–40 GB 扩散头估算 `8 × 48k (5.0e-5)` 或 `32 × 25k (1.0e-4)`；80 GB 扩散头 `64 × 25k / 1.4e-4`（实测 `42.10 GiB`，SDPA + 滚删旧档）。
  - π₀.₅ 专项 4 坑与 OpenPI 5 项差异：必用 `--policy.type=pi05` + `--policy.pretrained_path=lerobot/pi05_base`（禁 `--policy.path`）、`use_relative_actions=false`、冒烟排障关 `compile_model`；详见 `../../general/policy-selection.md` 第六节。
  - 在线光度增强：仅开 5 项光度增强 + `affine.weight=0.0`（完整 5 键 JSON，通过 `VLA/training/prepare_smolvla.py` 或 `prepare_policy.py` 生成，防 CLI 单键清空其余 5 项）。
- **第三步长程训练与云端四方协同**：本机 Linux 入口为 `VLA/training/run_smolvla_v2_train.py`、`run_pi05_v2_train.py` 与 `lerobot-train`；中断后原地带 `--resume=true` 恢复全状态；云端推荐仓内 `notebooks/` 4 份模板（`vla_sorting_v2_serial_colab.ipynb` 三模型串行总控及三份单模型模板，可选配 `colab-mcp` 复用订阅算力），Colab 过夜收进单格 + `--save_checkpoint_to_hub=true`，3B 检查点单档 `35–45 GB` 传完 HF 再滚删本地旧档（本地留 `<= 2` 档，轻量状态机记 Google Drive），完训或异常自动 `runtime.unassign()` 停计费。

### 4. V2 三模型离线对照（24 条独立 `dev`，192 主帧 + 24 `f0` + 18 搬运探针帧）

| 维度 | SmolVLA V2（主力默认） | π₀.₅ V2 Full-FT（2.83B） | GR00T N1.7 V2（3B） |
|---|---|---|---|
| 公开纯推理仓（`Apache-2.0`） | `yanshi-robotics/so101-smolvla-snack-sorting-v2` | `yanshi-robotics/so101-pi05-snack-sorting-v2` | `yanshi-robotics/so101-groot-snack-sorting-v2` |
| 选定检查点 / 权重体量 | `step 17,500` · `1.024 GiB` | `step 27,000` · `12.983 GiB` | `step 12,500` · `11.713 GiB` |
| 训练配方（80 GB+） | `bs=128 × 25k`，FP32 `lm_expert` + 冻结 VLM | `bs=32 × 30k`，Full-FT + 选择性 BF16 + P5 分位 | `bs=64 × 25k`，SDPA + 冻结 VLM |
| 离线 `h15_arm5` / `t0` MAE | `4.067°` / `2.592°` | **`3.705°` / `2.309°`**（纯轨迹最低） | `5.561°` / `4.379°`（`f0=3.988°` 起步最平） |
| Do-Nothing 门禁（全 6 轴 `< 1.0×`） | **PASS**（最大 `0.980×`） | **PASS**（最大 `0.797×`，`OOD=0`） | **FAIL**（仅 `wrist_roll = 1.530×`） |
| `[16:40]` 反事实语言 `pan_spread` | **`17.002°`**（PASS） | `2.156°`（`< 3.0°` 未过，但单调 `L>M>R`） | `11.926°`（全 10 档 PASS） |
| 离线三关总评（`all_gates`） | **唯一全过（PASS）** | 语言幅值门未过 | 单轴 Do-Nothing 未过 |
| 物理真机状态 | 已在分拣工厂完成 4/4 闭环烟雾分拣（`27.1–28.3 Hz`）；45 回合三模型正式对照待实测 | 待物理真机对比实测 | 待物理真机对比实测 |

### 5. EP21 实机部署、滚动窗口与 System 0 硬安全监督
- **离线三门禁选点**：绝不按 Training Loss 或最后一档选点；用 `VLA/evaluation/eval_dev_and_probe.py` 在 24 条 `sort_dev` 上卡三项门槛（优于原地静止基线 `7.88°`、三句英文指令语言转向幅度 `>= 3°`、π₀.₅ 分位 `0` 越界），在达标档位中选 MAE 最低的 **SmolVLA `17.5k`**（`4.067°` / `17.002°`）首发上真机，若实机略抖再试邻档 `15k` 或 `20k`。
- **Alice Harness 实机部署与滚动窗口**：在 `alice-sorting-factory v3.0.0` 里按 `policies/MANIFEST.json` 跑 `make pull-policy`（跳过优化器并验 SHA-256），独立子进程 `vla-runtime/.venv` 解耦 30 Hz 推理与前端三摄预览；`auto_enter_on_pass: false` 保证串口、双摄、标定与权重全绿前绝不自动上电；滚动窗口 `n_action_steps=1` 会因每步重算（~80 ms）跌至 `11.6 Hz` 卡顿，设为 `20`（默认 `30`，单包试跑可设 `10`）配合 `fps: 30` 与 `stop_on_rest: true` 可稳在 `27–30 Hz`；待机位零掉线热切 SmolVLA（`~2.5 GB`）、π₀.₅（`~8.0 GB`）与 GR00T N1.7（`~8.5 GB`）；无 16 GB 显卡的 Windows/macOS 主机可走 `lerobot-remote-inference`。
- **System 0 四道硬保护**：① `< 1 ms` `SIGUSR1` 持位急停（锁力矩不砸桌，严禁半空调用 `SOFollower.disconnect()`）；② 物理卡阻触发 `COLLISION_HARD_LOCK` 锁死全部关节不自动松爪或回位，须人工复位；③ 分区安全释放（人手进绿垫悬停、空绿垫原位松爪、料仓上方闭爪抬高带回绿垫放稳，12 月 5 日实拍抢占 `0.04 ms`、全程 `8.55 s`、回 Rest 误差 `1.836°`）；④ 三段防扫撞回位与四档灵敏度（`relaxed` / `balanced` / `strict` / `paranoid`）；上电前先跑 `make test`（161 项）或 `VLA/rollout/test_safe_episode_runner.py` 离线验状态机。
- **跨机防呆与训练守恒**：保留 5 项光度增强 + 显式 `affine.weight=0.0`（完整 JSON）；`batch_size × steps` 守恒且锁 `scheduler_decay_steps == steps`；拉回权重先清 `config.json` / `policy_preprocessor.json` 残余绝对路径、核对 `--rename_map` 与腕摄 `180°` 翻转、跑原始 CLI 务必 `--display_data=false`。

## 二、零食分拣工厂（`alice-sorting-factory v3.0.0`）

- **异步三层架构**：`WorldStateEngine` + `5 Hz` 零显存 CPU 哨兵 + `0.5–1.5 Hz` 双摄在途 VLM 监督 + 6 个带 `world_version` CAS 的原子 ReAct 工具 + 只读 `query_run_logs`；默认无状态日志记忆模式 `stateless_logs`。
- **本地 4B System 2 大脑**：开源模型 `yanshi-robotics/alice-sys2-qwen3vl-4b-instruct-v1`（Ollama `Q4_K_M ~4.2 GiB`），离线 `Alice-Sys2-Bench v1.1`（88 例）`448px` S1 盘点 `100%`、S2 误报 `0%`、碰撞解锁违规 `0`；RTX 5070 Ti 同卡共驻 SmolVLA V2 实测盘点中位 `808.9 ms`、在途监督 `674.2 ms`。
- **System 0 安全机制**：物理卡阻触发 `COLLISION_HARD_LOCK` 锁死全部关节不自动松爪；料仓上方非碰撞异常触发 6 阶段闭爪带回绿垫放稳（实测抢占 `0.04 ms`、总耗时 `8.553 s`、回 Rest 最大误差 `1.836°`）；实时语音模型严格锁定为薄前端，绝不绕过 VLM 操臂。

## 三、模块 5 公开测试台：5 V 乒乓球平衡 Sim2Real & RL（`v0.2.0`）

- **公开仓与权重**：`Lets-Build-Robots-S1-SO101-PingPong-RL-Sim2Real` + `yanshi-robotics/so101-ppo-cn2-direct-grasp-v2-20261203`（仓库内置 760 KB 冻结 V2.1 权重）。
- **实物标定（已完成）**：原装 5 V SO-101 夹爪直夹 `118.0 g` 银河 `CN-2 CS` 球拍，5 组 30 Hz 遥操 `8,406` 帧零丢帧，5 V 动力学留出集 **`0.517°` RMSE**（较上游提升 `3.46×`），腕摄几何对齐 `IoU = 0.8965`，空拍反光误报 `0.21%`。
- **仿真闭环验证（已完成）**：V2.1 在写实夹紧 `DR=0.5` 下，轻放 `91.5%`、`15–60 mm` 低空落球 `79.5%`、24 组交互式真实弹跳仿真盲测 `79.2%`（水平拍面 `12/12` 贴拍稳态率 `100%`）。
- **开箱体验与真机红线**：无硬件即可 `uv sync && uv run so101-balance-harness` 打开 3D 交互仿真；真机需遵循 4 层护机与每通电 `3–5 分钟` 散热、`52 °C` 预警 / `58 °C` 停机 / `< 4.4 V` 欠压门禁；物理 5 V SO-101 20 轮独立放球验收待操作者亲手执行。
