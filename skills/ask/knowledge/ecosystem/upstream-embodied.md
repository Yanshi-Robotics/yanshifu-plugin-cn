# 上游具身智能开源生态速查

本档案梳理与 `yanshifu` 及偃师造物开源体系紧密配合的核心上游框架、硬件基座、预训练 VLA 与仿真引擎。需要核对最新接口或参数时，优先读用户本地已安装版本源码或访问对应公开仓库。

## 一、核心框架与开源硬件基座

| 项目 / 仓库 | 定位与版本参考 | 核心注意点 |
|---|---|---|
| `huggingface/lerobot` | 具身模仿学习与 VLA 主流开源框架（课程与工具链锁定 `0.6.1` + `Python 3.12` + `LeRobotDataset v3.0`） | 跨小版本常有 CLI 与数据集 schema 变化；不要在既有项目中随意 `pip install -U lerobot` 升级破坏复现性 |
| `TheRobotStudio/SO-ARM100` | SO-100 / SO-101 开源低成本 6-DoF 桌面双臂硬件标准（第一季结构件锁定提交 `7629d2a`） | 23 件标准结构件 STL 开源可自打；注意飞特 ST-3215 三种减速比后缀不可混装 |
| `google-deepmind/mujoco` & `mujoco_menagerie` | 高精度刚体与接触物理仿真引擎及标准机器人模型库 | Sim2Real 中必须辨识真实执行器延迟、阻尼与 PD 模式（`implicit` vs `explicit`），不可只用默认参数 |

## 二、开源预训练 VLA 与具身策略基座

| 模型 / 基座 ID | 架构特点 | 接入与训练关键提示 |
|---|---|---|
| `lerobot/smolvla_base` | ~450M，SmolVLM2 视觉语言骨干 + 流匹配动作专家，支持 16 GB 单卡微调 | LeRobot `0.6.1` 原生支持；冻结视觉主干 + FP32 动作专家兼顾语言响应与精度；注意 `rename_map` 对齐 |
| `lerobot/pi05_base`（Physical Intelligence OpenPI 系） | ~3.3B，PaliGemma-3B-224 + 双向流匹配动作专家，支持 ΠGDM 实时块衔接（RTC） | 需提前申请 `google/paligemma-3b-pt-224` HF 门控；训练前必做全局 `q01`/`q99` 分位重算避免状态 `"-1"` OOD |
| `nvidia/GR00T-N1.7-3B` | ~3B，Cosmos-Reason2-2B + 扩散/流匹配头 + `new_embodiment` 投影，自带 `state_dropout_prob=0.2` | 需提前同意 `GR00T-N1.7-3B` 与 `Cosmos-Reason2-2B` 双仓 HF 门控；LeRobot `0.6.1` 直读 `v3.0`，用 `policy.base_model_path`、关 `use_flash_attention=false` 走原生 SDPA、关 `use_relative_actions=false` |
| **X-VLA**（LeRobot `xvla` 家族） | 面向跨具身形态与多任务泛化的扩展 VLA 架构 | `CosineDecayWithWarmup` 调度同样需对齐 `steps <= scheduler_decay_steps`；先核对当前 LeRobot 版本的配置字段 |
| **MolmoAct2** | 面向视觉空间推理与轨迹点先验的开源 VLA 路线 | `Lets-Build-Robots-S1-SO101/VLA/adapters/molmoact2/` 提供适配入口参考；部署前核验显存与推理帧率 |
| **OpenPI**（`Physical-Intelligence/openpi`） | Physical Intelligence 官方 JAX/PyTorch 策略代码库（π₀ / π₀.₅ / π₀-FAST） | 若直接走 OpenPI 原仓而非 LeRobot `0.6.1`，需单独对齐归一化统计量与数据转换脚本，勿混用两套预处理器 |

## 三、System 2 视觉语言大脑与本地推理后端

| 模型 / 运行时 | 典型定位 | 工程关注点 |
|---|---|---|
| `Qwen/Qwen3-VL`（如 `4B-Instruct` / `8B-Instruct`） | 轻量高性价比视觉语言大脑基座，适合任务盘点、异常监督与本地微调 | 原版 4B/8B 在特定私有工位细粒度 SKU 上易混淆（如实测仅 50% 级），针对固定工位微调后可与小脑同驻单张 16 GB 显卡 |
| **Ollama**（GGUF 本地托管） | 桌面单卡低摩擦运行量化 VLM（如 `Q4_K_M` + `F16 mmproj`） | 同卡共存 VLA 时务必限制 `num_ctx` 并监控 `/api/ps` 实际常驻显存，避免 KV Cache 挤爆小脑 |
| **多模态云端 Fast API** | 零本地显存开销的 System 2 大脑方案 | 适合本机只有 8–16 GB 显存且运行 3B 级小脑的场景；注意在途监督延迟（通常 2–4 秒）与超时降级安全逻辑 |

## 四、实用只读核验原则

上游仓库迭代快，本文件只作导航基线。当用户问到最新模型参数、新版 LeRobot 变更或某个报错时，优先检查用户虚拟环境里实际安装的包版本（如 `python -c "import lerobot; print(lerobot.__version__)"`）或只读查看对应公开仓库文档，不凭过时记忆硬猜接口名。
