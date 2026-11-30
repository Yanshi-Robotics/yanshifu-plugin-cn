# 模块 4：VLA 零食分拣与智能体抢先预习速查

> **状态声明**：本文件对应第一季模块 4（零食分拣：VLA与智能体）的**抢先预习资料**（同步自《偃师傅SO101落地指南》第八章与公开主仓）。正片尚未播出，最终集号与顺序以播出为准。**三模型 36 回合真机量化对比**与**分拣工厂里程碑 2 五组压测**均保留为 **待实测回填**，⛔ 严禁编造或推算任何未实测成功率。

## 一、公开入口与基线锁定

- **软件基线**：`LeRobot 0.6.1` + `Python 3.12` + `LeRobotDataset v3.0` + SO-101 硬件 `7629d2a`。
- **统一开源主仓**：`https://github.com/Yanshi-Robotics/Lets-Build-Robots-S1-SO101`（含 `VLA/` 全套采集、审计、训练、离线评测、System 0 安全撤退脚本，以及 `notebooks/` 下 4 份 Colab 训练模板）。
- **零食分拣工厂独立仓**：`https://github.com/Yanshi-Robotics/alice-sorting-factory`（双模前端 2D 调试台 / 3D Alice 舞台 + System 2 Harness + 本地 `vla-runtime`）。
- **首个公开推理权重**：`https://huggingface.co/yanshi-robotics/so101-smolvla-snack-sorting-v1`（`v1.0.0-best-step-015000`，`864.75 MiB`，18 条独立 `sort_dev` 离线 MAE **`2.413°`**，反事实语言探针 L1 差异 **`17.650°`**，已完成真机定性验收，纯推理开箱复现）。

## 二、三层架构与三款 VLA 横向对照

- **System 2 大脑（0.2–5 Hz）**：由后端 VLM 承担双摄盘点、语义规划与多步 ReAct 编排，拆解为 3 选 1 规范英文原子指令；⛔ 实时语音前端只做低延迟听/说/打断与急停快车道，严禁绕过 VLM 直接调用物理执行工具。
- **System 1 小脑（30 Hz）**：1 个统一 VLA 策略取代多套单任务 ACT，吃进 `top`（0°）+ `wrist`（180°）640×480@30fps 双摄 + 6 维关节角 + 1 句英文指令，输出连续动作块。
- **System 0 脊髓**：共享同一 `SOFollower` 串口句柄下的毫秒级急停锁位（`<1 ms` `SIGUSR1`）与三段式防扫撞安全撤退（`0 ms` 掉力矩窗口）。

| 对比维度 | SmolVLA | π₀.₅ | GR00T N1.7 |
|---|---|---|---|
| 精确基座 ID（LeRobot `0.6.1`） | `lerobot/smolvla_base` | `lerobot/pi05_base` | `nvidia/GR00T-N1.7-3B` |
| 规模与结构 | ~450M（冻结 SmolVLM2 视觉主干，训约 100M 动作专家，流匹配头） | ~3.3B（PaliGemma SigLIP + 双向流匹配动作专家） | ~3B（Cosmos-Reason2-2B + 扩散/流匹配头 + `new_embodiment` 投影） |
| 观测与视觉 | `n_obs_steps=1`，48 视觉 token | `n_obs_steps=1`，192 视觉格 | `n_obs_steps=1`，含 `230/256` 中心裁剪（目标留 `>= 6%` 边缘余量） |
| 注意力与 RTC | 因果块注意力；`0.6.1` `modeling_rtc.py` 不支持推理期 ΠGDM RTC | 双向块注意力，支持 ΠGDM RTC | 双向扩散/流匹配；锁定 `use_flash_attention=false` 走原生 PyTorch SDPA |
| 相机键与数据 | 云端模板常配 `--rename_map` + `empty_cameras=1` | 原生 `top`/`wrist`，零空相机；须走分位修补数据 | `0.6.1` 原生直读 `v3.0`（勿用旧 Isaac-GR00T v2 转换脚本） |
| 专属数据目录 | `smolvla-and-groot/sort_train` | `pi05/sort_train`（含 `global_quantiles_patch.json`） | `smolvla-and-groot/sort_train` |
| 16 GB 本机能力 | 可本地训（峰值 `8.06 GiB`）+ BF16 推理（`~2.4 GB`） | 仅 BF16 推理（`~7–10 GB`），训练上云 | 仅 BF16 推理（`~7.5 GB`），训练上云 |

