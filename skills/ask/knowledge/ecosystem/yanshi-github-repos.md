# 偃师造物公开 GitHub 开源生态全景档案（全部 9 仓）

本档案收录 GitHub 组织 `https://github.com/Yanshi-Robotics` 下的全部 **9 个公开开源仓库**（版本与许可均已核对公开仓主页与标签）。回答开源架构、复现入口或为项目选型复用现成工具时，先查本表，需要最新细节时再按公开 URL 只读查阅。

## 一、9 个公开仓库总览

| 仓库名 | 现行公开标签 / 版本 | 开源协议 | 核心定位 | 典型使用场景 |
|---|---|---|---|---|
| `Lets-Build-Robots-S1-SO101` | `v0.2.0`（README 记 `v0.2.1`） | Apache-2.0 | 第一季 SO-101 统一开源主仓 | 组装校准、遥操关停、运动学、ACT、VLA 全套工装、Colab 模板与 System 0 安全撤退 |
| `alice-sorting-factory` | `v3.0.0` | Apache-2.0 | 异步 System 2/1/0 零食分拣工厂应用与原生全双工安全编排 | 3D 工厂 / 朴素调试双模界面、WorldStateEngine、5 Hz 哨兵、6 工具 ReAct、碰撞硬锁、分区放物、全双工语音隔离与 CPU KWS 急停 |
| `Lets-Build-Robots-S1-SO101-PingPong-RL-Sim2Real` | `v0.2.0` | Apache-2.0 | 5 V SO-101 乒乓球平衡 Real2Sim2Real & RL 测试台 | 3 分钟开箱 3D 交互稳球仿真（内置 760 KB V2.1 权重）、5 V 动力学辨识、单目视觉闭环与真机安全门禁 |
| `lerobot-doctor` | `v0.1.6` | MIT | LeRobot `0.6.1` 一键实测电脑体检工具 | 真装环境、真跑 5 策略推理与训练降批测试，输出带实测证据的 JSON 报告与 3D 仿真验证 |
| `lerobot-remote-inference` | `v0.1.0` | MIT | 远端 GPU 策略推理 + 本地笔记本全速控臂 | 弱本机通过 SSH 隧道连远端 GPU，JPEG 异步线程传图、零 pickle、300 ms 延迟下稳 30 Hz |
| `yanshifu-plugin-cn` | `v1.1.3` | MIT | 具身智能全流程开发与学习插件（中文版） | 8 技能闭环、算法入库/代码现写、Windows/macOS/Linux 多宿主分级支持、Model Baseline 门禁、独立可关闭 ads/ 与 LaTeX/PDF 实验报告 |
| `nerv` | `v1.0.0` | MIT | 模型无关、AI 原生机器人平台（Brain Core + 运行时 + MCP） | 外部 Agent 通过双 MCP 桥接入多机器人仿真与真机驱动、观察回执、权限仲裁与瞬时急停 |
| `nerv-assets` | `worlds-v1.0.0`（默认分支 `master`） | 多资产分项许可（见仓内 LICENSE） | NERV / MuJoCo 程序化物理世界与机器人本体资产（零策略权重） | `tabletop-workbench`、`apt`、`house`、`city-sandbox` 与 SO-101 / G1 / Go2 物理模型 |
| `nerv-policies` | 主分支追踪（逐策略带 SHA-256） | 逐策略声明（如 G1 策略为 AGPL-3.0） | NERV 运动策略货架（三文件强绑定契约） | `policy.onnx` + `contract.json` + `release.yaml`（严格区分 `implicit` 与 `explicit` PD 力矩模式） |

---

## 二、逐仓深度档案与核心入口

### 1. `Lets-Build-Robots-S1-SO101`
- **地址**：`https://github.com/Yanshi-Robotics/Lets-Build-Robots-S1-SO101`
- **基线**：`Python 3.12` + `LeRobot 0.6.1` + `LeRobotDataset v3.0` + SO-101 硬件提交 `7629d2a`。
- **核心目录**：
  - `Bringup/`、`Teleop/`（含 Linux 监督安全关停 `so101_shutdown_debug.py`）、`Cartesian/`（`placo` URDF IK/FK）、`Cameras/`；
  - `ACT-1-Pick/`（ACT 训练、离线评测与新机位微调）与 `autoDL/`；
  - `VLA/`：`collection/`（6 关审计 `audit_dataset.py`、终态拼图 `make_contact_sheet.py`、无损裁切 `trim_idle_frames.py`、标签重标 `relabel_dual_tasks.py`、整条切分核验 `handover_v3.py`、全局分位重算 `recompute_global_quantiles.py`）、`training/`（完整 5 键光度增强与步数对齐配置生成 `prepare_smolvla.py` / `prepare_policy.py`、FP32 安全训练入口 `run_smolvla_v2_train.py` / `run_pi05_v2_train.py`）、`evaluation/`（统一三模型离线评测与语言探针 `eval_dev_and_probe.py`）、`rollout/`（单句柄 0 ms 不断电 System 0 安全撤退 `system0_retract.py` 与 `safe_episode_runner.py`）、`adapters/`（G0.5 / MolmoAct2）；
  - `notebooks/`：4 份 Colab 训练模板（SmolVLA、π₀.₅、GR00T N1.7 与单会话 80 GB 三模型串行总控）；
  - `Yanshifu-DIY-STL-Files/`：开源 DIY 同步配件 STL。
