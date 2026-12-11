# 算法规约：通用具身工作区只读探测（Workspace Probe）

> **规约性质**：本文件为纯算法与探测契约规约，不包含写死单一机器人或课程仓的固定业务代码。Agent 在调用 `yanshifu` 主入口或 `debug` / `build` / `train` / `report` 之前，应按本规约结合用户真实操作系统与目录结构，现场使用只读命令或最小只读脚本完成项目盘点。

## 一、探测目标与安全红线

1. **严格只读**：只检查目录结构、文件存在性、修改时间与小体积元数据（JSON / YAML / TOML / 日志尾行）。
2. **禁止碰硬件与大文件**：不打开任何串口、摄像头或 USB 设备；不加载 GB 级神经网络权重或解码整段视频；不执行用户仓库内的未知脚本。
3. **路径确认制**：不凭猜测锁定用户仓库；若发现多个候选项目目录，全部列出交用户确认。仅当用户明确同意记住常用目录时，才按需写入 `~/.yanshifu/project.json`（只存 `repo` 路径、可选 `profile` 与 `confirmed_at` 时间戳，支持随时忘记清除）。

## 二、项目类型识别（Profile 探测顺序）

按以下只读指纹依次判断目录类型（允许同时命中多个，按证据原样报告）：

| Profile | 关键只读指纹 | 说明 |
|---|---|---|
| `s1-so101-course` | 同时含 `Bringup/`、`Cameras/`、`Teleop/`、`Cartesian/`，或 `README.md` 提及 `Let's Build Robots` 与 `SO-101` | 第一季 SO-101 统一课程仓 |
| `alice-sorting-factory` | 含 `core-harness/`、`vla-runtime/` 与 `policies/MANIFEST.json` | 零食分拣工厂异步三层架构仓 |
| `pingpong-rl-sim2real` | 含 `real2sim/`、`rl_v2/` 与 `rl_v2/harness/` | 5 V SO-101 乒乓球平衡 RL 仓 |
| `nerv-stack` | 含 `nerv` CLI 配置、`contract.json` + `release.yaml` + `policy.onnx` 或 `tabletop-workbench` 场景 | NERV 平台、资产或策略仓 |
| `generic-lerobot` | 存在 `meta/info.json`（数据集）、`outputs/train/*/checkpoints/`（LeRobot 训练产出）或依赖 `lerobot` | 用户自建任意机器人 LeRobot 工程 |
| `generic-mujoco-rl` | 存在 `.xml` MJCF 场景、`train_ppo*.py`、`.onnx`/`.pt` 权重或 `gymnasium`/`mujoco` 依赖 | 用户自建 MuJoCo / 仿真 RL 工程 |
| `experiment-artifacts` | 存在 `metrics/`、训练日志 `.log` / `events.out.tfevents` / `wandb/` / 评测 JSON | 实验记录与待写报告目录 |

## 三、分项只读盘点算法

现场探测按以下 6 个槽位收集结构化证据（遍历目录深度默认 `max_depth <= 3`，跳过 `.git`、`node_modules`、`.venv`、`__pycache__`）：

1. **基础环境与体检报告**：
   - 检查仓内 `.venv/` 或 `pyproject.toml` / `requirements*.txt`；
   - 只读检查 `~/lerobot-doctor/` 下最新 JSON 体检报告或崩溃日志（若存在）。
2. **硬件配置与日志（只读文件）**：
   - 检查 `calibration/` 下子目录文件计数（不打开串口）；
   - 检查 `cameras.json` / `configs/cameras.json` 是否为合法 JSON，提取相机键名、分辨率、旋转角与 `by-path`/`by-id` 绑定；
   - 检查 `Teleop/logs/` 或 `logs/` 的文件数量与最新修改时间。
3. **数据集识别（严防误判缓存目录）**：
   - 仅以 `(dir / "meta" / "info.json").is_file()` 作为合法 LeRobot 数据集判据（绝不把 `~/.cache/huggingface/lerobot/` 下的 `calibration/` 或 `videos/` 误判为数据集）；
   - 支持最多 3 层嵌套扫描（兼容 `datasets/vla/<task>/sort_train` 等结构）；
   - 只读提取 `info.json` 的 `codebase_version`、`fps`、`total_episodes`、`total_frames`、`total_tasks`、`robot_type` 与相机键列表。
4. **训练输出与检查点**：
   - 扫描 `outputs/train/*` 及 `outputs/*` 中含 `checkpoints/` 的目录；
   - 列出检查点编号（如 `005000`、`015000`、`last`）及是否含 `pretrained_model/config.json`、`train_config.json`。
5. **模型包与 Notebook / 报告资产**：
   - 浅扫 `policies/`、`models/` 下含 `config.json` + `.safetensors`/`.onnx` 的策略包；
   - 扫描 `notebooks/*.ipynb` 与已有 `*.tex` / 评测汇总 JSON。
6. **同级关联仓探测**：
   - 仅向上一级检查是否存在同级关联仓（如 `alice-sorting-factory`），只报路径存在性，不越界深扫。

## 四、进度阶段推断规则

- **通用自建项目**：不套用第一季 EP 编号；改按「环境就绪 → 采数与数据集就绪 → 训练产出就绪 → 离线评估/日志就绪 → 待真机部署或实验报告」五个工程阶段汇报，并列出已观测证据。
- **第一季 SO-101 课程仓**：对照以下产物顺序推断大概阶段：
  1. 无 `.venv/` → EP3 之前（环境未建）；
  2. `calibration/{follower,leader}` 任一为空 → EP4–EP6（装配、接线或校准阶段）；
  3. `Teleop/logs/` 为空 → EP7 遥操未跑；
  4. `models/so101/` 为空 → EP8 臂模型未下；
  5. 无 `Cartesian/gamepad_map.json` → EP8–EP9 笛卡尔或手柄控制；
  6. 无 `cameras.json` → EP10–EP11 相机配置；
  7. 无合法 `meta/info.json` 数据集 → EP12 数据采集；
  8. 有数据集无 `outputs/` → EP13 ACT 训练；
  9. 有 `outputs/` 含 `finetune` → EP16 新机位微调；
  10. 检测到 `VLA/`、`datasets/vla/`（含 `sort_train`、`sort_dev` 或 `snack_sorting_pi05`）、VLA 训练输出或同级 `alice-sorting-factory/` → 模块 4（EP17–EP19 采数与清洗整理，或 VLA 训练/部署/分拣工厂联调）。

## 五、输出契约与交互原则

1. 任何阶段推断都必须附带**具体文件依据**，并以一句话交用户核对：「你现在大概在 `<阶段>`，依据是 `<文件证据>`，下一步建议 `<具体动作>`，对不对？要不要现在开始？」
2. 用户口述与磁盘证据冲突时，以用户意图为主，但必须把磁盘事实原样指出（例如：「你说已经录完数据，但 `datasets/` 下没有含 `meta/info.json` 的目录」）。
3. 首次扫描后不把整套长路线图全部倒出，只给当前最紧要的 1–2 个可执行动作。