注：LeRobot `0.6.1` 原生适配 **GR00T N1.7**；GR00T 2 尚未接入 `0.6.1` 稳定实操链路。

## 三、数据采集、三句锁死指令与清洗审计

- **主动简化**：早期 9 包乱堆直抓 `0/5` 失败 → 简化为绿垫 5 点位 × `±30°` 偏航 + 远端左/中/右 3 只固定白盒，留足 `>= 6%` 画面边距；统一预算 **90 条（72 训练 `sort_train` + 18 独立重排验证 `sort_dev`）**。
- **示教要点**：单值逆时针（CCW）翻腕防多峰平均卡死；透明袋小麻花捏实心内容物侧；录制强制 `--display_data=false` 保 30 Hz；批量开录前跑 1 条 REPLAY 诊断。
- **三条锁死英文原子指令（逐字符一致，含句末句号，严禁混写中英文或共用同一句触发 `TASK_COLLAPSE`）**：
  - 1 号左仓（棕袋果仁酥）：`Put the brown macadamia snack into the left box.`
  - 2 号中仓（绿袋南瓜仁酥）：`Put the pumpkin seed crisp into the middle box.`
  - 3 号右仓（黄袋小麻花）：`Put the yellow twist snack into the right box.`
- **四目录物理隔离（严禁混放）**：`original-dataset/`（原始只读）→ `processing/`（审计/裁剪日志）→ `smolvla-and-groot/` & `pi05/`（按模型独立派生）。
- **6 关审计与 π₀.₅ 全局分位修复**：
  - `python VLA/collection/audit_dataset.py --root <dir> --protocol snack-sorting-v1 [--target-policy smolvla-and-groot|pi05]`（检查 `v3.0`、`total_tasks >= 3`、三品帧数波动 `±15%`、有限关节值、双摄 30 fps、统计量完整性）。
  - 删坏回合：`lerobot-edit-dataset --operation.type=delete_episodes --operation.episode_indices="[...]" --push_to_hub=false`。
  - π₀.₅ 专用分位重算：`python VLA/collection/recompute_global_quantiles.py --in-root <train> --out-root <pi05_train>`（实测将单回合分位超限比从 `33.94%` 降至 `2.01%`）。

## 四、训练规律、跨显存样本步表与 Colab 模板

- **联合微调**：三品混合随机采样联合微调，禁止顺序分品微调导致灾难性遗忘。
- **在线 5 项光度增强 + 强制 `affine.weight=0.0`**：保留亮度/对比度/饱和度/色调/锐度；关闭 `RandomAffine`（防俯视固定相机引入 `2.80–3.13 cm` 手眼错位 > `2.50 cm` 包装缝隙）。⛔ 切勿在 CLI 传单键 `--dataset.image_transforms.tfs='{"affine":{"weight":0.0}}'`，否则 `draccus` 会清空其余 5 项增强；应由 `prepare_smolvla.py` / `prepare_policy.py` 生成完整 JSON 再传 `--dataset.image_transforms.enable=true`。
- **样本步守恒（`batch_size × steps` 守恒，锁定 `scheduler_decay_steps == steps` / `policy.max_steps == steps`）**：