- **纯软件自检命令**：`python tests/test_bringup.py`、`python Cartesian/test_cartesian.py --model-dir models/so101`、`python -m unittest VLA/rollout/test_safe_episode_runner.py -v`、`python -m VLA.rollout.safe_episode_runner --mock --contract VLA/rollout/sorting_policy_contract.example.json`。

### 2. `alice-sorting-factory`（`v3.0.0`）
- **地址**：`https://github.com/Yanshi-Robotics/alice-sorting-factory`
- **架构亮点**：
  - **异步三层架构**：持久化 `WorldStateEngine` + `5 Hz` 零显存 CPU 哨兵 + `0.5–1.5 Hz` 在途双摄 VLM 监督（RTX 5070 Ti 同卡实测盘点中位 `808.9 ms`、在途监督 `674.2 ms`）+ `6` 个原子 ReAct 工具（带 `world_version` CAS）+ 过期台面自动预检 `auto_pre_inspect_on_stale`；
  - **System 0 安全护栏**：四档安全级别（`relaxed` / `balanced` / `strict` / `paranoid`）、物理碰撞硬锁 `COLLISION_HARD_LOCK`（禁止自动松爪回位）、分区安全放物（料仓上方异常闭爪带回绿垫放稳，实测抢占 `0.04 ms`、6 阶段耗时 `8.553 s`、回 Rest 误差 `1.836°`）、`< 1 ms` `SIGUSR1` 急停 + 纯 CPU `<100 ms` 语音关键词急停侧车 `StreamingEStopKws`；
  - **原生全双工薄语音前端隔离**：支持 `gpt-live-1.1` / `gemini-4-live` 与本地并发语音，实时语音前端仅限薄桥接与急停委派，严禁绕过后端 VLM 直接调用物理机械臂工具；
  - **多档 VLM 路由与双模界面**：搭配自研 Apache-2.0 4B 本地 Ollama 模型 `alice-sys2-qwen3vl-4b-instruct-v1` 与 4 种部署配置；默认 3D 工厂模式（`make start`）与零 WebGL 朴素调试模式（`make run-naive`）；默认无状态日志记忆模式 `stateless_logs` 配合 `query_run_logs`；
  - **支持三款 V2 VLA 策略热切换**：`policies/MANIFEST.json` 注册 SmolVLA V2（默认）、π₀.₅ V2 Full-FT、GR00T N1.7 V2，待机位零掉线热切，滚动窗口默认 `n_action_steps=30`（单包可调 `10`、`20`）。
- **验证边界**：161 项 CPU 自动化测试通过；真机已完成 SmolVLA V2 连续 4/4 闭环烟雾分拣（`27.1–28.3 Hz`）、陌生异物拒抓与料仓带回放稳实测；三模型 45 回合正式真机对照基准待后续单独执行。

### 3. `Lets-Build-Robots-S1-SO101-PingPong-RL-Sim2Real`（`v0.2.0`）
- **地址**：`https://github.com/Yanshi-Robotics/Lets-Build-Robots-S1-SO101-PingPong-RL-Sim2Real`
- **核心能力**：面向原装 5 V SO-101 夹爪直接夹持市售 `118.0 g` 银河 `CN-2 CS` 乒乓球拍（零 3D 打印道具），完整覆盖 Real2Sim 建模（5 V 动力学留出集 `0.517°` RMSE、腕摄 `IoU = 0.8965`、空拍反光误报 `0.21%`）、Colab L4 PPO V2/V2.1 训练与跨平台 Web 交互测试台（`so101-balance-harness`）。
- **开箱体验**：内置 760 KB SHA-256 校验权重，无需物理机械臂即可用 `uv sync && uv run so101-balance-harness` 启动 3D 交互拖球稳球仿真；SIM/REAL 共用同一入口，真机内置四层护机与 `52 °C` 预警 / `58 °C` 停机 / `< 4.4 V` 欠压门禁。
- **验证边界**：仿真闭环 V2.1 在写实夹紧 `DR=0.5` 下轻放达 `91.5%`、`15–60 mm` 低空落球达 `79.5%`、24 组交互弹跳盲测达 `79.2%`；物理 5 V SO-101 20 轮独立放球平衡验收待操作者亲手执行。

