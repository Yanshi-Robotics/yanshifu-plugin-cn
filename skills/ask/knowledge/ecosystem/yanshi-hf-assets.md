# 偃师造物 Hugging Face 公开模型与数据集档案（12 模型 + 6 数据集）

本档案收录 Hugging Face 组织 `https://huggingface.co/yanshi-robotics` 下的全部 **12 个公开模型仓库** 与 **6 个公开数据集仓库**。所有仓库 ID、协议标签与指标均已逐仓核实，严格遵守**离线指标与物理真机验收分栏**原则，绝不把离线 MAE 或仿真分数混称为真机成功率。

## 一、全部 12 个公开模型仓库

### A. 零食分拣 V2 纯推理封版策略（3 仓 · 推荐优先使用）

共享 96 条清洗训练集与 24 条分层开发集（192 主评测帧 + 24 帧 `frame 0` + 18 帧搬运段语言探针帧），零优化器冗余文件，均为 `Apache-2.0`：

| 模型仓库（`yanshi-robotics/...`） | 不可变 Release Tag | 基座与体量 | 离线 V2 Dev 核心指标（非真机） | 物理真机状态 |
|---|---|---|---|---|
| `so101-smolvla-snack-sorting-v2` | `v2.0.0-best-step-017500` | `lerobot/smolvla_base` · `1.024 GiB` | **全门禁 PASS**：`h15_arm5=4.067°` · `t0=2.592°` · `DN_max=0.980×` · `pan_spread=17.002°` | 已在 `alice-sorting-factory v2.0.2` 完成 4/4 闭环烟雾分拣（`27.1–28.3 Hz`）；45 回合三模型正式对照待实测 |
| `so101-pi05-snack-sorting-v2` | `v2.0.0-best-step-027000` | `lerobot/pi05_base` · `12.983 GiB`（2.83B Full-FT） | **纯运动误差最低**：`h15_arm5=3.705°` · `t0=2.309°` · `DN_max=0.797×` · `OOD=0`；`pan_spread=2.156°`（语言幅值门未过，但严格单调 `L>M>R`） | 待操作者物理真机对比实测（`pending_user_physical_rollout`） |
| `so101-groot-snack-sorting-v2` | `v2.0.0-best-step-012500` | `nvidia/GR00T-N1.7-3B` · `11.713 GiB` | **语言全 10 档 PASS + 起步最平顺**：`h15_arm5=5.561°` · `f0=3.988°` · `pan_spread=11.926°`；仅 `wrist_roll` DN `1.530×` 未过 | 待操作者物理真机对比实测（`pending_user_physical_rollout`） |

### B. 零食分拣 V2 训练全档检查点档案（3 仓 · 供研究 U 型选点与复现）

用于研究训练演化规律、离线 U 型选点与流式评测，均为 `Apache-2.0`：

| 模型仓库（`yanshi-robotics/...`） | 对应策略与训练配方 | 用途 |
|---|---|---|
| `so101-smolvla-sort-en3-v2-96ep-20261130` | SmolVLA V2（`bs=128 × 25k`，FP32 `lm_expert`）10 档训练检查点 | 复现 U 型选点与各步语言探针演化 |
| `so101-pi05-sort-en3-v2-96ep-20261130` | π₀.₅ V2 Full-FT（`bs=32 × 30k`，选择性 BF16）10 档训练检查点 | 研究全参微调视觉锚定与轨迹精度权衡 |
| `so101-groot-sort-en3-v2-96ep-20261130` | GR00T N1.7 V2（`bs=64 × 25k`，SDPA）10 档训练检查点 | 研究 10 档语言门禁与单轴误差演化 |

### C. System 2 视觉语言大脑、Sim2Real RL 与 NERV 运动策略（3 仓）

