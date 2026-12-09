# 算法规约：电脑环境、串口硬件与报错日志诊断（Hardware & Env Logs）

> **规约性质**：本文件定义本机环境体检报告、舵机遥操日志、相机配置与标定文件的只读诊断算法及错误指纹映射，不含固定代码。Agent 排查环境或硬件故障时，先读用户真实日志和配置文件，按本规约现场编写最小只读分析命令或脚本，严禁打开串口、占相机或给电机上电。

## 一、四类只读输入资产

排查电脑、驱动、相机与机械臂问题前，先收集并只读核查四类文件：

1. **环境体检报告（`lerobot-doctor`）**：位于 `~/lerobot-doctor/` 下的最新 JSON 报告及 `logs/crash-*.log`。
2. **相机配置与标定文件**：`cameras.json` / `configs/cameras.json`、`calibration/{follower,leader}/*.json` 或 `~/.cache/huggingface/lerobot/calibration/`。
3. **遥操与运行日志**：`Teleop/logs/`、应用运行日志、以及完整终端 Traceback 原文。
4. **只读系统状态**：操作系统版本、Python 与虚拟环境路径、`pip list`（核对 `lerobot`、`torch`、`torchvision`、`av`、`pyarrow`）以及 `nvidia-smi`。

## 二、分项只读诊断算法

### 1. `lerobot-doctor` 报告解析规则
读取最新体检 JSON，提取以下关键字段并核验：
- **硬件与后端**：OS、CPU 物理核、内存、空余磁盘、GPU 型号、CUDA/MPS 可用性与实测可用显存；
- **五策略实测结论**：逐项检查 ACT / SmolVLA / π₀ / π₀.₅ / GR00T N1.7 的推理延迟（能否稳住 30 Hz）、训练最大可用 batch size 及失败原因（区分「显存物理不足」与「驱动/环境缺失」）；
- **崩溃日志定位**：若存在 `crash-*.log`，提取最后一段 Python Traceback 的异常类型与触发模块，不凭标题猜原因。

### 2. 飞特 STS3215 / 串口遥操日志法医（`Teleop/logs/`）
读取最新遥操或安全关停日志（JSON / JSONL / 文本），重点扫描 6 类物理异常指纹：
- **供电欠压与跌落**：记录每台舵机 `Present_Voltage`（5 V 电源架构下 `< 4.4 V` 欠压预警，持续掉压常致抖动、掉线或抓不紧；7.4 V/12 V 混接则存在烧毁风险）；
- **舵机过温**：记录 `Present_Temperature`（`>= 52 °C` 预警，`>= 58 °C` 必须停机散热，高静载持物最易触发）；
- **异常目标位置 `goal=0` / 跳变**：扫描命令序列是否出现突发归零 `goal_position == 0` 或单步跳变超阈值（常源于标定零点错位、主从臂串口写反或未初始化变量）；
- **硬件状态寄存器位（Hardware Error Status）**：检测过载（Overload）、过热（Overheating）、输入电压超限（Input Voltage）位是否非零；
- **跟踪滞后与卡阻**：计算 `|goal_position - present_position|` 持续高于阈值（如 `> 12°` 持续超 0.5 秒），提示机械干涉、减速比混装或线材接触不良；
- **卸力关停时序**：核查退出序列是否先回 Rest 再卸力，或是否发生半空直接断电 `Torque_Enable=0`。

### 3. 相机配置与 V4L2 漂移审计（`cameras.json`）
只读解析 `cameras.json`（不调用 `cv2.VideoCapture` 打开设备）：
- **合法 JSON 与必填键**：检查解析报错、相机键名（如 `top`、`wrist`）与下游策略期望是否一致；
- **防端口漂移检查**：在 Linux 上，若 `index_or_path` 写死 `/dev/video0`、`/dev/video2` 等短编号，重启或重插后极易两路互换，建议改为稳定的 `/dev/v4l/by-path/...` 或 `/dev/v4l/by-id/...-video-index0`；
- **V4L2 元数据口陷阱**：检查路径是否误指 `*-video-index1`（元数据节点无法出图，必须为 `*-video-index0`）；
- **像素格式与帧率**：检查是否显式指定 `MJPG`、`640×480`、`30 fps` 及正确旋转角（例如腕摄 180° 倒装修正）。

### 4. 标定与主从臂防呆校验
只读检查 `calibration/` 下的 JSON 文件：
- 检查 `follower` 与 `leader` 标定文件是否都存在且非空，核对关节数量与顺序；
- 检查 `range_min` / `range_max` 是否出现零跨度（`range_max <= range_min`）或异常倒置；
- 若日志出现「EEPROM 与标定不匹配」或「从臂反向运动」，先提示用户核对 `--follower-port` / `--leader-port` 是否插反，严禁自动覆写标定文件。

### 5. 报错指纹映射到 D1–D7 与 S1 T01–T15
现场提取报错关键词并直接映射到故障类别：

| 错误指纹关键词 | 通用故障域 | 第一季 SO-101 对应编号 | 第一步只读/安全排查动作 |
|---|---|---|---|
| `Permission denied` `/dev/ttyACM` · 无新增端口 | D1 硬件与连接 | T01 | 检查数据线（非充电线）、Linux `dialout` 组与 CH340 驱动 |
| `Motor not found` · `TxRxResult` 超时 · 欠压 | D1 硬件与连接 | T02 / T03 / T10 | 核对独立 5 V / 4 A 电源、跳线、线序、单台写 ID 与舵机减速比后缀 |
| `video-index1` · `VIDIOC` · 帧率跌至 5–10 fps | D1 硬件与连接 | T05 / T06 | 改用 `index0` + `by-path`、分插不同 USB 口、锁 `MJPG`、关占用进程 |
| `torch.cuda.is_available() == False` · `placo` 轮子缺失 | D2 环境与依赖 | T07 | 锁定 Python 3.12 + LeRobot `0.6.1`；Windows 重装 CUDA PyTorch 或上云 |
| `403 GatedRepoError` · `FileNotFoundError` 训练机路径 | D4 / D5 训练与部署 | T14 / T15 | 核对同一 `HF_TOKEN` 门控授权；清理 `config.json` 与预处理器残余绝对路径 |
| 频率跌破 30 Hz · 停顿摇摆 · 半空掉臂 | D5 推理与安全 | T11 / T12 | 强制 `--display_data=false`、`n_action_steps=10`、改用单句柄 System 0 安全撤退 |
| 不听指令 · 永远抓固定物品 | D3 / D4 数据与训练 | T13 | 跑数据集 `TASK_COLLAPSE` 与反事实语言探针 |

## 三、安全红线

1. 绝不替用户运行 `lerobot-find-port`、`lerobot-find-cameras`、`lerobot-calibrate`、`lerobot-teleoperate`、`lerobot-record`、`lerobot-rollout`、`lerobot-replay` 或任何直接写串口/开相机的命令；
2. 不修改用户的 udev 规则、驱动、系统 Python 或覆盖标定文件；所有需要执行的命令单独成块并注明风险与前置条件，交由用户亲手运行。