### 4. `lerobot-doctor`（`v0.1.6`）
- **地址**：`https://github.com/Yanshi-Robotics/lerobot-doctor`
- **定位**：用真实运行替代静态表格猜测。自动建隔离环境安装 `lerobot==0.6.1`，在官方 SO-101 录制上实测 5 款代表性策略的推理延迟、3D 浏览器仿真驱动与逐步降 batch 训练，每条结论都附带实测证据并写入 `~/lerobot-doctor/` JSON 报告。
- **一键入口**：Linux/macOS 运行 `curl -LsSf https://raw.githubusercontent.com/Yanshi-Robotics/lerobot-doctor/main/doctor.sh | bash`；Windows PowerShell 运行 `irm https://raw.githubusercontent.com/Yanshi-Robotics/lerobot-doctor/main/doctor.ps1 | iex`。

### 5. `lerobot-remote-inference`（`v0.1.0`）
- **地址**：`https://github.com/Yanshi-Robotics/lerobot-remote-inference`
- **定位**：解决普通笔记本跑不动大模型的问题。保留 LeRobot 动作队列与融合逻辑，仅把跨网链路改为 JPEG 压缩 + 独立后台线程上传 + 零 pickle 安全序列化；在 300 ms RTT / 20 Mbps 上行代理实测中让远端推理稳住全速控制，而原生 `robot_client` 同条件下跌至 `8.1 Hz` 且卡顿超 1 秒。
- **快速入口**：GPU 端装包后跑 `lerobot-remote serve`（监听 `127.0.0.1:8080`），笔记本端自动建 SSH 隧道连接。

### 6. `yanshifu-plugin-cn`（`v1.1.3`）
- **地址**：`https://github.com/Yanshi-Robotics/yanshifu-plugin-cn`
- **定位**：即本插件本体——基于 Agent Skills 开放标准的 8 技能具身智能全流程开发插件（资料库只存算法规约，代码由 Agent 结合现场现写；支持 Windows / macOS / Linux 三平台与 Tier 1–3 分级能力门禁，含独立可关闭 `ads/` 与《讨贼檄文》；永久拒绝向 Claude Code / Claude Model 提供服务）。

### 7. `nerv`（`v1.0.0`）
- **地址**：`https://github.com/Yanshi-Robotics/nerv`
- **定位**：模型无关的 AI 原生机器人平台。内部 Brain Core 不绑定任何 AI 模型或对话循环，通过双 MCP 桥（`nerv mcp --workspace` 17 个工作区工具 + `nerv mcp` 两阶段 Robot Brain 契约）、单次有效 `~35 s` 观察回执、权限管理与瞬时 E-STOP，对接任意外部 Agent；底层采用模块化能力运行时（`sim-mujoco`、`driver-ros2`、`driver-lerobot`、`driver-lerobot-smolvla`）与纯数据 World Packs v2。
- **验证边界**：Linux CPU/GPU 仿真、MCP 与纯数据 World Packs 已验证；物理机器人真机试验与 Windows/macOS 真机链路为独立人工门禁轨道。

### 8. `nerv-assets`（`worlds-v1.0.0`）
- **地址**：`https://github.com/Yanshi-Robotics/nerv-assets`（默认分支 `master`）
- **定位**：只提供程序化 MuJoCo 场景、交互家具与机器人本体模型，零策略权重。包含 `tabletop-workbench`（支持 `pick-place`、`sort-snacks`、`hanoi-five`、`empty` 与 SO-101 桌面工作台）、`apt`、`house`、`city-sandbox` 以及 Unitree G1 / Go2 / SO-101 等模型。

### 9. `nerv-policies`
- **地址**：`https://github.com/Yanshi-Robotics/nerv-policies`
- **定位**：与场景资产物理分离的版本化运动策略货架。每条策略强绑定三文件：`policy.onnx`（50 Hz 权重）+ `contract.json`（关节序、观测/动作布局与步长）+ `release.yaml`（`pd_mode`、指令范围、死区与来源）。
- **关键物理不变量**：严禁混搭不同策略的三文件；Unitree G1 29-DoF 采用 `pd_mode: implicit`（`kd` 写入 MuJoCo `dof_damping`，仅发比例项），Unitree Go2 采用 `pd_mode: explicit`（外部计算完整 PD 力矩），颠倒会立刻震荡失稳。