| 模型仓库（`yanshi-robotics/...`） | 开源协议 | 形态与配套仓 | 核心实测事实与验证边界 |
|---|---|---|---|
| `alice-sys2-qwen3vl-4b-instruct-v1` | `Apache-2.0` | 基于 `Qwen/Qwen3-VL-4B-Instruct` 微调，GGUF `Q4_K_M` + `F16 mmproj`（Ollama 约 `~4.2 GiB` 显存），配套 `alice-sorting-factory v2.0.2` | 离线 `Alice-Sys2-Bench v1.1`（88 例零泄漏）：`448px` S1 盘点 `100.0% (36/36)`、S2 误报 `0.0%`、碰撞解锁违规 `0`、开放世界 `100.0%`；RTX 5070 Ti 同卡实机实测盘点中位 `808.9 ms`、在途监督 `674.2 ms` |
| `so101-ppo-cn2-direct-grasp-v2-20261203` | `Apache-2.0` | PyTorch PPO V2 / V2.1 权重 + 单目视觉映射器（`Poly2` / `MLP`），配套 `PingPong-RL-Sim2Real v0.2.0` | 离线 MuJoCo 仿真 `DR=0.5` 轻放 `91.5%`、`15–60 mm` 低空落球 `79.5%`、24 组交互弹跳盲测 `79.2%`；物理 5 V SO-101 20 轮独立放球平衡待真机实测 |
| `g1-29dof-turn` | **`AGPL-3.0`** | Unitree G1 29-DoF ONNX 运动策略（`1.6 MB`，50 Hz，`implicit` PD），配套 `nerv` & `nerv-policies` | MuJoCo 仿真验证 `91.9°` 原地转向（`2.30 s`、`0.06 m` 漂移、`lin_cmd_deadband=0.2 m/s`）；物理 G1 真机部署为独立人工门禁轨道 |

### D. 历史 V1 零食分拣模型（3 仓 · 只读留档）

| 模型仓库（`yanshi-robotics/...`） | 开源协议 | 定位与状态 |
|---|---|---|
| `so101-smolvla-snack-sorting-v1` | `Apache-2.0` | 历史 V1 纯推理版（`v1.0.0-best-step-015000`，`864.75 MiB`，18 条 V1 dev MAE `2.413°`，语言差异 `17.650°`），**已完成真机定性验收**，现已由 V2 替代并只读保留 |
| `so101-smolvla-dual-sort-en3-72ep-20k-20261127` | `Apache-2.0` | 历史 V1 SmolVLA 72 条 20k 步训练检查点档案 |
| `so101-pi05-dual-sort-en3-72ep-15k-20261127` | `Apache-2.0` | 历史 V1 π₀.₅ 72 条 15k 步训练检查点档案 |

---

## 二、全部 6 个公开数据集仓库（`LeRobotDataset v3.0`）

> **协议准确标注**：在 Hugging Face 仓库元数据中，仅 **3 个 V2 数据集** 显式声明了 `Apache-2.0` 协议标签；**3 个 V1 历史数据集**在 HF 上未声明协议标签（引用或再分发前请以对应仓库主页最新声明为准）。

| 数据集仓库（`yanshi-robotics/...`） | HF 协议标签 | 规模与定位 | 适用模型与关键审计事实 |
|---|---|---|---|
| `so101-snack-sorting-v2-train` | `Apache-2.0` | V2 训练集（`@v2.0.0` · `96 ep` · `28,434` 帧 · 3 句锁死英文指令） | 供 **SmolVLA / GR00T N1.7** 训练；6 关审计全过，已裁剪 `4,338` 静止帧，`mean_std_drift_max=0.0` |
| `so101-snack-sorting-v2-train-pi05` | `Apache-2.0` | V2 分位修补训练集（`@v2.0.0` · `96 ep` · `28,434` 帧） | 供 **π₀.₅** 训练；全局 `q01`/`q99` OOB `2.001%`，跨训+验 `35,898` 帧 `"-1"` OOD 为 **`0`** |
| `so101-snack-sorting-v2-dev` | `Apache-2.0` | V2 独立分层开发验证集（`@v2.0.0` · `24 ep` · `7,464` 帧 · 每类 8 条） | 三模型统一离线选点与反事实语言探针基准（Do-Nothing `h15` 基线：`arm5=7.884°`、`gripper=12.874%`） |
| `so101-dual-sort-en3-72ep-20261127` | 未声明（无 license 标签） | V1 历史训练集（`72 ep` · 3 句英文指令） | 历史 V1 SmolVLA 训练留档 |
| `so101-dual-sort-en3-72ep-pi05-20261127` | 未声明（无 license 标签） | V1 历史分位修补训练集（`72 ep`） | 历史 V1 π₀.₅ 训练留档 |
| `so101-dual-sort-en3-18ep-dev-20261127` | 未声明（无 license 标签） | V1 历史验证集（`18 ep`） | 历史 V1 离线评测留档 |

---

## 三、常用只读拉取提示

- 国内网络下载 Hugging Face 资产可按需配置环境变量 `HF_ENDPOINT=https://hf-mirror.com`；
- 拉取纯推理模型后（如 `so101-smolvla-snack-sorting-v2`），请使用 `lerobot-rollout` 或 `alice-sorting-factory` 推理入口，不要误用带录盘的 `lerobot-record` 覆写数据；
- 任何模型拉取回本机部署前，请对照 `../general/eval-and-safety.md` 核对跨机路径、相机键与显存余量。
