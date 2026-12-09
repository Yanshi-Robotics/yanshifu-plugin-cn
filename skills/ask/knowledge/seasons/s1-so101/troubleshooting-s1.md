# 第一季 SO-101 专属排障速查（T01–T15）

本表为第一季 SO-101 硬件、环境与 VLA 高频故障对照表，配合通用排障故障树（`skills/debug/references/symptom-matrix.md`）使用。凡涉及开相机、占串口、通电、写电机 ID、校准与驱动机械臂的命令，均写清楚交用户亲自执行，Agent 绝不代跑。

## 一、排障前标准五步

1. 先测电脑与环境：运行 `lerobot-doctor`，核对 Python 3.12、LeRobot `0.6.1` 与显卡等级；
2. 再查硬件连接：由用户亲手运行 `lerobot-find-port`、`lerobot-find-cameras` 核对端口和画面；
3. 把日志与配置交给 `/yanshifu debug`：附上完整命令、报错原文、`Teleop/logs/`、`cameras.json` 与 `calibration/`；
4. 按下表 T01–T15 逐项核对原因与处置；
5. 确属开箱缺错坏、完整学习套件 12 个月 3 次非电子件装坏补件或电子件厂家保修的，通过平台订单页拍照凭单号处理。

## 二、硬件与环境排障（T01–T10）

| 编号 | 现象 | 常见原因 | 明确处置 |
|---|---|---|---|
| **T01** | 识别不到驱动板串口（`lerobot-find-port` 无新增） | 用了纯充电 USB 线；缺 CH340/CH341 驱动；Linux 不在 `dialout` 组 | 换 480 Mbps 数据线直插主板口（避开无源 Hub）；装 CH340 驱动；Linux 执行 `sudo usermod -aG dialout $USER` 后重新登录 |
| **T02** | 串口正常但扫不到舵机 / `Motor not found` / 超时 | 5 V / 4 A 电源未通或插松；驱动板跳线未拨 B；三针线反插；总线上挂了多台默认 `ID=1` 舵机 | 核对 5 V / 4 A 供电灯（**严禁误插 12 V 烧毁 7.4 V 舵机**）；查跳线与黑 G/红 V/白 D 线序；**写 ID 一次只接 1 台舵机** |
| **T03** | 关节发抖、力矩不足、主臂阻尼异常或卡死 | 混装三种减速比 ST-3215；弱电源或仅 USB 供电；打印件毛刺或螺丝拧偏 | 核对原盒后缀：**C001×7**（`F1–F6`+`L2`）、**C044×2**（`L1,L3`）、**C046×3**（`L4–L6`）；主从臂各独立 5 V / 4 A 供电；断电修毛刺 |
| **T04** | 遥操从臂反向、撞限位或与主臂错位 | 装配未回中位；校准姿态错误或主从标定写反；主从串口写反 | 断电核零位刻度；重核双臂串口，清除旧校准 JSON 后重做校准 |
| **T05** | 相机黑屏、掉至 5–10 fps 或两路画面互换 | 两相机共用低带宽 Hub；未设 `MJPG`；被浏览器/Rerun 占用；`/dev/video*` 漂移或误填 `video-index1` | 分插不同 USB 口；指定 `MJPG`、`640×480`、`30 fps`；关闭占用进程；绑定 `/dev/v4l/by-path` 或 `*-video-index0` |
| **T06** | 画面模糊、夹爪不在视野或俯视角偏斜 | HF867-720P 手动调焦镜头未对焦；腕部支架或悬臂未锁紧 | 旋转镜头前环手动对焦；锁紧支架，确保工作区与白盒距画面四边留 `>= 6%` 边距 |
| **T07** | Python 依赖报错、`torch` 无 CUDA 或装不上 | 未锁 Python 3.12 / LeRobot `0.6.1`；Windows 装了 CPU 版 PyTorch；GTX 10 系显卡过老 | 建干净 `.venv` 锁 `lerobot[feetech]==0.6.1`；Windows 从官方 CUDA 索引重装 PyTorch；跑 `lerobot-doctor` 评估是否上云 |
| **T08** | 装坏 3D 打印件、同步配件、螺丝或 TPU 夹爪 | 自装损耗 | 完整学习套件（¥3280）享收货 12 个月内 3 次非电子件免费包邮补件；自购用户可下载开源 STL 自打 |
| **T09** | 开箱缺件、错件或运输破损 | 漏装或物流损伤 | 对照随箱装箱清单拍照，在平台订单页联系客服免费补发、无需寄回 |
| **T10** | 舵机、驱动板、电源或相机上电无反应 | 单体故障或误接高压 | 先按 T01/T02/T05 排线材供电；确认非 12 V 烧毁后凭订单号与照片按厂家保修转交 |

## 三、VLA 采集、训练与部署排障（T11–T15）

| 编号 | 现象 | 根因 | 明确处置 |
|---|---|---|---|
| **T11** | 录制或真机推理卡顿、频率跌破 30 Hz | 开启 `--display_data=true` 让 Rerun 阻塞主线程，或设 `n_action_steps=1` | 强制 `--display_data=false`（仍完整写盘）；同步分块推理按模型推荐设 `n_action_steps=10` 或 `30` |
| **T12** | 切换策略或退出推理时从臂半空砸落 | 调用了 `SOFollower.disconnect()` 或中途断电卸力 | 严禁半空断开 `SOFollower`；用 `VLA/rollout/` 单句柄 System 0（`Torque_Enable=1` 0 ms 三段式撤退回 Rest），并设 `return_to_initial_position=false` |
| **T13** | VLA 无视指令、总抓同一包或往同一盒扔 | 训练数据触发 `TASK_COLLAPSE`（共用笼统提示词或混写中英文），或部署 `--task` 漏句号 | 核验 `total_tasks >= 3` 与反事实语言探针 `[16:40]`（`>= 3.0°`）；部署逐字符核对三条锁死英文指令 |
| **T14** | 云端模型拉回本机报路径不存在或图像错位 | `config.json`（`vlm_model_name`）或 `policy_preprocessor.json`（`tokenizer_name`）残留云端绝对路径；或 SmolVLA 漏传 `--rename_map` | 拉回后改为标准 HF 仓名或本机真实路径；SmolVLA 推理显式对齐 `--rename_map` |
| **T15** | 训练报 `403 GatedRepoError`、抓偏 2–3 cm 或光度增强全失效 | 未同意门控仓协议（π₀.₅ 需 `paligemma-3b-pt-224`，GR00T 需双仓）；误开 `RandomAffine`；CLI 传单键 `tfs` 被 `draccus` 清空其余 5 项 | 用同一 `HF_TOKEN` 提前同意门控仓；用完整 JSON 保留 5 项光度增强 + `affine.weight=0.0` 再开 `--dataset.image_transforms.enable=true`；GR00T 用 `policy.base_model_path` + `use_flash_attention=false` |