| 模型（目标总样本步） | 16 GB 本机 | 24 GB（L4 / 4090） | 40 GB（A100） | 80 / 96 GB（A100 / H100 / G4） |
|---|---|---|---|---|
| SmolVLA（`1,280,000`，~65.3 轮） | `bs=32 × 40,000`（峰值 `8.06 GiB`，~4.6 h） | `bs=32 × 40k` 或 `64 × 20k` | `bs=64 × 20,000` | `bs=64 × 20,000`（G4 ~2.8 h；Colab A100 ~8 h） |
| π₀.₅ 1A 动作专家（`480,000`，~24.5 轮） | 显存不足（仅推理） | `bs=8 × 60,000` | `bs=16 × 30,000` | `bs=32 × 15,000`（~1.2–1.6 h；可选 1B 全参 `16 × 12,500`） |
| GR00T N1.7（`384,000`，~19.6 轮） | 显存不足（仅推理） | `bs=8 × 48,000` | `bs=16 × 24,000` | `bs=32 × 12,000`（原生 SDPA） |

- **4 份云端模板（统一主仓 `notebooks/`，选单张大显存 A100/H100/G4，勿选缺 BF16 的 T4，使用消费级 Colab CU 额度）**：
  - `smolvla_so101_train_template.ipynb`
  - `pi05_so101_colab_template.ipynb`（`google/paligemma-3b-pt-224` 门控；默认 `train_expert_only=true` 70–75% vs 窄默认 LoRA 3.6%）
  - `groot_n17_so101_colab_template.ipynb`（`GR00T-N1.7-3B` + `Cosmos-Reason2-2B` 双门控；原始基座必须传 `policy.base_model_path` 非 `pretrained_path`；`use_flash_attention=false` + `use_relative_actions=false`）
  - `vla_sorting_v2_serial_colab.ipynb`（单会话 A100 80 GB 三模型串行总控 + 4 层 Watchdog + Hub 续训 + 自动 `runtime.unassign()`）
- **三层监控**：绝不看单条训练 loss 早停，联合看训练 loss + `grad_norm` + 独立 `sort_dev` U 型误差曲线。

## 五、部署防呆、离线探针、System 0 安全撤退与四段排障

1. **跨机三项防呆**：① 清空 `config.json`（`vlm_model_name`）和 `policy_preprocessor.json`（`tokenizer_name`）中的残余训练机绝对路径；② 对齐 SmolVLA 云端 `--rename_map`；③ 确认 16 GB 显存余量。
2. **离线选点 + 语言探针**：`python VLA/evaluation/eval_dev_and_probe.py --checkpoints-root <dir> --dev-root <sort_dev> --out-dir <out>`，看 10-step ODE U 型谷底 MAE + `[16:40]` 块尾反事实语言极差/L1 `>= 3.0°`。
3. **无头真机闭环**：锁定 `strategy.type=base`、`inference.type=sync`、`--display_data=false`（防 Rerun 拖垮 30 Hz）、`return_to_initial_position=false`、`n_action_steps=10`。
4. **System 0 零掉力矩撤退**：`VLA/rollout/`（CPU 模拟测试 `python -m VLA.rollout.safe_episode_runner --mock --contract VLA/rollout/sorting_policy_contract.example.json`；真机保持 `Torque_Enable=1` 0 ms 切换：`s1_release → s2_lift（锁 shoulder_pan）→ s3_center_pan / park_rest`，绝不在半空 `disconnect()`）。
5. **真机四段排障**：选品与启动（核对 `by-path` 相机与 `--task` 句号）→ 接近与张爪（比对 `action.gripper` vs `state.gripper` 与 5 V 供电）→ 捏稳与入盒（查 `affine.weight=0.0` 与 π₀.₅ 分位）→ 卡顿摇摆（强制 `--display_data=false` + `n_action_steps=10`）。
6. **评测状态**：36 回合三模型统一对比（24 孤立单包 + 12 多包选品压力）与 `alice-sorting-factory` 里程碑 2 五组工厂压测均为**待实测回填**。
