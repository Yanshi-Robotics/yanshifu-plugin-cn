偃师傅的 SO-101 落地指南 · 偃师造物 · 2026-12 · 随每集更新

<!-- 数字与命令的来源，不进 PDF：
  - 2026-12-17 同步第八章 VLA 预习资料与 落地指南出版.json 目录至第一季现行 11 模块 · 72 节体系（模块 4 为 EP17–EP23 共 7 期，已发 EP1–EP20 正文保持只增不改）：
    - 后续 3 期预习对应 EP21 VLA模型部署与安全监督、EP22 语音数字人与全双工系统（Alice Sorting Factory v3.0.0）、EP23 从VLA到WAM（具身智能的过去和未来），并衔接过渡专题 SP03（VLA之死？S2直控）与模块 5 EP24（控制问题与强化学习）。
    - V2 96/24 三模型离线指标核对自 Yanshi-Robotics/Lets-Build-Robots-S1-SO101（v0.2.1）与 Hugging Face 公开纯推理权重；Alice v3.0.0 离线 161 项单测与架构契约核对自 Yanshi-Robotics/alice-sorting-factory（v3.0.0）。未完成的三模型真机量化对照与全双工 5 组压测标为待实测回填。
  - 2026-12-16 同步第六代 C3 四档正交产品矩阵（¥188 / ¥1,380 / ¥1,980 / ¥3,280）、全面取消 ¥1,000 项目代金券、去夹爪防滑垫、升级 200+ 篇 AI 论文精读与 1 小时 1v1 专业支持与指导、补齐微雪 5V/4A CCC 编号 2021010907386461 并修复两处合规措辞：
    - 唯一正本：04-偃师造物电商/S1-SO101/temp/BOM与权益/（套件权益.md、清单数据.json、S1-SO101-第六代总表.md）；四档 C3 首图副本及 SHA-256 见 素材/商品图/2026-12-16-第六代C3素材/来源.json。
  - 2026-11-30 迁入 S1-SO101/03-落地指南/、10 模块目录重构与模块 4 VLA 预习资料增补：
    - 第三代三档套件（808 / 2180 / 3280 元）、物料清单、五大随箱赠品、数字权益（787 条知识笔记、190 篇中英双语论文精读、128 张前沿研究看板、知识库与工具库 11 类 39 个条目）与售后补件口径：04-偃师造物电商/商品资料/机器人-开源套件/S1-SO101/第三代产品/套件权益.md、清单/清单数据.json 与单品素材库（编辑风棚拍与精准裁切界面素材及 SHA-256 见 素材/商品图/2026-11-30-第三代编辑风素材/来源.json）。
    - 现行目录体系已于 2026-12-17 同步为 11 模块 · 72 节：yanshirobotics.com/src/lib/lerobot-season-1.ts。
    - 第八章 VLA 预习资料已于 2026-12-17 同步为模块 4（EP17–EP23 · 7 节）、统一开源仓 Yanshi-Robotics/Lets-Build-Robots-S1-SO101（v0.2.1）与独立仓 Yanshi-Robotics/alice-sorting-factory（v3.0.0 全双工基线）；此前 2026-11-30 初版记录已归档，未完成的真机量化对比与 5 组压测标为待实测回填。
    - 5 张 VLA 预习核心配图副本与 SHA-256：素材/课程图表/VLA预习/来源.json。
  - 2026-10-12 制作投入与版权补充：按 Jeff 后续确认，写历时至少 6 个月、每月约 400 美元订阅投入及持续更新，不写累计 3000 美元。永久权益按本轮要求补充。
  - 版权声明依据 https://www.ncac.gov.cn/xxfb/flfg/flfg_532/202103/t20210309_50530.html 的第五十二至五十四、五十六至五十七、第六十条；现有内容水印记载为默认关闭、尚未上线，不写成用户页面已植入。
  - 个人课程参数保存的字段与机制核对站仓 so101-port-settings.ts / so101-port-settings.client.ts；不扩大到划词笔记服务。
  - 同步配件 STL：GitHub 公开仓 Yanshi-Robotics/Lets-Build-Robots-S1-SO101 的 Yanshifu-DIY-STL-Files 目录，共 3 个 STL。
  - 插件仓 Yanshi-Robotics/yanshifu-plugin-cn（v1.0.0）：8 技能全流程具身开发插件（yanshifu / help / ask / build / train / debug / report / update），支持 DSH / Antigravity / Kimi Code / OpenAI Codex 四宿主。
  - EP1–EP16 附录正文遵守只增不改约定，正文文字与图源保持原样（2026-12-01 经批准仅将 EP15-2 图 1 外框容器转为 A4 竖版以实现全书零横页统一）。
-->

# 偃师傅的 SO-101 落地指南

视频里的表格和链接一闪就过，下单和实操时容易对不上。这份资料把《一起手搓机器人 第一季 · 手搓机械臂 LeRobot SO-101》讲过的链接、物料准备与采购 BOM、电脑配置与体检、正片操作指南（更新至 EP21）以及模块 4 VLA 抢先预习资料收在一处，方便照着买、照着装、照着训，每一个 EP 后都会同步更新。

## 一、重要基线与链接

### 复现前，先对齐版本

软件基线固定为 **LeRobot 0.6.1** 和 **Python 3.12**。 先沿用节目环境，跑通后再单独尝试升级。

| 基线 | 节目采用的设置 |
|---|---|
| 软件 | LeRobot 0.6.1，配套程序安装在仓库根目录的独立虚拟环境中 |
| Python | Python 3.12；安装与运行使用同一个虚拟环境 |
| 参考系统 | Ubuntu 24.04；Windows 与 macOS 使用对应命令，支持范围见电脑配置与各期指南 |
| 机械臂与硬件文件 | SO-101，Leader 主臂与 Follower 从臂；官方硬件文件按 SO-ARM100 仓库提交 7629d2a 查找 |

复现已有模型时，还要保存数据集名称与版本、相机名称与方向、模型配置和检查点。只把软件版本对齐，不能保证输入和执行设置也相同。

### 常用链接

节目用到的软件、硬件文件、程序模板与公开权重分别位于以下仓库和页面，先认清各自管什么，再去找。

| 名称 | 网址 | 拿它做什么 |
|---|---|---|
| LeRobot 官方仓库 | https://github.com/huggingface/lerobot | 采集、训练和运行策略的软件，由 Hugging Face 维护。节目锁定 0.6.1 版，正文的命令和参数都按这个版本写 |
| LeRobot 文档的 SO-101 页 | https://huggingface.co/docs/lerobot/so101 | 官方的组装、配置和遥操作教程 |
| SO-101 硬件官方仓库 | https://github.com/TheRobotStudio/SO-ARM100 | STL 打印文件和官方物料表。节目按提交 7629d2a 那一版写，仓库后来更新了也照这一版找文件 |
| 偃师造物开源代码仓 | https://github.com/Yanshi-Robotics/Lets-Build-Robots-S1-SO101 | 第一季统一开源主仓：按模块存放程序、VLA 采集/审计/安全撤退脚本以及 4 份 Colab 训练 Notebook 模板 |
| 零食分拣工厂独立仓 | https://github.com/Yanshi-Robotics/alice-sorting-factory | 模块 4 延伸应用仓：双模前端（2D 调试台 / 3D Alice 舞台）、System 2 Agent Harness、4 档语音与本地 vla-runtime |
| 公开 VLA 策略权重 | https://huggingface.co/yanshi-robotics/so101-smolvla-snack-sorting-v1 | 第一季首个公开的零食分拣 SmolVLA 推理权重（v1.0.0-best-step-015000，纯推理复现开箱即用） |
| 偃师傅插件仓库 | https://github.com/Yanshi-Robotics/yanshifu-plugin-cn | 具身智能全流程开发插件（v1.0.0，8 技能闭环：指引、检索、搭建、训练核查、只读排障、LaTeX 报告、热更新），支持 DSH / Antigravity / Kimi Code / Codex，见第六章 |

商城不放在这张表里。哪一样去哪买，看第 3.4 节 BOM 表的备注。

## 二、电脑配置要求

电脑要做四件事：装 LeRobot，通过 USB 接两块控制板和两台摄像头，把示范录成数据集，再运行训练好的模型驱动 Follower。这四件是硬要求，机械臂就插在这台电脑上。训练模型是第五件，可以租云端显卡做，所以显卡不是硬要求。达到标准配置就够用：8 核 CPU、16 GB 内存、40 GB 硬盘空余、NVIDIA 8 GB 显卡，Apple Silicon 的 Mac 不需要独立显卡。不确定自己这台电脑跑不跑得动具身智能模型，就先看同目录那份《偃师傅的电脑体检指南》。

按“能推理什么、在哪训练”分四档，先找自己那一列。推理是让训练好的模型在这台电脑上算动作；训练是从数据里学出模型，它可以不在这台电脑上做。

| | 最低配置 | 标准配置 | 高级配置 | 顶级配置 |
|---|---|---|---|---|
| 推理 | ACT | ACT、SmolVLA | ACT、SmolVLA、π₀、π₀.₅、GR00T N1.7 | ACT、SmolVLA、π₀、π₀.₅、GR00T N1.7 |
| 本地训练 | 不支持 | 不支持 | ACT、SmolVLA | ACT、SmolVLA、π₀、π₀.₅、GR00T N1.7 |
| 云端训练 | 支持 | 支持 | 支持 | 支持 |
| 系统 | Windows 10/11；macOS（Intel / Apple Silicon）；Ubuntu 20.04 及以上 | Windows 11；macOS 14 及以上（Apple Silicon）；Ubuntu 22.04 / 24.04 | Ubuntu 22.04 / 24.04；Windows 11 | Ubuntu 22.04 / 24.04 |
| 独立显卡 | 不需要 | NVIDIA 8 GB；Apple Silicon 不需要 | NVIDIA 16 GB | NVIDIA 40 GB |
| CPU | 4 核 | 8 核 | 8 核 | 12 核 |
| 内存 | 8 GB | 16 GB | 32 GB | 64 GB |
| 硬盘空余 | 30 GB | 40 GB | 100 GB | 100 GB |
| 长什么样 | 没有独立显卡的笔记本 | 带独立显卡的笔记本，或 Apple Silicon 的 Mac | 带 16 GB 显卡的台式机或游戏本 | 专业工作站 |

最低和标准配置的出路：在本机跑 3B 级 VLA（π₀.₅、GR00T N1.7）之前的节目照常做，训练 ACT 与各类 VLA 的命令都可以放到租来的云端机器（如 Google Colab A100/H100/G4 或 AutoDL）上跑，命令口径一致；到本机部署 π₀.₅ 或 GR00T N1.7 真机推理时，需要一台带 16 GB 显卡的台式机或游戏本做本地推理。

系统上的几处差别：节目命令按 Ubuntu 24.04 写，它自带 Python 3.12。Windows 11 能用，但 pip 默认装到的 PyTorch 不带 CUDA，装完要从 PyTorch 官方索引再装一次；装摄像头那一期节目的查看页三个系统都能跑，macOS 与 Windows 上摄像头认的是序号而不是设备路径；EP8 的笛卡尔控制在 Windows 上装不了——它的求解器任何版本都没有 Windows 安装文件，EP9 的手柄控制用的也是这个程序，所以这两期在 Windows 上用 WSL 2 或云主机，或者一起跳过，后面没有内容依赖它们。macOS 上做 EP9 要多装一个 `lerobot[gamepad]`。WSL 2 的串口要额外转发，不建议当主路径。Apple Silicon 的 Mac 走 MPS 加速，要 macOS 14 起；Intel 的 Mac 没有 GPU 加速。硬盘里基础环境占 6.6 GB，模型权重和数据集另算。

显卡参考型号：8 GB 是台式机 RTX 3060 Ti、4060、5060，笔记本 RTX 3070 Laptop、4060 Laptop、5060 Laptop；16 GB 是台式机 RTX 4080、5070 Ti、5080，笔记本 RTX 4090 Laptop、5080 Laptop。配套环境的 PyTorch 只支持 GTX 16 系、RTX 20 系及更新的显卡，GTX 10 系及更老的卡装不上。四档都要有桌面和浏览器，EP9 另需一只 Xbox 键位的 USB 或蓝牙手柄。

### 五个模型各要什么硬件

这一季会碰到五个策略模型。ACT（Action Chunking Transformer）是 LeRobot 里最小的策略模型，先在自己电脑上训它；SmolVLA、π₀、π₀.₅ 与 GR00T N1.7 是视觉语言动作模型（VLA），输入双摄画面、关节状态和一句英文任务指令，直接输出机械臂动作块。其中 SmolVLA 可在 16 GB 消费级显卡本地训练，3B 级的 π₀、π₀.₅ 和 GR00T N1.7 推荐在云端大显存 GPU 训练，拉回本机 16 GB 显卡做 BF16 推理。

| 模型 | 模型权重 | 全量推理 | BF16 推理 | 本地／云端训练 |
|---|---|---|---|---|
| ACT | 0.2 GiB | CPU 即可（含 Apple Silicon）；NVIDIA GTX 1650 及以上 | 不需要，全量已经够小 | Apple Silicon（6–14 小时）；NVIDIA 6 GB |
| SmolVLA | 865 MiB（本身就是 BF16） | Apple Silicon 16 GB（能跑但不流畅）；NVIDIA 8 GB（约 2.4 GB） | 同全量 | NVIDIA 16 GB（bs=32 峰值约 8.06 GiB） |
| π₀ | 13.0 GiB | NVIDIA 16 GB；Apple Silicon 32 GB（能跑，速度未知） | NVIDIA 16 GB，12 GB 未验证 | 云端 NVIDIA 40 GB |
| π₀.₅ | 13.5 GiB | 同 π₀ | NVIDIA 16 GB（约 7–10 GB 显存） | 云端 NVIDIA 24 / 40 / 80 GB（动作专家 1A 或全参 1B） |
| GR00T N1.7 | ~6–7 GiB（~3B 参数） | 推荐走 BF16 推理 | NVIDIA 16 GB（约 7.5 GB 显存，原生 SDPA） | 云端 NVIDIA 24 / 40 / 80 GB（冻结 VLM，原生 SDPA） |

全量推理是权重原样按 float32 跑；BF16 推理是转成 bfloat16 半精度，显存减半，云端训练和本机运行 π₀.₅ / GR00T N1.7 时用的就是它。ACT 在 CPU 上能跑，每 3.3 秒顿 0.2 到 0.3 秒，Apple Silicon 走 MPS 不顿。在单张 16 GB 显卡（如 RTX 5070 Ti）上，三款零食分拣 VLA 的 BF16 推理显存分别为 SmolVLA 约 2.4 GB、π₀.₅ 约 7–10 GB、GR00T N1.7 约 7.5 GB，均可在真机流畅闭环。GR00T N1.7 在 LeRobot 0.6.1 下开启 `use_flash_attention=false` 即可改用 PyTorch 原生 SDPA，无需在 Linux 上漫长编译 FlashAttention；但训练即便冻结视觉语言主干仍超过 16 GB 显存，需使用 24 GB / 40 GB / 80 GB 云端 CUDA 卡。三模型跨显存样本步配比详见第八章 8.3 节。

## 三、做好准备：打印与购买机械臂所需的一切内容

**抖音橱窗与开源说明**：打开抖音“偃师傅造机器人”主页点击橱窗进入。SO-101 按手头已有零件拆成四档明码选购：**3D打印结构件（¥188）**、**电机电控套件（¥1,380）**、**全BOM标准套件（¥1,980）**、**豪华学习套件（¥3,280）**。前两档零件完全不重叠，可按需搭配；硬件方案保持开源，自行采购链接与开源 3D 打印文件收在后文第 3.1 节。

〔配图：sku1-3d打印结构件-188.png〕

**3D打印结构件 · ¥188**

〔配图：sku2-电机电控套件-1380.png〕

**电机电控套件 · ¥1,380**

〔配图：sku3-全BOM标准套件-1980.png〕

**全BOM标准套件 · ¥1,980**

〔配图：sku4-豪华学习套件-3280.png〕

**豪华学习套件 · ¥3,280**

| 配置与核心权益 | 3D打印结构件<br>¥188 | 电机电控套件<br>¥1,380 | 全BOM标准套件<br>¥1,980 | 豪华学习套件<br>¥3,280 |
|---|---|---|---|---|
| 23 件主从双臂哑光白 PETG 结构件（提交 `7629d2a`）+ 4 件同步支架 + 4 袋带备用五金 | **含** | 不含 | **含** | **含** |
| 12 台原盒飞特 7.4 V 舵机（C001×7 / C044×2 / C046×3，含原盒舵盘、螺丝与三针线） | 不含 | **含** | **含** | **含** |
| 2 块微雪总线驱动板 + 2 个 5 V / 4 A 电源（CCC `2021010907386461`）+ 4 条高速数据线 | 不含 | **含** | **含** | **含** |
| 2 台 HF867-720P 无畸变相机（腕部+俯视）+ 4 个德力西重型 G 字夹 + 悬臂相机支架 | 不含 | 不含 | **含** | **含** |
| 四大随箱赠品（同步配件含五金、白色 TPU 柔性夹爪、白色分拣筐 ×3、十字螺丝刀） | 不含 | 不含 | **含** | **含** |
| **第一季视频同款课件**（学习中心图文正文、3D 拆解与 ACT 互动实验台，永久权限） | 不含 | 不含 | 不含 | **含** |
| **200+ 篇 AI 论文精读**（787 条笔记、128 张前沿看板、11 类 39 项工具库，永久权限） | 不含 | 不含 | 不含 | **含** |
| **1 小时 1v1 专业支持与指导**（1 次 60 分钟硬件装配与调试工程师远程视频支持） | 不含 | 不含 | 不含 | **含（90 天内）** |
| 收货后 12 个月内非电子件装配损坏免费包邮补发 3 次（结构件、同步件、五金、TPU 夹爪） | 不含 | 不含 | 不含 | **含** |

#### 豪华版专属礼遇、分层售后与自助排障

豪华学习套件（¥3,280）在全套双臂硬件与四大随箱赠品之外，增加三项专属礼遇：第一季视频同款课件（图文正文、3D 拆解、Linux / macOS / Windows 11 个人串口参数自动代入与 ACT 交互实验台）、四维知识底座（787 条机器人知识笔记、200+ 篇中英双语 AI 论文精读、128 张前沿研究看板、11 类 39 项工程工具库），以及 1 小时 1v1 专业支持与指导（确认收货起 90 天内预约 1 次 60 分钟工程师远程视频排障，需先完成基础组装并跑完 `lerobot-doctor` 与 `yanshifu` 自检，提前 24 小时可免费改期 1 次）。

〔配图：3D分解视图-核心画布.png〕

**SO-101 3D 交互分解视图**：自由旋转分解，12 路关节与 C001 / C044 / C046 舵机双向高亮，方便装机逐一核对。

〔配图：ACT交互实验台-弹窗主体.png〕

**ACT 动作分块交互实验台**：实时拖动预测长度 `k`、执行长度 `h` 与控制频率 `f`，联动观察 3D 臂与轨迹曲线。

| 售后与保障情形 | 前三档纯硬件（¥188 / ¥1,380 / ¥1,980） | 豪华学习套件（¥3,280） |
|---|---|---|
| 开箱缺件、错件或运损 | 平台售后时效内拍照核对，免费补发免寄回 | 同左，不计入 3 次补件次数 |
| 电子件故障 | 舵机、驱动板、电源与摄像头按厂家保修协助转交（7.4 V 舵机严禁接 12 V） | 同左 |
| 装配中装坏非电子件 | 可按需单独增购结构件或配件 | 收货 12 个月内享 3 次免费包邮补发（结构件、同步件、五金、TPU 夹爪） |
| 装机与调试答疑 | 不含人工答疑，按下方四步自助排障处理 | 含 1 次 60 分钟 1v1 硬件装配与调试工程师远程视频支持 |

豪华学习套件在开箱清点并点击确认收货后，可在订单页联系店长开通数字资料并预约 1v1 时段（详细权益边界与退换条款见末章「免责声明与使用条款」）。

**四步自助排障通道**：

<ol class="ed-steps-list">
<li><strong>环境体检</strong>：按第四章运行 <code>lerobot-doctor</code>，核查 Python、CUDA、驱动与算力配置。</li>
<li><strong>官方自检</strong>：按本指南依次跑通 LeRobot 串口识别、双摄枚举与 12 路舵机总线通信自检。</li>
<li><strong>插件定位</strong>：将终端报错与完整日志交给第六章的开源辅助插件 <code>yanshifu</code>，定位根因并获取修复命令。</li>
<li><strong>排障核对与订单售后</strong>：对照各期排障表按「现象 → 原因 → 处置」复核接线与参数；确属缺错件、运损或电子件故障的，在平台订单页拍照联系客服处理。</li>
</ol>

### 3.1 自行采购 BOM 与结构件打印

本节保留完整开源自行采购清单与 3D 打印说明。手里有 3D 打印机或偏好分渠道自行采买的股东，可以直接照下表逐项采购与打印，不依赖任何套件购买。

#### 自行采购 BOM 与参考链接

BOM 是 Bill of Materials（物料清单），列出组装一对主从臂所需的全部物料。参考价按 2026 年 10 月实测记录保留，店铺和时间不同会有出入。参考链接那一列的淘宝链接是偃师傅实买过的店，仅供参考；店铺换货或下架时，直接按物料名称和规格搜索即可。

| 物料 | 数量 | 单价（元） | 小计（元） | 备注 | 参考链接 |
|---|---|---:|---:|---|---|
| 同步配件 | 1 套 | 29.9 | 29.9 | 杰锐微通相机支架、俯视转接件与控制板优化平台；STL 文件已开源可自打，3D打印结构件套件标配，全BOM标准与豪华学习套件随箱附赠 | 已开源：https://github.com/Yanshi-Robotics/Lets-Build-Robots-S1-SO101/tree/main/Yanshifu-DIY-STL-Files |
| 3D 打印结构件 | 1 套（Leader + Follower） | 169 | 169 | 市场均价，可按官方开源仓提交 `7629d2a` 自行打印或网购打印服务（3D打印结构件、全BOM标准与豪华学习套件已包含） | 已开源：https://github.com/TheRobotStudio/SO-ARM100 |
| 飞特舵机 ST-3215-C001 | 7 个 | 99 | 693 | Follower F1–F6 加 Leader L2；三款舵机都买飞特官方旗舰店或官方工厂店，进店按型号选 | https://e.tb.cn/h.8DedpTxQwZ1sWL4?tk=tnyyTNTctE1 |
| 飞特舵机 ST-3215-C044 | 2 个 | 110 | 220 | Leader L1、L3 | https://e.tb.cn/h.8DedpTxQwZ1sWL4?tk=tnyyTNTctE1 |
| 飞特舵机 ST-3215-C046 | 3 个 | 110 | 330 | Leader L4–L6 | https://e.tb.cn/h.8DedpTxQwZ1sWL4?tk=tnyyTNTctE1 |
| 微雪总线舵机驱动板 Bus Servo Adapter (A) | 2 块 | 30 | 60 | 每臂 1 块；买微雪官方旗舰店或官方工厂店 | https://e.tb.cn/h.8Exj1aVdTtelDcN?tk=XsaYTNTdEkj |
| 微雪 5 V / 4 A 电源 | 2 个 | 37 | 74 | 每臂 1 个，DC5521 插头，CCC 编号 2021010907386461（电机电控、全BOM标准与豪华学习套件标配）。7.4 V 舵机按 5 V / 4 A 供电，严禁接 12 V 电源，也不要用 1 A 电源顶替 | 原链接已售罄，可自行搜索购买 |
| 杰锐微通 HF867-720P USB 摄像头 | 2 个 | 148 | 296 | 2.8 mm 无畸变 110° 版，俯视和腕部各 1 台；买杰锐微通官方旗舰店或官方工厂店 | https://e.tb.cn/h.8vDk9BTeECZZW5n?tk=Ex7ITNTWtdS |
| USB 数据线 | 4 条 | 4 | 16 | 装机只用 2 条，多买的 2 条备用；控制板那头是 USB-C，电脑那头按自己电脑的接口挑；要支持数据传输，USB 2.0（480 Mbps）就够用 | https://e.tb.cn/h.8DePb0fWhGf1yhK?tk=uhzZTNT9Bfo |
| 螺丝、垫片、螺丝刀等 | 1 批 | | 约 20 | 估算值；舵机原盒内已含装配螺丝与三针线 | |
| 3 英寸 G 字夹 | 4 个 | 12.8 | 51.2 | 每臂 2 个夹稳底座；全BOM标准与豪华学习套件标配德力西 3 寸黑色碳钢重型款 | https://e.tb.cn/h.8vDGJ503K7fvxwR?tk=kXl8TNTlUqw |
| 桌夹式悬臂相机支架 | 1 个 | 17 | 17 | 固定俯视相机；要能稳稳立在桌面上，伸到工作区上方俯拍 | https://e.tb.cn/h.8xrzPE6bVtBwwk6?tk=umbJTNgAPr1 |
| 合计 | | | 约 1980 | 不含电脑；USB 延长线、Hub 及柔性夹爪与分拣筐未计入 | |

这张表按功能分五类看：结构件是 3D 打印件；电机是 12 台飞特 7.4 V 总线舵机；控制板、电源和 USB 线负责让电脑连上电机；摄像头是感知部件，模型靠它看画面；G 字夹、悬臂支架和螺丝刀是桌面固定与装配辅助。三针总线线缆随舵机原盒附带（共 12 根），所以表里不单列。舵机 12 台合计约 1240 元，是最大的一笔，今后做别的机器人仍可拆下复用。

#### 结构件与同步配件自行打印说明

两台臂的标准结构件共 23 件（Leader 12 件、Follower 11 件），源文件在官方仓库 `TheRobotStudio/SO-ARM100`（锁定提交 `7629d2a`），切片参数、耗材和树状支撑设置见 EP2“自己 3D 打印”。网络商城搜 SO-101 打印件也能买到成品，购买前先问清耗材类型，避免刺鼻劣质耗材。

**同步配件已完全开源**：在本资料开头的偃师造物开源代码仓中打开 `Yanshifu-DIY-STL-Files` 文件夹，即可免费下载 3 种优化支架的 STL（控制板平台、腕部相机窄版支架、俯视相机转接件），配套 M2.5 / M3 螺丝螺母垫片清单见 EP2“装配清单”。同步配件不是必需项，官方件同样能完成装配。

## 三·附、项目介绍

### 人工智能第一性原理专项计划

<p class="ed-proj-sub">First-Principles Specialization in AI · 2027 首期闭门 Camp · 偃师傅（Jeff Liu）亲自带领</p>

<p class="ed-proj-lead">5 个月、20 周高强度工程实作，带你看清 AI 的底层原理，并把「价值洞察、极速验证、实证表达」这套产品思维揉进每周项目，让你能独立把一个想法做成可现场演示的完整产品。</p>

〔配图：m1-deep-learning.jpg〕

<p class="ed-proj-mod-name">M1 深度学习</p>
<p class="ed-proj-mod-meta">6 周 · 第 01–06 周</p>

〔配图：m2-foundation-models.jpg〕

<p class="ed-proj-mod-name">M2 基座模型</p>
<p class="ed-proj-mod-meta">5 周 · 第 07–11 周</p>

〔配图：m3-reinforcement-learning.jpg〕

<p class="ed-proj-mod-name">M3 强化学习</p>
<p class="ed-proj-mod-meta">5 周 · 第 12–16 周</p>

〔配图：m4-agent.jpg〕

<p class="ed-proj-mod-name">M4 Agent</p>
<p class="ed-proj-mod-meta">4 周 · 第 17–20 周</p>

| 首期核心规格 | 安排说明 |
|---|---|
| 开营与实时节奏 | 2027 年 1 月开营，共 20 周（约 5 个月），每周四 20:00–22:00 线上实时视频分享与讨论（遇法定假期顺延） |
| 营员规模与结营 | 4–6 人闭门 Camp（满 4 人发车、6 人封顶，实时席位请私信确认）；第 20 周后另约 Final Project & Pitch 专场 |
| 首期费用 | ¥20,000 / 人（含 20 周实时分享、偃师傅本人逐份代码评议与结营路演） |
| 承办与开票 | 本次活动由斑迪科技承办，支持对公付款与个人支付，可签订正式协议并开具正规增值税发票 |

〔配图：cohort-bus.jpg〕

<h5>怎么报名（有兴趣私信偃师傅聊聊）</h5>
<p><strong>01 私信偃师傅聊聊</strong>：在抖音“偃师傅造机器人”主页私信，发一段你的背景方向与这 5 个月想攻克的目标（参考后文开场白）。</p>
<p><strong>02 聊聊目标与匹配度</strong>：简单聊 10–15 分钟，确认你的高中数学基础、每周 6–8 小时投入节奏与项目是否适合。</p>
<p><strong>03 确认席位与排期</strong>：满 4 人发车、6 人封顶；确认适合后核对开营排期。</p>

<p class="ed-proj-kicker">01 · 20-WEEK SCHEDULE</p>

### 项目日程（20 周核心主线）

4 大模块共 20 周，每周四晚 2 小时实时拆透底层原理与代码实现，按「深度学习 → 基座模型 → 强化学习 → Agent」层层推进。

<table>
<thead><tr><th>周次</th><th>主题</th><th>核心技术主线</th></tr></thead>
<tbody>
<tr class="ed-sched-grp"><td colspan="3">M1 · 深度学习（DEEP LEARNING）<span class="ed-grp-wk">6 周 · 第 01–06 周</span></td></tr>
<tr><td>01</td><td>AI 发展史与神经网络</td><td>AI 范式演进与边界、机器学习本质、MLP 与前向传播</td></tr>
<tr><td>02</td><td>反向传播</td><td>链式法则、计算图、微型 Autograd 与数值梯度校验</td></tr>
<tr><td>03</td><td>CNN 与统计直觉</td><td>卷积归纳偏置、最大似然估计（MLE）、中心极限定理</td></tr>
<tr><td>04</td><td>优化与正则</td><td>损失地形、AdamW、初始化与归一化、ResNet 与双下降</td></tr>
<tr><td>05</td><td>生成式模型</td><td>熵与 KL 散度、生成家族全景、Embedding、Autoencoder / VAE</td></tr>
<tr><td>06</td><td>扩散模型</td><td>前向加噪与反向去噪、分数匹配、U-Net、CFG 与 Flow Matching</td></tr>
<tr class="ed-sched-grp"><td colspan="3">M2 · 基座模型（FOUNDATION MODELS）<span class="ed-grp-wk">5 周 · 第 07–11 周</span></td></tr>
<tr><td>07</td><td>序列建模与注意力</td><td>Token Embedding、RNN 串行瓶颈、多头注意力与因果掩码</td></tr>
<tr><td>08</td><td>万能的 Transformer</td><td>RoPE / RMSNorm / GQA / MoE、ViT、CLIP 与 DiT 视频生成</td></tr>
<tr><td>09</td><td>Scaling Laws 与推理算力</td><td>扩展律、BPE、Roofline 带宽墙、KV Cache 与量化直觉</td></tr>
<tr><td>10</td><td>Physical AI</td><td>具身模仿学习协变量偏移、ACT、Diffusion Policy 与 VLA</td></tr>
<tr><td>11</td><td>AI 安全与边界</td><td>对抗样本、LLM 提示注入与越狱、统计机器学习内在边界</td></tr>
<tr class="ed-sched-grp"><td colspan="3">M3 · 强化学习（REINFORCEMENT LEARNING）<span class="ed-grp-wk">5 周 · 第 12–16 周</span></td></tr>
<tr><td>12</td><td>强化学习与 DQN</td><td>MDP、Bellman 方程、TD、Q-Learning、DQN 与 Double DQN</td></tr>
<tr><td>13</td><td>PPO 深度强化学习</td><td>策略梯度、Actor-Critic、优势估计（GAE）、PPO 与 SAC</td></tr>
<tr><td>14</td><td>后训练与偏好对齐</td><td>Base 到 Instruct、SFT / LoRA、RLHF、DPO 闭式推导与蒸馏</td></tr>
<tr><td>15</td><td>Test-Time Scaling</td><td>推理时扩展律、过程验证（PRM）、RLVR、GRPO 与长思维链</td></tr>
<tr><td>16</td><td>Model-Based RL</td><td>可微动力学世界模型、MuJoCo 仿真、域随机化与 Sim2Real</td></tr>
<tr class="ed-sched-grp"><td colspan="3">M4 · Agent 与前沿（AI AGENTS &amp; FUTURE）<span class="ed-grp-wk">4 周 · 第 17–20 周</span></td></tr>
<tr><td>17</td><td>Agent Framework</td><td>ReAct / Plan-and-Execute 控制循环、RAG 机理与上下文工程</td></tr>
<tr><td>18</td><td>Agent Harness</td><td>确定性状态机、工具权限沙箱、自动化 Evals 与轨迹观测</td></tr>
<tr><td>19</td><td>Agent 软硬系统设计</td><td>MCP 协议、传感器与机器人执行器接入、物理空间三层护栏</td></tr>
<tr><td>20</td><td>前沿议题与 AI Future</td><td>3DGS 空间智能、世界动作模型（WAM）、可解释性与 AGI 瓶颈</td></tr>
</tbody>
</table>

<span class="ed-pitch-badge">FINAL PITCH</span>
<h5>结营大项目与路演</h5>

<p>第 20 周后另约专场：独立或跨背景组队现场演示可运行的 AI / 物理 AI / 软硬件产品原型，按黑客松评委与早期投资人标准直面 5 Whys 深度追问，并沉淀可复现代码仓。</p>

<p class="ed-manual-note"><strong>更详细内容参见项目手册</strong>：本页精简展示 20 周核心技术主线；完整每周工程实践细节、环境说明与常见问题，请参见独立《人工智能第一性原理专项计划 · 项目手册》（私信偃师傅即可获取）。</p>

<p class="ed-proj-kicker">02 · PRODUCT THINKING &amp; YANSHI OWL CLUB</p>

### 产品思维闭环与猫头鹰俱乐部

只懂公式和代码还做不出真正能用的产品。20 周里，我们会把产品实战飞轮揉进每周动手实作与结营作品，结营后汇入跨期小圈子继续同行。

<strong>LOGIC MAP · 第一性原理 × AI 时代产品实战闭环</strong>
<span>从底层原理到真实产品的能力架构</span>

<svg viewBox="0 0 470 166" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="AI 第一性原理与产品思维三维闭环逻辑图">
<rect x="2" y="4" width="110" height="158" rx="3" fill="#191c1d"/>
<text x="11" y="21" font-family="HarmonyOS Sans SC, sans-serif" font-size="10.5" font-weight="700" fill="#ffffff">AI 第一性原理</text>
<text x="11" y="34" font-family="LXGW WenKai, sans-serif" font-size="9.5" fill="#c7c0b5">20 周硬核底座</text>
<rect x="10" y="43" width="94" height="24" rx="2" fill="#25292b" stroke="#3c4245" stroke-width="0.7"/>
<text x="16" y="58.5" font-family="LXGW WenKai, sans-serif" font-size="9.5" fill="#f4f1ea">M1 深度学习 · 6周</text>
<rect x="10" y="72" width="94" height="24" rx="2" fill="#25292b" stroke="#3c4245" stroke-width="0.7"/>
<text x="16" y="87.5" font-family="LXGW WenKai, sans-serif" font-size="9.5" fill="#f4f1ea">M2 基座模型 · 5周</text>
<rect x="10" y="101" width="94" height="24" rx="2" fill="#25292b" stroke="#3c4245" stroke-width="0.7"/>
<text x="16" y="116.5" font-family="LXGW WenKai, sans-serif" font-size="9.5" fill="#f4f1ea">M3 强化学习 · 5周</text>
<rect x="10" y="130" width="94" height="24" rx="2" fill="#25292b" stroke="#3c4245" stroke-width="0.7"/>
<text x="16" y="145.5" font-family="LXGW WenKai, sans-serif" font-size="9.5" fill="#f4f1ea">M4 Agent · 4周</text>
<line x1="113" y1="83" x2="128" y2="83" stroke="#191c1d" stroke-width="1.3"/>
<polygon points="128,79.5 134,83 128,86.5" fill="#191c1d"/>
<rect x="135" y="4" width="218" height="158" rx="3" fill="#fbf9f5" stroke="#191c1d" stroke-width="1"/>
<rect x="135" y="4" width="218" height="3" fill="#b5452c"/>
<text x="143" y="21" font-family="HarmonyOS Sans SC, sans-serif" font-size="9.6" font-weight="700" fill="#b5452c">产品思维三维闭环</text>
<text x="345" y="21" text-anchor="end" font-family="LXGW WenKai, sans-serif" font-size="9.5" fill="#6b706d">揉进 20 周项目</text>
<rect x="143" y="29" width="94" height="50" rx="2.5" fill="#ffffff" stroke="#cfc7b9" stroke-width="0.8"/>
<text x="150" y="44" font-family="HarmonyOS Sans SC, sans-serif" font-size="9.8" font-weight="700" fill="#191c1d">01 价值洞察</text>
<text x="150" y="58.5" font-family="LXGW WenKai, sans-serif" font-size="9.5" fill="#b5452c">供需错配 × 拐点</text>
<text x="150" y="72" font-family="LXGW WenKai, sans-serif" font-size="9.5" fill="#595e5b">调研 · 真需求</text>
<line x1="238" y1="54" x2="246" y2="54" stroke="#191c1d" stroke-width="1.2"/>
<polygon points="246,51 251,54 246,57" fill="#191c1d"/>
<rect x="252" y="29" width="94" height="50" rx="2.5" fill="#ffffff" stroke="#cfc7b9" stroke-width="0.8"/>
<text x="259" y="44" font-family="HarmonyOS Sans SC, sans-serif" font-size="9.8" font-weight="700" fill="#191c1d">02 极速验证</text>
<text x="259" y="58.5" font-family="LXGW WenKai, sans-serif" font-size="9.5" fill="#b5452c">假设压缩 × 迭代</text>
<text x="259" y="72" font-family="LXGW WenKai, sans-serif" font-size="9.5" fill="#595e5b">原型 · 分层 · 评测</text>
<rect x="198" y="86" width="92" height="17" rx="2" fill="#191c1d"/>
<text x="244" y="98" text-anchor="middle" font-family="HarmonyOS Sans SC, sans-serif" font-size="9.5" font-weight="700" fill="#ffffff">AI 时代迭代飞轮</text>
<path d="M 304 79 L 304 132 L 298 132" fill="none" stroke="#191c1d" stroke-width="1.1"/>
<polygon points="299,129 293,132 299,135" fill="#191c1d"/>
<rect x="195" y="109" width="97" height="46" rx="2.5" fill="#ffffff" stroke="#b5452c" stroke-width="0.9"/>
<text x="202" y="123" font-family="HarmonyOS Sans SC, sans-serif" font-size="9.8" font-weight="700" fill="#191c1d">03 实证表达</text>
<text x="202" y="136.5" font-family="LXGW WenKai, sans-serif" font-size="9.5" fill="#b5452c">认知压缩 × Demo</text>
<text x="202" y="149.5" font-family="LXGW WenKai, sans-serif" font-size="9.5" fill="#595e5b">路演 · 黑客松问答</text>
<path d="M 194 132 L 168 132 L 168 85" fill="none" stroke="#b5452c" stroke-width="1.1" stroke-dasharray="3 2"/>
<polygon points="165,86 168,80 171,86" fill="#b5452c"/>
<text x="141" y="109" font-family="LXGW WenKai, sans-serif" font-size="9.5" fill="#b5452c">反馈</text>
<text x="141" y="121" font-family="LXGW WenKai, sans-serif" font-size="9.5" fill="#b5452c">回流</text>
<line x1="354" y1="83" x2="368" y2="83" stroke="#b5452c" stroke-width="1.3"/>
<polygon points="368,79.5 374,83 368,86.5" fill="#b5452c"/>
<rect x="375" y="4" width="93" height="158" rx="3" fill="#ffffff" stroke="#ddd6ca" stroke-width="0.9"/>
<rect x="375" y="4" width="93" height="3" fill="#b5452c"/>
<text x="383" y="21" font-family="HarmonyOS Sans SC, sans-serif" font-size="9.6" font-weight="700" fill="#b5452c">下游自然结果</text>
<rect x="383" y="30" width="77" height="26" rx="2" fill="#fbf9f5" stroke="#ddd6ca" stroke-width="0.7"/>
<rect x="383" y="30" width="2.5" height="26" fill="#b5452c"/>
<text x="392" y="46.5" font-family="HarmonyOS Sans SC, sans-serif" font-size="9.6" font-weight="700" fill="#191c1d">参加黑客松</text>
<rect x="383" y="62" width="77" height="26" rx="2" fill="#fbf9f5" stroke="#ddd6ca" stroke-width="0.7"/>
<rect x="383" y="62" width="2.5" height="26" fill="#b5452c"/>
<text x="392" y="78.5" font-family="HarmonyOS Sans SC, sans-serif" font-size="9.6" font-weight="700" fill="#191c1d">比赛与路演</text>
<rect x="383" y="94" width="77" height="26" rx="2" fill="#fbf9f5" stroke="#ddd6ca" stroke-width="0.7"/>
<rect x="383" y="94" width="2.5" height="26" fill="#b5452c"/>
<text x="392" y="110.5" font-family="HarmonyOS Sans SC, sans-serif" font-size="9.6" font-weight="700" fill="#191c1d">做独立产品</text>
<rect x="383" y="126" width="77" height="26" rx="2" fill="#fbf9f5" stroke="#ddd6ca" stroke-width="0.7"/>
<rect x="383" y="126" width="2.5" height="26" fill="#b5452c"/>
<text x="392" y="142.5" font-family="HarmonyOS Sans SC, sans-serif" font-size="9.6" font-weight="700" fill="#191c1d">创业起步</text>
</svg>

<h5>01 价值洞察</h5>
<p class="ed-pt-formula">供需错配 × 技术拐点</p>
<p class="ed-pt-body">翻论文与竞品做一手调研，用延迟、成本与准确率找准切口。</p>

<h5>02 极速验证</h5>
<p class="ed-pt-formula">假设压缩 × AI 迭代</p>
<p class="ed-pt-body">借 AI 工具几天做出软硬原型，划清模型推理与确定性护栏边界。</p>

<h5>03 实证表达</h5>
<p class="ed-pt-formula">认知压缩 × 真实 Demo</p>
<p class="ed-pt-body">做出外行懂价值、内行看深度的现场原型，练熟黑客松路演与追问。</p>

<h4>周四夜一起造物的人，结营后继续同行</h4>
<p>比起大而泛的线上群，我们更看重真刀真枪一起写过代码的同行者。每期 4–6 位跨背景成员结营后汇入猫头鹰俱乐部，持续共享业界学界一手动态、岗位与沙龙机会，随时组队打黑客松或落地新产品。</p>

<h5>偃师傅亲自带领 · 逐份评代码</h5>
<p>不转包外聘，4–6 人每份作业与架构取舍逐一过审，卡点当场拆透。</p>

<h5>跨背景 4–6 人互补组队</h5>
<p>汇聚 HW 硬件、SW 软件、AI 研究、PM 产品与 DS 设计五类长板，自然补位。</p>

<h5>零真机/高配显卡也能全程跑通</h5>
<p>算力实验按需租用单卡云 GPU，物理 AI 与硬件系统在仿真完整验证，有真机可直接接入。</p>

<h5>偃师生态联动与作品署名展示</h5>
<p>扎实且愿意公开的结营作品，有机会在偃师造物官网与「偃师傅造机器人」渠道署名展示。</p>

<p><strong>有兴趣私信偃师傅聊聊</strong>（开场白参考，可索取完整《项目手册》）：</p>
<p>“你好偃师傅，我刚看完「人工智能第一性原理专项计划」的简介，想领取完整《项目手册》并聊聊是否适合。我的背景偏【HW 硬件 / SW 软件 / AI 研究 / PM 产品 / DS 设计】，这 5 个月最想攻克【写清你的核心目标】，想了解当前余位与开营排期。”</p>

## 四、偃师傅插件（v1.0.0）

<!-- 2026-12-11 核对已发布标签 yanshifu-plugin-cn v1.0.0 (87810b8)：
  插件仓库：https://github.com/Yanshi-Robotics/yanshifu-plugin-cn
  发布包固定入口：https://github.com/Yanshi-Robotics/yanshifu-plugin-cn/releases/latest/download/yanshifu-plugin-cn.tgz
  核心架构：8 技能（yanshifu / help / ask / build / train / debug / report / update）、四域零代码知识库（general / algorithms / ecosystem / seasons）、算法入库代码现写、DSH / Antigravity / Kimi Code / OpenAI Codex 四宿主原生适配、manifest.json v1 SHA-256 原子热更新。
  本节与 DeepSeek-Harness安装指南.md 在出版时合为第六章；不重复维护 DSH 正文。
-->

### 偃师傅插件 v1.0.0：从 3 技能升级为全流程 8 技能

偃师傅插件已正式发布 **`v1.0.0`**，从早期仅做第一季资料查询的 3 技能测试包，升级为覆盖立项搭建、训练核查、只读排障、LaTeX 实验报告与多季知识库的全流程具身智能开发插件。

插件遵循「算法入库、代码现写」原则：知识库里不塞写死关节维数或相机键名的固定业务脚本，而是把数学定义、判定阈值、框架源码雷区（如 LeRobot 0.6.1 的增强参数覆盖、tqdm 步数舍入、跨机路径残留）与开源档案沉淀成四域纯 Markdown 规约（`general` 通用方法论与硬件档位、`algorithms` 算法规约、`ecosystem` 偃师造物公开 9 个 GitHub 仓 / 12 个 HF 模型 / 6 个数据集、`seasons` 第一季 EP1–EP18 体系）。当你发起任务时，AI 助手先只读查看你手头真实的目录、日志和硬件规格，再按规约现场写出贴合当前项目的最小代码。

### 四宿主安装与从旧版升级

`yanshifu v1.0.0` 原生支持 DeepSeek Harness (DSH)、Antigravity、Kimi Code、OpenAI Codex 四种宿主：

| 宿主 | 推荐安装方式 | 常用调用方式 | 生效方式 |
|---|---|---|---|
| **DeepSeek Harness (DSH)** | `dsh plugin add`（或下方 Release 包） | `/yanshifu` · `/yanshifu debug` · `/debug` | 即时生效 |
| **Antigravity** | `install.py --host antigravity`（原生插件） | `/yanshifu` · `/yanshifu report` · 自然语言 | 新会话生效 |
| **Kimi Code** | `install.py --host kimi`（共读用 `--host agents`） | `/skill:yanshifu` · `/skill:debug` · `/skill:report` | 新会话生效 |
| **OpenAI Codex** | `install.py --host codex --enable-codex-skills` | `$yanshifu` · `$debug` · `$report` | 开启 skills 重启 |

DSH 一键安装提示词（直接发给已配好的 DSH 助手即可自动完成安装与核对）：

```text
帮我安装开源插件 yanshifu v1.0.0（仓库：github:Yanshi-Robotics/yanshifu-plugin-cn）。
如果连不上 GitHub，改用官方 Release 压缩包：
https://github.com/Yanshi-Robotics/yanshifu-plugin-cn/releases/latest/download/yanshifu-plugin-cn.tgz

装完请确认 yanshifu、help、ask、build、train、debug、report、update 全部 8 个技能齐全，
并运行一次 /yanshifu help 验证可用。不要操作相机、串口或电机。
```

Antigravity、Kimi Code 与 Codex 终端安装命令（支持 `--dry-run` 预演与 `--force` 自动备份旧目录）：

```bash
git clone https://github.com/Yanshi-Robotics/yanshifu-plugin-cn.git
cd yanshifu-plugin-cn
python3 scripts/install.py --list-targets
python3 scripts/install.py --host antigravity
python3 scripts/install.py --host kimi
python3 scripts/install.py --host codex --enable-codex-skills
```

**从 `v0.6.0` 或更早版本升级**：旧版 3 技能包采用固定 6 文件热更新契约，不能通过旧版 `/yanshifu update` 直接升到 `v1.0.0`。升级时直接重装完整插件：DSH 重新运行上方 `dsh plugin add`，脚本安装用户拉取最新仓库后执行 `python3 scripts/install.py --host <原宿主> --force`（原目录会自动备份），装完核对版本号为 `1.0.0` 且 8 个技能齐全即可。

### 八大技能全景速查与单入口路由

平时只需记住 **`/yanshifu`** 一个总入口，直接用自然语言说明需求，插件会自动探测工作区并路由到对应专职子技能；想一步直达时也可以显式调用 `/yanshifu <子技能>`：

| 技能 | 定位 | 核心能力与典型用途 | 触发示例 |
|---|---|---|---|
| `/yanshifu` | 总控入口与自动路由 | 只读探测当前具身项目目录、配置与日志，梳理下一步并自动分流至 7 个子技能 | “我准备做 EP18 采集，先看目录与日志还缺什么” |
| `/yanshifu help` | 全功能指引 | 一屏展示 8 技能分工、算法入库理念与四类用户起步路径 | `/yanshifu help` |
| `/yanshifu ask` | 四域知识库检索 | 查通用方法论、硬件档位、算法规约、偃师开源生态与第一季 EP1–EP18 资料 | `/yanshifu ask 16GB 显存能训哪些 VLA` |
| `/yanshifu build` | 立项设计与脚手架 | 评估可行性与三层架构、设计抗因果混淆采数矩阵、现写隔离工作区或 Colab 脚本 | `/yanshifu build 搭三分类分拣工作区` |
| `/yanshifu train` | 训练避坑与安全部署 | 策略与算力选型、数据清洗与 π₀.₅ 分位修补、超参核查、离线选点与安全撤退 | `/yanshifu train 检查我的训练命令有没有坑` |
| `/yanshifu debug` | 全栈只读排障 | 5 步证据优先漏斗：电脑硬件体检与串口日志诊断、数据集法医、训练日志精确步数解析、离线反事实探针 | `/yanshifu debug 模型不看图只背关节角` |
| `/yanshifu report` | LaTeX 实验报告 | 读取真实训练日志与指标，现画矢量图与三线表，本地编译 PDF 或输出 Overleaf 包 | `/yanshifu report 整理本次消融实验 PDF` |
| `/yanshifu update` | 知识库原子热更新 | 按 `manifest.json` v1 全量 SHA-256 核验并原子更新四域知识库 | `/yanshifu update` |

### 典型协作流与提问模板

一个完整的实验或毕业设计可以顺着五步串起来：先用 `/yanshifu build` 定好任务边界与采数矩阵；采完数后用 `/yanshifu debug` 做数据集法医检查；通过后用 `/yanshifu train` 核查增强配置与训练命令；真机抓偏、报错或需要电脑快速体检时回到 `/yanshifu debug` 查日志与跑离线反事实探针；最后用 `/yanshifu report` 把真实数据与图表整理成规范的 LaTeX PDF 实验报告。

遇到采集、训练或真机执行问题时，把命令、完整报错和现场布置一起发给插件，定位最准：

```text
/yanshifu debug
当前进度：〔填写 EP 期数或自定义任务名〕
本次目标：〔填写准备完成的操作〕
执行命令与完整报错：〔粘贴终端输出，先去掉密钥〕
相关文件或日志：〔填写工作区内的实际路径，如 ~/lerobot-doctor/report-latest.json〕
现场观察：〔填写已经看到的现象，未观察到的不要猜测〕

请按对应规约先做只读取证，给出根因判断、最小修改建议与复检步骤。
涉及相机、串口、电机、校准或上电运动的命令只写给我，由我核对后亲手执行。
```

关于插件安全操作责任与宿主/模型服务边界，见末章「免责声明与使用条款」。

## 五、节目目录说明

### 第一季简介

《一起手搓机器人》第一季用 LeRobot SO-101 主从双臂学习具身智能。Leader（主臂）由人带动示教，Follower（从臂）同步复现动作；录下的示范数据用于训练模型，再让从臂执行真实桌面任务。

全季重构为 **10 个核心模块**：先完成双臂组装、通信校准、遥操控制与第一个 ACT 零食入盒闭环（模块 1–3，已更新至 EP16，含 ACT 底层原理 EP15-1 至 EP15-4 四篇）；紧接着进入**模块 4“零食分拣：VLA与智能体”**（同台实践 SmolVLA、π₀.₅、GR00T N1.7 与零食分拣工厂，本指南已在第八章以“抢先预习资料”形式提前放出）；随后沿 Sim2Real 强化学习乒乓球、朴素 VLM 空间推理边界、NERV 0.9.1 智能体与几何工具协同、Real2Sim2Real 五层汉诺塔、杂乱困难零食分拣层层递进，最终以 **SO-101 智能下棋机器人**人机对弈收官（原世界模型模块移至后续季展开）。

节目目录中标为“已更新”的项列实际 EP 编号；模块 4 标为“预习资料”，点击可直达第八章对应小节，最终正片录制与播出顺序以实际发布为准；其余模块标为“计划中”，不承诺最终总期数或发布时间。

### 观看、资料、橱窗

在抖音、Bilibili 搜索“偃师傅造机器人”，观看“一起手搓机器人 第一季”节目。配套资料在抖音资料群中获取，相关商品在抖音主页的橱窗中查看。

每期程序在[第一季开源代码仓](https://github.com/Yanshi-Robotics/Lets-Build-Robots-S1-SO101)，获取方法见[GitHub与国内镜像源](#github)。本指南随节目同步更新，以资料群中的最新版本为准。实操中的其他疑问，可以使用[偃师傅插件](#agent)查询资料或结合项目日志排查。

## Appendix. EP Review

每一集先列主要内容和注意事项，再收录对应的清单、图表与操作指南。每出一集加一小节。

### EP1 · 适合从零学起的具身机械臂

**主要内容**

这一季做一对 SO-101 机械臂：从 3D 打印、组装、上电，到让它靠人手示范学会动作。偃师傅先讲了自己之前买步进电机臂的经历，接线、焊接、回零撞杆，最后拆了；然后转到 LeRobot，Hugging Face 的开源机器人套件，SO-101 是它的入门臂。这条路的核心是一对主从臂：人手带着主臂（Leader）做几遍，从臂（Follower）照着学，不用自己写运动学。

<h4 style="margin:0 0 2pt;">机器人核心能力对比</h4>
<p style="margin-bottom:0;">步进机械臂侧重运动控制，工业机械臂侧重生产作业，人形机器人还要协调行走与平衡。本季的 SO-101 用于桌面轻物抓取，通过主从遥操作记录示范，再用数据训练模型。</p>
〔配图：机器人核心能力对比.png〕

**注意事项**

- 主臂人手示教、从臂执行，两者别弄反。以前视频里常见的单独一台机械臂，相当于从臂。
- 学习期别上复杂的臂。步进电机臂便宜，但接线焊接麻烦、撞坏了拆不下来，时间都耗在硬件上。
- SO-101 是入门级，力气和精度都有限，它的价值是一次示范就能学、整套开源、坏了能自己打印。

### EP2 · 一千多块钱就能搞定的具身机械臂

**主要内容**

先答股东们问得最多的几个问题：具身智能机械臂和传统机械臂的区别、电脑要什么配置、电脑不行怎么办、要不要科班出身（电脑问题见第三、四章，其余课程问题可用第六章插件查询）。然后逐项过一遍组装一台 SO-101 要买什么、各花多少钱，就是第3.2节的 BOM。最后演示自己 3D 打印：去官方仓库找 STL、在 Bambu Studio 里切片、设树状支撑（EP2“自己 3D 打印”）。

**注意事项**

- 结构件两条路：自己有打印机就打，没有就买打印好的；两条路的成本和时间在第3.2节。
- 电机、控制板、电源、线缆按第3.2节和 EP2“装配清单”的规格买，型号后缀不能互换。
- 切片先打一个测试件再打整套，支撑用树状，方向和参数照 EP2“自己 3D 打印”。
- 电脑配置不够可以先看第二节的四档，训练可以放到云端，不用为这一季买电脑。

#### 装配清单

组装前要把东西分成 Follower、Leader 和公共工具三区，所以下面按舵机、控制与线缆、打印件、螺丝、同步配件、工具六类列。全程断电装配，控制板和总线在 EP5 装，上电在 EP6 之后。

##### 舵机：12 台、三种后缀

两臂共 12 台飞特 STS3215 总线舵机，都是 7.4 V 版。型号后缀 C001、C044、C046 表示不同的减速比，不是总线 ID，三种不能互换，装错了遥操作时手感和力矩不对，不会当场报错。电机和包装要成对保存，包装侧面的 Code 字段才能确认后缀。

| 机械臂 | 关节 | 标签 | 型号 | 减速比 |
|---|---|---|---|---|
| Follower | 基座、肩部、肘部、腕部俯仰、腕部旋转、夹爪 | F1–F6 | ST-3215-C001 | 1:345 |
| Leader | 基座 | L1 | ST-3215-C044 | 1:191 |
| Leader | 肩部 | L2 | ST-3215-C001 | 1:345 |
| Leader | 肘部 | L3 | ST-3215-C044 | 1:191 |
| Leader | 腕部俯仰 | L4 | ST-3215-C046 | 1:147 |
| Leader | 腕部旋转 | L5 | ST-3215-C046 | 1:147 |
| Leader | 扳机 | L6 | ST-3215-C046 | 1:147 |

合计 C001 7 台、C044 2 台、C046 3 台。每条总线上的六台各写一个 ID 1 到 6，两臂各一条独立总线，所以两边都用 1 到 6，互不冲突。写 ID 在装配之前做，装进臂里再逐台分离就难了。

EP2 里提过有人换 12 V 版舵机。那要整条供电链都按 12 V 配，一台 7.4 V 电机接到 12 V 的线上会烧坏，课程只按 7.4 V 版写。

##### 控制板、电源与线缆

电脑那头是 USB，电机那头是三针总线，中间靠控制板接上；电机的力气不从 USB 来，另有一路 DC 电源直接供给控制板。所以每臂需要下面四样。

| 物料 | 数量 | 规格 |
|---|---|---|
| 微雪 Bus Servo Adapter (A) | 2 块，每臂 1 块 | SKU 25514；USB-C 口接电脑，DC5521 口接电源，三针口接电机；USB 模式两只跳线都拨到 B。两臂不共用一块板 |
| 微雪 5 V、4 A 电源 | 2 个，每臂 1 个 | 型号 PSU-5V4A-5.5-2.1-CN，SKU 26938，中规插头，DC5521 插头。中国大陆以外换当地插头版本，5 V、4 A 和 DC5521 不变 |
| USB-C 数据线 | 2 条，每臂 1 条 | 控制板端是 USB-C 公头，电脑端按自己的接口选 USB-A 或 USB-C。商品页要写明支持数据或同步，并标 480 Mbps；只写快充的充电线不行 |
| 5264-3P 三针线 | 每臂 6 条，共 12 条 | 15 cm，黑红白三芯，两端直通。随舵机附带，本批 12 个电机每盒 1 条；缺了按缺口补 0 到 2 条 |

这里要注意，电机都是 7.4 V 版本，但电源买 5 V 的就够用了。官方文档提到 6 V 供电比 5 V 力气大一点；而 5 V、4 A、DC5521 的电源最好买，官方 BOM 和常见整套件配的也都是 5 V，所以本指南就用这一档。如果你想用更大的扭矩，可以用 12 V 的电机和电源，详情参考官方文档中关于 12 V 的讲解。对于一般的用户和任务，7.4 V 电机和 5 V 电源就够用了。

三针线的线序：黑接控制板 G，红接 V，白接 D。白线是半双工信号线，收和发轮流用同一根线。通电前用万用表通断档逐条测黑对黑、红对红、白对白导通，三根线之间无短路。USB 只传数据，DC 只供电，两者不能互相代替。

##### 打印件：Leader 12 件、Follower 11 件

两臂共用 9 种结构件，每种各打 1 件；Leader 另有 3 件末端件，Follower 另有 2 件。文件名照抄，装配时按文件名取件。

| 用在哪 | 文件 |
|---|---|
| 两臂共用，各 1 件 | `Base_motor_holder_SO101.stl`、`Base_SO101.stl`、`Motor_holder_SO101_Base.stl`、`Motor_holder_SO101_Wrist.stl`、`Under_arm_SO101.stl`、`Upper_arm_SO101.stl`、`Rotation_Pitch_SO101.stl`、`Wrist_Roll_Pitch_SO101.stl`、`WaveShare_Mounting_Plate_SO101.stl` |
| Leader 末端 | `Wrist_Roll_SO101.stl`、`Handle_SO101.stl`、`Trigger_SO101.stl` |
| Follower 末端 | `Wrist_Roll_Follower_SO101.stl`、`Moving_Jaw_SO101.stl` |

两件腕部回转件外形接近，`Wrist_Roll_SO101.stl` 是 Leader 的，`Wrist_Roll_Follower_SO101.stl` 是 Follower 的。用偃师造物的控制板平台时，那一臂的 `WaveShare_Mounting_Plate_SO101.stl` 可以不打。

##### 舵盘与螺丝

飞特舵机的配件袋里已经有一整套装配件，先清点再决定要不要买螺丝。每台附：1 个 25T 齿舵盘，中心带花键，装输出轴一侧并用中心螺钉锁紧；1 个无齿支撑盘，中心是光孔，装背面空转轴一侧，不加中心螺钉；舵盘中心螺钉；平头机螺钉，拧进电机自身螺纹的位置；锥尖自攻螺丝，拧进 3D 打印件的位置，因为打印件的孔没有预制螺纹。看到尖头螺丝不要当成发错货。

本批实物装完 Leader 和 Follower 后确认，随附的这套配件覆盖了全部装配位，另买的 M2 × 6 mm 和 M3 × 6 mm 一枚都没用上。所以这两种只作备用：M2 × 6 mm 一包 200 枚，M3 × 6 mm 一包 100 枚，随附件缺失或损坏时才买。官方给的单关节 M2 用量是 4 枚固定电机加 2 枚固定支架。装配时三类螺丝分盒放，机螺钉和自攻螺丝头型接近、螺纹完全不同，拧错位置会滑牙。

##### 同步配件

偃师傅的橱窗一套 29.9 元，含三件优化的支架和配套的螺丝、垫片等。三件支架替换或补充官方件，它们的 STL 公开在开源代码仓的 `Yanshifu-DIY-STL-Files` 文件夹，仓库网址在本资料开头的链接表里，有打印机可以自己打，螺丝、螺母和垫片照下表自己配。这套配件不是必需项，官方件也能把两条臂装起来；用它是为了装配更省事。

| 配件 | 数量 | 配套螺丝 |
|---|---|---|
| 控制板平台（螺丝沉槽版） | 每臂 1 件，替换官方安装板 | 每个平台 4 枚 M2.5 × 5 mm，两臂 8 枚 |
| 腕部相机支架（窄版） | 1 件，装在 Follower 腕部，配 HF867-720P 相机 | 2 个 M3 六角螺母、2 枚 M3 螺丝、2 片 M3 垫片。螺丝长度在 4 到 8 mm 之间按实物定，课程实测长度待补；垫不垫、垫多厚待补 |
| 手机支架相机转接件 | 1 件，卡进俯视相机后整体 70 mm 宽，直接夹在手机夹上 | 不需要螺丝 |

文件名照抄，装配时按文件名取件：

| 用在哪 | 文件 |
|---|---|
| 控制板平台，两臂各 1 件 | `SO101_Waveshare_M25_Screw_Mount.stl` |
| 腕部相机支架 | `SO101_clip_wrist_mount_C-notch-side_narrow.stl` |
| 手机支架相机转接件 | `SO101_Camera_Phone_Holder_Adapter_70mm.stl` |

M3 螺母买普通六角螺母，对边 5.5 mm、厚 2.4 mm；尼龙锁紧螺母约 4 mm 厚，放不进腕部 3.30 mm 深的六角凹槽。

##### 工具

十字螺丝刀 #0 和 #1，M2 用 #0 或 #1，M2.5 和 M3 用 #1。G 字夹 4 个，每臂 2 个，3 英寸款开口 72 mm、喉深 41 mm；桌板加底座厚度不超过 55 到 60 mm、夹持点离桌边不超过 35 mm 才选 3 英寸，否则改 4 英寸，夹面加防滑垫。桌夹式悬臂相机支架 1 个，手机夹款。万用表 1 只，测三针线导通。可移除标签和记号笔，写号后给每台电机贴 F1 到 F6、L1 到 L6。电脑后置 USB 口不够时再买延长线或有源 Hub，摄像头优先直连主机，控制板可以进 Hub。

#### 自己 3D 打印

打印这一步的坑集中在三处：文件拿错、尺寸没试就打整套、支撑堵了螺丝孔。下面按找文件、打测试件、切片三步走。

##### 去哪找文件

官方文件在 SO-101 硬件仓库的 `STL/SO101` 目录，课程锁定提交 7629d2a。这个目录下有三个文件夹。

| 文件夹 | 文件 | 怎么用 |
|---|---|---|
| Leader | `Ender_Leader_SO101.stl`、`Prusa_Leader_SO101.stl` | 主臂整板，一个文件含全部 12 件 |
| Follower | `Ender_Follower_SO101.stl`、`Prusa_Follower_SO101.stl` | 从臂整板，一个文件含全部 11 件 |
| Individual | 16 个单件 STL | 自己排板、补打单件或换控制板安装板时用 |

Ender 版和 Prusa 版是同一套零件的两种排板，只打一套。Ender 版面向 220 × 220 mm 的打印平台，是 ASCII 格式，约 24 MiB；Prusa 版面向 205 × 250 mm 平台，是二进制格式，约 5 MiB，零件和三角面数完全相同，文件大小的差别不代表缩放错了。拓竹 A1 的平台是 256 × 256 mm，可以直接用 Ender 版起步，切片后在预览里确认整板放得下。`Individual` 里的 `SO101 Assembly.stl` 是装好的整臂参考模型，约 36 MiB，只用来对照外形，不要切片、不要打印；两块控制板安装板二选一，微雪板用 `WaveShare_Mounting_Plate_SO101.stl`。

同步配件的三件支架不在官方仓库。三件各是哪个文件、配什么螺丝，见本集“装配清单”中的“同步配件”；打印文件在开源代码仓：https://github.com/Yanshi-Robotics/Lets-Build-Robots-S1-SO101/tree/main/Yanshifu-DIY-STL-Files

##### 先打测试件

整套零件要打一整天，尺寸不对就全废了，所以先打配合测试件。`STL/Gauges` 目录里取 `Gauge_0.STL` 和 `Gauge_tight_1.STL`，打完拿实物 STS3215 电机试插；手上没有电机，改打 `Lego_Size_Test_02_zero.STL` 和 `Lego_Size_Test_02_minuspoint1.STL`，用乐高积木试。测试件不通过就先调打印机和切片参数，不要去缩放机械臂零件。

##### 切片设置

课程用拓竹 A1，切片软件是它配套的 Bambu Studio；其他打印机按自己的平台重新排板。下面是打测试件的起始值，测试件通过之后再记为自己机器的已验证配置。

| 设置 | 起始值 |
|---|---|
| 工艺 | FDM 熔融沉积 |
| 材料 | PLA+ |
| 喷嘴 | 0.4 mm；官方还允许 0.6 mm |
| 层高 | 0.20 mm；0.6 mm 喷嘴对应官方 0.40 mm |
| 填充率 | 15% 起步；官方外包打印文档另写 20%，打整套前用测试件定下来 |
| 支撑 | 启用；与水平面夹角大于 45° 的斜面不加；水平轴的螺丝孔里不能有支撑 |
| 打印板 | 校准并清洁；胶棒只在打印板或打印机说明要求时用 |
| 缩放 | 100%，测试件没通过前不打整套 |

支撑是最容易出问题的一项。整板导入后切片，软件会提示有悬空结构需要支撑，这时把支撑打开，类型选树状（tree）：树状支撑和零件分得清，打完也好摘，偃师傅一般选它。切好后把预览切到 line type 视图，支撑和零件会用不同颜色显示，检查一遍水平轴的螺丝孔里有没有生成支撑，堵住了螺丝就拧不进去。确认没问题再发给打印机。A1 打完两台臂约 24 小时。

### EP3 · 一起来配置电机

**主要内容**

给 12 台舵机各写一个 ID 和统一的波特率，让电脑认得出哪台是哪台。顺序是：先按 EP2“装配清单”的表给每台电机贴标签（F1 到 F6、L1 到 L6）；拿一台电机接控制板，三针线黑接 G、红接 V、白接 D；控制板接电源和 USB；电脑上装 LeRobot（Python 3.12，建一个 venv 虚拟环境）；用 `lerobot-find-port` 找到控制板的端口；用 `lerobot-setup-motors` 跟着引导程序，从夹爪（6 号）开始倒着写到 1 号；一块控制板配完 Follower 的六台再配 Leader 的六台。最后扫一遍总线，波特率 1000000 下 1 到 6 号都在，这台臂的电机就配好了。

**注意事项**

- 每换一台电机：先断电源，再拔三针线，接上下一台，再上电。带电插拔容易烧电机或控制板。
- 引导程序从夹爪开始，顺序是倒着的，6、5、4、3、2、1，两臂都一样。
- ID 和波特率写在电机里，控制板不用编号，一块板可以把 12 台全配完；装臂前配完，装进臂里再逐台分离就难了。
- Leader 和 Follower 的六台电机型号不同（EP2“装配清单”），贴标签时对好，型号后缀装错不会当场报错。
- 三针线的接口有方向，按头的形状插，插反了插不进。
- 控制板不能靠 USB 给电机供电，DC 电源必须接；USB 只传数据。
- 找端口时电脑上只接这一块控制板，引导程序让你拔 USB 就拔，少掉的那个端口就是它。
- 全套用 7.4 V 版最省心；有人把 Follower 换成 12 V 版，那供电链要整条按 12 V 配，课程只按 7.4 V 写。

#### 电机型号与标签对照指南

**先贴标签，再干任何别的事**。12 台电机外壳一模一样，配完 ID 不贴标签，装臂的时候就分不出哪台是哪台，只能一台一台接上电脑重读。拿到电机先按下面的表分成两组、贴上 F1 到 F6、L1 到 L6，之后所有步骤都只认标签取电机。下面是偃师傅贴好的 Follower 六台。

〔配图：偃师傅贴好标签的 Follower 六台电机，从左到右 F1 到 F6〕

12 台电机都是飞特（Feetech）STS3215 系列的总线舵机，7.4 V 版，外壳一模一样。型号尾巴上的 C001、C044、C046 是**减速比配置**，不是总线 ID，C001 和「1 号电机」没有任何关系。三种减速比对应不同的速度和力矩，必须按下表装，不能因为外壳一样就互换；装错了遥操作时手感和力矩不对，不会当场报错。

| 标签 | 机械臂 | 关节（屏幕上的名字） | 完整型号 | 减速比 | 写入 ID |
|---|---|---|---|---|---|
| F1 | Follower | 基座（`shoulder_pan`） | ST-3215-C001，7.4 V | 1:345 | 1 |
| F2 | Follower | 肩部（`shoulder_lift`） | ST-3215-C001，7.4 V | 1:345 | 2 |
| F3 | Follower | 肘部（`elbow_flex`） | ST-3215-C001，7.4 V | 1:345 | 3 |
| F4 | Follower | 腕部俯仰（`wrist_flex`） | ST-3215-C001，7.4 V | 1:345 | 4 |
| F5 | Follower | 腕部旋转（`wrist_roll`） | ST-3215-C001，7.4 V | 1:345 | 5 |
| F6 | Follower | 夹爪（`gripper`） | ST-3215-C001，7.4 V | 1:345 | 6 |
| L1 | Leader | 基座（`shoulder_pan`） | ST-3215-C044，7.4 V | 1:191 | 1 |
| L2 | Leader | 肩部（`shoulder_lift`） | ST-3215-C001，7.4 V | 1:345 | 2 |
| L3 | Leader | 肘部（`elbow_flex`） | ST-3215-C044，7.4 V | 1:191 | 3 |
| L4 | Leader | 腕部俯仰（`wrist_flex`） | ST-3215-C046，7.4 V | 1:147 | 4 |
| L5 | Leader | 腕部旋转（`wrist_roll`） | ST-3215-C046，7.4 V | 1:147 | 5 |
| L6 | Leader | 扳机（`gripper`） | ST-3215-C046，7.4 V | 1:147 | 6 |

合计 C001 7 台（Follower 六台加 Leader 的 L2）、C044 2 台（L1、L3）、C046 3 台（L4 到 L6）。F 是 Follower、L 是 Leader，数字是从基座数到末端的第几个关节；两臂各一条独立总线，所以 ID 都是 1 到 6，互不冲突。

怎么认型号：电机本体的铭牌能直接读出 7.4 V 和减速比，三种减速比和三个后缀一一对应（1:345 是 C001、1:191 是 C044、1:147 是 C046）；包装侧面的 Code 字段写着完整后缀。分类之前电机和包装成对放，包装一混就只能靠铭牌上的减速比认了。

贴标签时顺手筛一遍：外壳有裂、花键有损、插口松、针脚弯的，停用，找卖家或售后，不拆机修。发现有人把 Follower 六台换成 12 V 版的：那供电链要整条按 12 V 配，一台 7.4 V 电机接到 12 V 的线上会烧坏，课程只按 7.4 V 版写。

#### LeRobot 安装指南

装的是三样东西，版本都钉死：Python 3.12、一个叫 `.venv` 的虚拟环境、LeRobot 0.6.1 带飞特总线支持（`lerobot[feetech]==0.6.1`）。本集只装这一个包，不装训练、仿真、数据集那些。课程在 Ubuntu 24.04 上验证过，macOS 和 Windows 11 按 LeRobot 官方文档的路径写，偃师傅没有在真机上跑过，命令能照抄，端口名和权限命令不能照抄 Linux 的。

先进到你打算放课程文件的文件夹（比如克隆下来的开源代码仓），再按自己的系统跑对应那一块。每一行一条，前一条没报错再跑下一条。

**Linux · Ubuntu 24.04 · 终端**

课程验证过的路径。Ubuntu 24.04 自带 Python 3.12，直接开始。

```bash
python3.12 --version
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install "lerobot[feetech]==0.6.1"
python -m pip check
python -c "from lerobot.robots.so_follower import SOFollower; from lerobot.motors.feetech import FeetechMotorsBus; print('so101 + feetech ok')"
lerobot-setup-motors --help
```

**macOS · 终端**

Apple Silicon 和 Intel 都行。先从 Python 官网装好 3.12，然后命令和 Linux 完全一样。偃师傅没在 Mac 上跑过，命令按官方文档写。

```bash
python3.12 --version
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install "lerobot[feetech]==0.6.1"
python -m pip check
python -c "from lerobot.robots.so_follower import SOFollower; from lerobot.motors.feetech import FeetechMotorsBus; print('so101 + feetech ok')"
lerobot-setup-motors --help
```

**Windows 11 · PowerShell**

开始菜单搜 PowerShell 打开。用 Python 官方安装器装 3.12，它自带 `py` 启动器；激活脚本是 PowerShell 的，其余一样。偃师傅没在 Windows 上跑过，命令按官方文档写。

```powershell
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install "lerobot[feetech]==0.6.1"
python -m pip check
python -c "from lerobot.robots.so_follower import SOFollower; from lerobot.motors.feetech import FeetechMotorsBus; print('so101 + feetech ok')"
lerobot-setup-motors --help
```

装好了的判据是最后三条：`pip check` 打出 `No broken requirements found.`；导入检查打出 `so101 + feetech ok`；`lerobot-setup-motors --help` 能打出帮助。这三条都不碰硬件。别拿 `lerobot-find-port` 当安装验证，它这时没有控制板可找。

- 每开一个新终端都要先激活环境：Linux 和 macOS 是 `source .venv/bin/activate`，Windows 是 `.\.venv\Scripts\Activate.ps1`。后面所有命令都默认你已经激活了。
- Windows 上 `Activate.ps1` 被拦（提示脚本执行被禁用）时，Python 文档给的办法是 `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`。这条改的是系统安全策略，弄清后果、符合你电脑的管理规矩再用。
- Windows 上 pip 默认装的 PyTorch 不带 CUDA，本集用不到显卡，先不用管；到训练那几集再按第二节说的从 PyTorch 官方索引装一次。WSL 2 的串口要额外转发，初次装机别走这条路。
- 用 conda 的股东：`conda create -n lerobot-s1 python=3.12` 再 `conda activate lerobot-s1`，之后的 `pip install` 一样。conda 没在真机验证过，装的是同一个 0.6.1 就行。
- Linux 上整个环境约 6.6 GB（默认的 torch 带 CUDA），磁盘先留够。
- 装完先跑一次同目录那份《偃师傅的电脑体检指南》，一行命令，能一次看出这台电脑装的对不对、跑得动不动。

#### lerobot-find-port 控制板端口查找指南

目的：找出控制板在电脑上叫什么名字。后面的电机配置命令要填这个名字（`<FOLLOWER_PORT>`、`<LEADER_PORT>`），两块板各找一次，找到就写在板子的标签上。

准备：电脑上只插当前这一块控制板（另一块拔掉），USB-C 线接电脑；不用接电机，DC 电源也不用插，端口发现只看 USB 枚举。

做法：激活环境，跑 `lerobot-find-port`（它不接任何参数）。程序先列出电脑上现在所有端口，然后提示你把控制板的 USB 线拔掉、按 Enter；它再列一遍，少掉的那一个就是这块板，屏幕会直接打印出来。把 USB 插回去，另一块板重复一遍。

macOS 是个例外，那里别用这条。它在 macOS 上列的是 `/dev/tty*`，里面混着终端自己的伪设备，你开一个新的终端标签页就会多一个，于是它经常报 `More than one port was found` 而其实什么都没插拔。macOS 上改用 pyserial 自带的这条，插一块板跑一次、拔掉再跑一次，多出来的那个就是这块板：

```bash
python -m serial.tools.list_ports usb -v
```

端口长什么样，三个系统不一样：

- Linux：`/dev/ttyACM0` 这种。后面的数字按插入顺序分，拔了重插可能变；要稳定的名字用 `ls -l /dev/serial/by-id/` 里带控制板序列号的那一条（`/dev/serial/by-id/usb-…-if00`），它跟着板子走，可以直接填进后面的命令。
- macOS：`/dev/cu.usbmodem…` 这种，名字里带序列号，换 USB 口一般不变。以程序打出的完整路径为准。同一块板在 macOS 上有两个名字，`/dev/tty.` 开头的和 `/dev/cu.` 开头的，上面那条命令打印的是 `cu.` 那个，照抄它就行，不要自己改前缀。
- Windows：`COM7` 这种。系统按设备记住号，同一块板在同一台电脑上一般不变；换板、换电脑要重新找。

出错怎么办：

- Linux 报权限错误：先 `ls -l <端口>` 看设备属于哪个组，把自己加进那个组，然后完整退出登录再登进来。`chmod 666` 只能当临时诊断，不要当长期办法。macOS 和 Windows 不用任何权限命令。
- 只要拔过 USB 再插回，端口名就可能变（Linux 尤其），配置电机前不确定就按上面的做法重新找一次，以最新结果为准。
- 一个端口都列不出来：换一根标了「数据」或「480 Mbps」的 USB-C 线，只写快充的充电线不传数据（EP2“装配清单”）。

#### lerobot-setup-motors 电机配置引导指南

目的：往每台电机自己的芯片里写两样东西——这条臂内唯一的 ID（1 到 6）和统一的波特率 1000000。写进的是电机，跟哪块控制板写的无关，所以一块板可以把 12 台全配完。装臂前配完；装进臂里再逐台分离就难了。

准备：电脑接控制板的 USB-C；DC 电源线接上但**先不通电**；两个白色总线口都空着（两个口一样，任选一个用，另一个一直空着）；电机别接到 TX、RX、GND 那排针上。手边放好贴了标签的 12 台电机。

命令（一条命令连着等六台，不用每台重跑；端口填上一节找到的）：

```bash
lerobot-setup-motors --robot.type=so101_follower --robot.port=<FOLLOWER_PORT>
```

Follower 六台做完，断开这块板的 DC 和 USB，换 Leader（或者同一块板接着用，但要重新找一次端口，它可能变了）：

```bash
lerobot-setup-motors --teleop.type=so101_leader --teleop.port=<LEADER_PORT>
```

程序按下面的顺序一台一台问，**倒着来，从 6 号到 1 号**，两条臂一样：

| 程序顺序 | 屏幕提示的关节 | Follower 标签 | Leader 标签 | 写入 ID |
|---|---|---|---|---|
| 1 | `gripper` | F6 | L6 | 6 |
| 2 | `wrist_roll` | F5 | L5 | 5 |
| 3 | `wrist_flex` | F4 | L4 | 4 |
| 4 | `elbow_flex` | F3 | L3 | 3 |
| 5 | `shoulder_lift` | F2 | L2 | 2 |
| 6 | `shoulder_pan` | F1 | L1 | 1 |

每一台走同一个四步，全程总线上只有这一台裸电机：

1. **断开 DC** → 取下上一台，只接本行这一台。
2. 检查插壳方向、黑红白对 G V D、插头到位 → **接上 DC**。
3. 核对屏幕上的关节名和手里的标签是同一行 → 按 Enter。
4. 屏幕打出 `'…' motor id set to N`（N 和本行的 ID 一样）→ 把 ID 补写到标签上 → **断开 DC**，进下一台。

两点提醒。Leader 的第一台屏幕上也叫 `gripper`，本课程叫它扳机，是同一台电机，按屏幕定行、按标签拿电机。某一行失败，不跳过、不换下一台试运气：先断 DC，查这一台的线，重试这一行。

验收（一条臂做一遍）：控制板接 USB、DC 先不插；把这条臂的六台用三针线串起来，控制板 → F1 → F2 → … → F6（顺序不影响结果，但按 ID 串，少了哪个号一看就知道查哪段线）；另一条臂的电机全拿开；插头都到位了再接 DC。然后跑：

```bash
python -c "from lerobot.motors.feetech import FeetechMotorsBus; print(FeetechMotorsBus.scan_port('<FOLLOWER_PORT>'))"
```

它从 4800 到 1000000 扫 11 档波特率，约 16 秒，有进度条，扫完才停，不是卡住；只读不写，电机不会动。**通过判据：只在 1000000 这一档找到电机，ID 正好是 `[1, 2, 3, 4, 5, 6]`**。Leader 换 `<LEADER_PORT>` 再跑一次。

| 现象 | 多半是什么 | 怎么修 |
|---|---|---|
| 少一个或几个 ID | 那台没写成功，或它那根线没插到位、插反了 | 断 DC 重插；还少就把那一台单独接回控制板，重跑引导程序补写 |
| 有 1 到 6 之外的 ID，或缺号 | 某台写号时对错了行 | 那台单独接上，按正确的关节重写一次 |
| 电机答在别的波特率上 | 那台没配过，波特率还是出厂值 | 单独接上重写一次 |
| 一个都读不到 | DC 没上电、跳线帽不在 B、端口填错，或控制板到第一台那根线没插好 | 四项逐个排 |

排查一律先断 DC 再动线。两条臂都读到 `[1, 2, 3, 4, 5, 6]` 就断电，12 台按 F1 到 F6、L1 到 L6 收好，等下一集装臂。到这里的状态是「12 台电机配置完成、总线 ID 自检通过」，不是「校准完成」。

### EP4 · 一起组装机械臂

**主要内容**

把 12 台配好 ID 的电机装成两台臂。顺序是：先清掉打印件上的支撑；每台电机放进结构件之前先插好一根三针线；然后从基座开始，关节 1 到关节 5 一节一节往上装，Follower（从臂）的末端接夹爪；Leader（主臂）的关节 1 到关节 5 和 Follower 完全一样，照着再做一遍，末端换成手柄。全程断电，两台臂都装好之后再接线上电。

**注意事项**

- 全程断电装配。控制板和总线下一集接，这一集不上电。
- 按标签取电机。F1 到 F6 是 Follower（从臂），L1 到 L6 是 Leader（主臂），哪一步拿哪台在下面每一节里写了。
- 关节 1 到关节 5 两台臂的装法完全相同，区别只在末端：Follower 装夹爪，Leader 装手柄。
- 电机一旦放进结构件就被包住了，接口够不着，所以每台放进去之前先插好三针线。
- 三类螺丝分盒放。机螺钉和自攻螺丝头型接近、螺纹完全不同，拧错位置会滑牙。
- 关节 5 只装一个舵盘，不要照搬前四个关节的双盘做法。
- 关节 4 的顺序和前面反过来：支架先套，电机后进。
- 打印件的支撑要清干净，螺丝孔里留了残料，螺丝就拧不进去。

#### 舵机随附配件清点指南

先清点，再决定要不要另外买螺丝。下面是一台舵机包装盒里的全部东西。

〔配图：飞特 STS3215 舵机的随附配件：电机本体、包装盒、两个盘、三类螺丝、使用说明书和一根三针线〕

左上是电机本体，右上是包装盒，右边是使用说明书，下面是一根三针线。装臂要用的是中间那几样：

- **两个银色盘**。左边中心带花键的是 25T 齿舵盘，装在输出轴那一侧，轴头有 25 个齿，舵盘套上去靠齿咬合传力；右边中心是光孔的是支撑盘，装在背面的空转轴那一侧，不上螺钉。
- **带大圆头的那一颗**（下排最左）。舵盘中心螺钉，把齿舵盘锁在输出轴上，一台电机用一颗。
- **上面一排，圆头、杆端是平的**。机螺钉，拧进本来就有螺纹的孔。
- **下面一排，锥尖、螺纹粗**。自攻螺丝，拧进 3D 打印件，打印件的孔没有预制螺纹，靠它自己攻出来。看到尖头的不要以为发错货。

下面各步写的 M2 × 6 mm 和 M3 × 6 mm 是官方给的规格，M2 细、M3 粗，照片里两排的粗细差得出来。装完一对臂之后确认过，随舵机附的这套配件覆盖了全部装配位，不用另外买螺丝。

#### 断电组装指南

七段分步图来自 LeRobot 官方的装配动画，每张图里的红色编号对应那一节步骤的序号。动手之前先做两件事：把打印件上的支撑全部清掉，拿一把小螺丝刀从支撑底下撬比用手掰干净；每台电机放进结构件之前先插好一根三针线，装完线头留在外面。

每台电机要装两个盘，输出轴那一侧装齿舵盘，用一颗舵盘中心螺钉锁紧；背面空转轴那一侧装无齿支撑盘，不上螺钉。这两个盘在下面反复出现，只有关节 5 和 Leader 的手柄是例外，那两处只装一个。

##### 关节 1：基座与肩部

这一步把第一台电机固定进基座，再把肩部架上去。基座是整条臂的地基，它装歪了后面每一节都跟着偏。拿 F1（Leader 拿 L1）。

〔配图：关节 1 的六个步骤：装舵盘、电机进基座、固定电机、套电机支架、装肩部件、装肩部电机支架〕

1. 给电机装上两个盘，齿舵盘用一颗 M3 × 6 mm 舵盘螺钉锁紧，无齿支撑盘不上螺钉。
2. 把电机放进基座，用 4 颗 M2 × 6 mm 固定，上面两颗、下面两颗。图里是从背面看的样子，M2 是三种螺丝里最小的那一号。
3. 套上第一个电机支架，两侧各一颗 M2 × 6 mm。
4. 把肩部件对上去。
5. 肩部件上面 4 颗 M3 × 6 mm、下面 4 颗 M3 × 6 mm 拧紧。
6. 最后装肩部的电机支架。

##### 关节 2：大臂

肩部电机带动整条臂上下抬。这一步把它装进肩部件，再接上大臂。拿 F2（Leader 拿 L2）。

〔配图：关节 2 的五个步骤：电机对准肩部件、滑到底、固定电机、装大臂、拧紧大臂〕

1. 电机装好两个盘，对准肩部件上方的槽。
2. 从上往下滑到底。
3. 4 颗 M2 × 6 mm 固定电机。
4. 装上大臂，两边的孔对准电机两侧的盘。
5. 两侧各 4 颗 M3 × 6 mm 拧紧。

##### 关节 3：小臂

这一节接小臂，装完整条臂的大骨架就齐了，后面都是腕部的活。拿 F3（Leader 拿 L3）。

〔配图：关节 3 的五个步骤：电机对准大臂末端、推到底、固定电机、装小臂、拧紧小臂〕

1. 电机装好两个盘，对准大臂末端。
2. 推进去到底。
3. 4 颗 M2 × 6 mm 固定电机。
4. 小臂对上电机两侧的盘。
5. 两侧各 4 颗 M3 × 6 mm 拧紧。

##### 关节 4：腕部俯仰

腕部俯仰让末端上下点头。这一步的顺序和前面反过来：支架先套，电机后进。拿 F4（Leader 拿 L4）。

〔配图：关节 4 的四个步骤：套电机支架、支架到位、电机滑进支架、固定电机〕

1. 先把 4 号电机的支架套到小臂末端。
2. 支架推到位。
3. 电机装好两个盘，再滑进支架。
4. 4 颗 M2 × 6 mm 固定。

##### 关节 5：腕部旋转

腕部旋转让末端自转。这一节和前四个关节不一样：只装一个舵盘，而且电机是从前面上螺丝的。拿 F5（Leader 拿 L5）。

〔配图：关节 5 的五个步骤：电机进腕部件、装单个舵盘、前面固定电机、腕部对上 4 号电机、拧紧腕部〕

1. 把 5 号电机放进腕部件。
2. 只装一个舵盘，用一颗 M3 × 6 mm 舵盘螺钉锁紧。
3. 前面 2 颗 M2 × 6 mm 固定电机。
4. 把整个腕部对到 4 号电机上。
5. 两侧各 4 颗 M3 × 6 mm 拧紧。

##### Follower 的夹爪

夹爪是 Follower（从臂）真正干活的地方，装完这一步从臂就成形了。拿 F6。

〔配图：夹爪的六个步骤：夹爪主体对上 5 号电机、拧在腕部舵盘上、插入夹爪电机、固定电机、装夹爪的爪、拧紧〕

1. 夹爪主体对到 5 号电机上。
2. 4 颗 M3 × 6 mm 拧在腕部的舵盘上。图里是拧紧之后从内侧看的样子。
3. 把夹爪电机插进夹爪主体。
4. 两侧各 2 颗 M2 × 6 mm 固定，电机上的两个盘照常装，齿舵盘用一颗 M3 × 6 mm 锁紧。
5. 装上夹爪的爪。
6. 两侧各 4 颗 M3 × 6 mm 拧紧。

##### Leader 的手柄

Leader（主臂）的关节 1 到关节 5 和 Follower（从臂）一模一样，照前面五节再做一遍就行，电机换成 L1 到 L5。两台臂唯一的区别在末端：Follower 装夹爪，Leader 装手柄。人拉着手柄做示范动作，手柄上的扳机控制 Follower 那边的夹爪开合。这一节拿 L6。

〔配图：手柄的六个步骤：手柄座对上腕部、固定手柄座、手柄座到位、插入夹爪电机、装手柄、装扳机〕

1. 手柄座对到腕部上。
2. 4 颗 M3 × 6 mm 固定，螺丝从手柄座里侧往外拧。
3. 手柄座装到位。
4. 把夹爪电机插进手柄座，两侧各 2 颗 M2 × 6 mm 固定，装一个舵盘，用一颗 M3 × 6 mm 舵盘螺钉锁紧。
5. 手柄接到手柄座上，1 颗 M2 × 6 mm。
6. 最后装扳机，4 颗 M3 × 6 mm。

**两台臂都装好，先别急着通电。到这里的状态是「两台臂机械装配完成」，控制板、总线和电源等下一集接完再上电，之后才是校准**。

### EP5 · 组装最后一步：接线！

**主要内容**

两台臂装好了，12 台电机还各管各的。这一集把两块控制板装上去，再用三针线把每臂的 6 台电机串成一条总线。顺序是：先把控制板固定在安装板上，安装板装在底座；从控制板出发，沿 1 号到 6 号电机逐台接线，每台电机有两个三针口，一个接上一台、一个接下一台，6 号电机剩下那个口留空；接一根就把线按进打印件上的理线槽，在活动关节旁留一段弧线；Leader（主臂）和 Follower（从臂）各做一遍，两条总线互不相接。全程不插 USB、不插 DC 电源，接完把每个关节慢慢活动一遍，确认线不绷紧、不夹住、不拉插头。做到这里是断电机械装配完成，上电、通信和校准是下一集的事。

**注意事项**

- 全程断电。USB 和 DC 都不插，这一集只装板、接线和手动检查。
- 两臂各一条独立总线，Leader 的三针线不接到 Follower 上。
- 三针线认线序不认颜色：黑接 G、红接 V、白接 D。插壳有方向，按头的形状插，插到底，不要强插。
- 6 号电机剩下的那个三针口留空，它是这条总线的末端。
- 线要留余量。绷直的线在关节伸展的时候会被扯断。
- 余量也不能太大，大到落进两块结构件之间就会被夹住。
- 线经过会夹住它的地方就重新走一遍，压在转轴或缝隙里动几次就断。
- 手心爱出汗的先戴手套，汗留在触点上会腐蚀。
- 官方安装板靠控制板的四根立柱插进去，偃师傅试下来不太稳。偃师造物的控制板平台改成了螺丝沉槽，每块板 4 枚 M2.5 × 5 mm 拧上去，规格在 EP2“装配清单”。

#### 控制板安装指南

目的：把控制板固定在这条臂的底座上，USB-C 口、DC 口和三针口都露在外面够得着。每臂一块，两块板各装一次。

准备：微雪 Bus Servo Adapter (A) 两块（EP2“装配清单”）；安装板每臂一件，官方件是 `WaveShare_Mounting_Plate_SO101.stl`，用偃师造物的控制板平台就不用打这一件；十字螺丝刀 #1。

做法：安装板先装到底座上，再把控制板放上去固定。官方安装板是四根立柱对准板上的四个孔插进去；偃师造物的控制板平台是四个螺丝沉槽，每个拧一枚 M2.5 × 5 mm。控制板朝哪一面放，看 USB-C 口、DC 口和三针口是不是都朝外，后面接线、供电和连电脑都走这三个口。

判据：板固定住不晃，三个口都够得着，没有被结构件挡住。

出错怎么办：

- 立柱插上去板会翘、按一下就动：换偃师造物的控制板平台，用螺丝拧住。
- 沉槽里螺丝拧不进：先确认手上是 M2.5 × 5 mm，不是 M2 或 M3。

#### 电机总线接线指南

目的：把一条臂的 6 台电机和控制板串成一条总线。电脑的命令沿这条线走到每一台电机，电机的力气则由控制板上的 DC 电源供给。

准备：每臂 6 根 `5264-3P` 三针线，15 cm，随舵机附带；装好的臂，控制板已固定。接之前用万用表通断档逐条测过黑对黑、红对红、白对白导通（EP2“装配清单”）。USB 和 DC 都不接。

做法：从控制板接到 1 号电机，1 号的另一个三针口接 2 号，2 号接 3 号，一直到 6 号；6 号剩下那个口留空。每台电机上的两个三针口功能一样，一个进、一个出。

```text
Follower 控制板 → F1 → F2 → F3 → F4 → F5 → F6
Leader 控制板   → L1 → L2 → L3 → L4 → L5 → L6
```

每接一根线做三件事：看插壳方向对不对，核对黑 G、红 V、白 D 的线序，把插头推到底。接好一根就把线按进打印件上的理线槽，在活动关节旁边留一段自然的弧线。两臂各做一遍，Leader 的线不接到 Follower 上。

〔配图：左边是 Follower（从臂）接好线的样子，右边是 Leader（主臂）；三针线沿臂身走进结构件的槽里，每个关节旁留出一段弧线〕

两条臂的走线是一样的。关节附近那几段弧线就是余量：臂伸展的时候这段线会被拉直一点，收回来又松下去。线按在结构件的槽里，不悬在关节的缝隙上方。

判据：断电状态下一次缓慢活动一个关节，从底座走到末端。线不绷紧、不被夹进缝隙、不绕住转轴、不拉动插头，两条总线各 6 台电机、没有跨臂接线，这条臂就接好了。

出错怎么办：

- 关节活动时线明显绷紧：那一段余量不够，拆下来重走，在关节旁多留一点弧线。
- 线落进两块结构件之间：余量太大，收短一点或者换个走法。
- 关节阻力突然变大：停下，不要加力硬推。先看是不是线被拉住、结构撞上了，或者舵盘歪了。
- 插头插不进去：看插壳方向，按头的形状插，不要强插。

### EP6 · 通信与校准

**主要内容**

两台臂接完线，这一集第一次上电，让电脑真的读到电机，再把每个关节的中位和活动范围记下来。顺序是：先按四项清单核对电源、总线、结构和工作空间，确认能从区域外切断电机电源；接一条 USB，找出这块控制板对应的串口，两块板各找一次并贴上标签；用通信检查程序确认一条总线上六台电机都能连续应答；两只臂各跑一次校准程序，手动把六个关节摆到中位、再把五个关节转到两端，程序把结果写成一份 JSON；最后用校验程序把两只臂和各自的校准文件对上，确认没有接反。做到这里，电脑和两只臂之间的通信与坐标都对好了，下一集开始遥操作。

**注意事项**

- 这套电机是 7.4 V 的，不要用 12 V 电源。课程用的是 5 V 4 A，这是官方推荐的常见搭配。控制板不会把错误电压降下来，输出、极性或线序拿不准就先别接电。
- 换臂、拔插 USB 或三针线之前，先断开直流电源。带电插拔会伤电机和控制板。
- 通电和卸力都可能让机械臂自己动。支撑位置和断电位置提前安排好，夹爪空载，活动区域里不要有人。
- 端口跟着控制板走，不跟 USB 口走。两块板都插上之后重新找一次，别按数字大小猜。
- 校准要转的是关节真实的两端，不是桌面挡住的位置。桌面挡住就先把别的关节挪开腾出空间。
- 校准结果决定后面每一期节目的坐标。中位摆歪了，遥操作和策略都会跟着歪，只能重做这一集。
- 三个系统里只有 Ubuntu 24.04 是偃师傅实机跑过的。macOS 与 Windows 的命令下面都给了，但那两套没在真机上验过——而且 LeRobot 官方文档本身也没有给 Windows 的端口示例，那几条是按 pyserial 的实际行为推出来的。照着跑不通，请在群里说一声。

#### 上电前检查指南

目的：在第一次通电之前，把四类隐患排掉。

准备：两只接完线的臂，USB 和 DC 都还没插。

做法：逐项核对，四项都过了再接电。

| 检查项 | 通过条件 |
| --- | --- |
| 电源与控制板 | 每臂一块 `Waveshare Bus Servo Adapter (A)`、一套 5 V 4 A 电源，插头 5.5 × 2.1 mm，极性相符；两个跳线帽都在 B 位 |
| 两条电机总线 | 各自独立，插头到底；D、V、G 对信号、正极、地，不凭线色猜 |
| 结构与走线 | 底座固定，板底不碰导电物；关节不卡滞，线不夹在缝隙里、不拉插头 |
| 工作空间 | 夹爪空载，活动区域无人无障碍；能从区域外切断电机电源 |

判据：四项全过。

出错怎么办：任何一项拿不准就停在这里，别接电。电源标的不是 5 V 4 A、插头极性看不出来、跳线帽不在 B 位，这三种都会在通电瞬间伤到电机。

#### 找端口指南

目的：找出每块控制板在这台电脑上对应的串口，后面每一条命令都要填它。

准备：环境已激活。先只插一条 USB，另一条拔着；DC 电源都不接——找端口只看 USB，不用给电机供电。

做法：按自己的系统跑对应那一块。两块板各做一次，做完在 USB 线两端贴上 Leader 和 Follower 的标签。

**Linux · Ubuntu 24.04 · 终端**

课程验证过的路径。官方命令按提示拔线、再按回车，消失的那个就是它。

```bash
lerobot-find-port
```

端口形如 `/dev/ttyACM0`。这个数字按插入顺序分配，重插一次可能就变；要一个不随插拔改变的名字，用 `ls -l /dev/serial/by-id/` 里带控制板序列号的那一条。

**macOS · 终端**

这里不要用官方的 `lerobot-find-port`。它在 macOS 上列的是 `/dev/tty*`，而那里面混着几百个终端自己的伪设备，你开一个新的终端标签页就会多一个，于是它经常报 `More than one port was found` 而其实什么都没插拔。改用 pyserial 自带的这条，末尾的 `usb` 是过滤词，只留名字里带它的设备：

```bash
python -m serial.tools.list_ports usb -v
```

插一块板跑一次、拔掉再跑一次，多出来的那个就是这块板。端口形如 `/dev/cu.usbmodem585A0076841`，名字里带序列号，换 USB 口一般还是同一个。

`list_ports` 是 pyserial 自带的工具，装 LeRobot 时就跟着装上了。LeRobot 的课程文档没有提这一步，它在 macOS 上只给了 `lerobot-find-port`。

**Windows 11 · PowerShell**

官方命令在 Windows 上走的是干净的那条路，直接用：

```bash
lerobot-find-port
```

端口形如 `COM7`。系统按设备记住这个号，同一块板在同一台电脑上一般不变；换板或换电脑要重新找一次。也可以在设备管理器的「端口 (COM 和 LPT)」里看。

不要照抄 Linux 那边的权限命令，Windows 上不需要那一步。

判据：两块板各得到一个端口，两条 USB 线都贴好标签。

后面每一条命令里的端口都写成「Leader 主臂的端口」「Follower 从臂的端口」这样的占位，照着换成你自己刚记下的那两个值，**引号留着、占位的字全删掉**。举个例子，如果你在 Linux 上找到 Follower 是 `/dev/ttyACM0`，那么

```bash
--port "Follower 从臂的端口"
```

要写成

```bash
--port "/dev/ttyACM0"
```

macOS 上换成 `"/dev/cu.usbmodem585A0076841"` 这样的，Windows 上换成 `"COM7"` 这样的。这两个值在后面每一条命令里都要填，别弄反：Leader 是你手里拿着示教的那只，Follower 是跟着动的那只。

出错怎么办：

- 什么都没找到：换一根 USB-C 数据线试试，有些线只能充电不能传数据。
- Linux 上报权限不足：把自己加进串口设备组（Ubuntu 上是 `dialout`），改完要完整退出登录再进来。别用 `chmod 666` 当长期办法，那只能临时看一眼。
- macOS 上那条命令打印「0 个 USB 串口」：板子没被认到，先换线、换口。

#### 通信检查程序指南

目的：确认电脑能连续读到一条总线上的六台电机，再往下做校准。

准备：`Bringup/so101_bus_check.py`（整仓克隆过就已经在那里）。Leader 保持断电，Follower 的 USB 已连、电源已按上一节核对过再接通。

做法：两只臂各跑一次，每次只给一只臂供电。把端口换成刚记下的实际值，保留引号。

```bash
python Bringup/so101_bus_check.py --port "Follower 从臂的端口" --role follower
python Bringup/so101_bus_check.py --port "Leader 主臂的端口" --role leader
```

三个系统的命令是同一条，区别只在引号里填什么。

判据：终端从 `READ 1/10` 连续显示到 `READ 10/10`，最后出现 `PASS`。跑完把这只臂放到稳定支撑位置，断开它的直流电源，再换另一只。

出错怎么办：

- 出现 `Torque is already enabled`：有电机的力矩还开着，程序拒绝运行。最稳的办法是断开直流电源、等几秒再接上，重新跑。EP6 录制现场就遇到过一次——上一个程序按 Ctrl-C 退出时，有一台电机带着过载标志，官方的断开流程在第二台就抛异常停了，后面几台的力矩没关掉。断电重来最快。
- 没跑完十轮就停，或者出现 `STOP`：先断开直流电源，再回去查线序和插头是否到底。通过之前不要继续校准。
- 六台里少认几台：那几台的三针线插头没到底，或者线序不对。
- 两条 USB 都插上之后端口对不上了：重新找一次端口，两块板都要重找。

#### 校准程序指南

目的：把每个关节的中位和两端记下来，写成这只臂的校准文件。后面每一期节目都读它。

准备：`Bringup/so101_calibrate.py`。一次只处理一只臂，另一只保持直流断电。

做法：命令写成一行——PowerShell 的续行符是反引号，而反引号后面跟一个空格就静默失效，所以这份资料里的长命令一律不折行。三个系统同一条，只换端口。

```bash
python Bringup/so101_calibrate.py --role follower --port "Follower 从臂的端口" --id "so101-follower" --calibration-dir calibration/follower
```

Leader 那只换三处：`--role leader`、`--id "so101-leader"`、`--calibration-dir calibration/leader`，端口填 Leader 主臂的。

跑起来之后全程只按两次回车，中间要动手转关节：

1. 提示 `Type CALIBRATE to continue:` 时，逐字输入 `CALIBRATE` 九个大写字母再回车。它只认这一个词，输错了会直接退出、不碰机械臂，重跑就行。
2. 如果问是否用已有校准文件，输入 `c` 再回车，重新记录。别直接回车复用旧数据。
3. 出现 `middle of its range of motion` 时，把六个关节各自转到它两端的正中间，手离开再按第一次回车。
4. 屏幕出现 `Recording positions. Press ENTER to stop...` 之后**不要**马上按。手离开键盘，把 F1、F2、F3、F4、F6 逐个缓慢转到两端（F5 不转），转到线不紧、不碰壳就停。五个关节的数都拉开到几百以上，再按第二次回车。

判据：终端显示 `Calibration saved to`，接着显示 `Calibration file:` 和保存路径。按这一集的命名走，文件是 `calibration/follower/so101-follower.json`。

出错怎么办：

- 报 `Some motors have the same min and max values`：第二次回车按早了，有关节没转过。重跑这条命令。
- 遇到阻力、拉线、异响或者发热：立刻停手并切断直流电源，别加力硬推。
- 桌面挡住转不到两端：把别的关节先挪开腾出空间。这一步不用保持中位姿态，程序按每个关节各自的最小和最大值记。

#### 校准校验指南

目的：确认两只臂没有接反，而且每只臂都对上了自己那份校准文件。

准备：`Teleop/so101_teleop_log.py`。两只臂都支撑好，两条 USB 都接上，各自接通电源，先别跑别的程序——刚通电的电机力矩是关的，这时才读得到寄存器。

做法：一行命令，三个系统同一条。两个端口都换成自己的值，别填反。它比一行长，下面显示成两行，敲的时候是连着的一条。

```bash
python Teleop/so101_teleop_log.py registers --leader-port "Leader 主臂的端口" --follower-port "Follower 从臂的端口"
```

判据：输出最后那个横线框里写着 `RESULT: READY`，框里列出的两个端口和你填进去的一致。这说明两只臂的每台电机都对上了自己那份校准文件。

顺手把两份文件看一眼，确认关节名和数字都在：

```bash
python -m json.tool calibration/follower/so101-follower.json
```

出错怎么办：

- `WRONG PORTS`：两只臂接反了。框里直接把调换后的两个参数写出来，照着重跑一次。
- `CANNOT TELL`：它下不了判断——有一只臂没读到、少一份校准文件，或者两边都对不上自己那份。按上面逐行的 `MISMATCH` 查清楚，别带着这个结果去跑遥操作。
- 框上面那行 `SUMMARY` 不是 `nothing to flag.`：有电机锁了错误位或者力矩上限被压低了，实物上看不出来，只表现为这只臂比平时没劲。按它点名的那台电机和那一项查。

### EP7 · 遥操：让机械臂跟着我的手

**主要内容**

这一集两台臂第一次一起动：人手扳 Leader（主臂），Follower（从臂）同步跟着动，这种控制方式叫遥操（teleoperation）。两台臂的结构完全相同，关节一一对应，电脑读出 Leader 每个关节的位置，发给 Follower 同名的关节就行，不用算逆运动学，也不用规划轨迹。顺序是：两台臂断电，都收成 Rest 静止位；接好两条 USB，两台臂各自通电，先跑诊断程序，看到 `RESULT: READY`；在课程环境里补齐 LeRobot 0.6.1 的遥操依赖；启动官方的 `lerobot-teleoperate`；先一个关节一个关节小幅试跟随，再用食指扣扳机开合夹爪，把一包零食从筐里夹出来再放回去；收工时把 Leader 收回 Rest，等 Follower 跟着收好，再停程序、断电。后面采集训练数据要靠示教：人用遥操做示范动作，摄像头同时录下来。

**注意事项**

- 这套遥操没有力反馈。Follower 碰到东西，扳着 Leader 的手感觉不到，所以动作要轻、要慢，一下别动太大；Follower 跟不上、超出电机的能力，就可能伤到臂。操作时眼睛看着 Follower，不靠手感判断有没有撞上。
- 程序一启动，就把 Leader 的整个姿态映射给 Follower。两边起始姿态差得多，Follower 会一下子追过去，可能把臂掰坏，所以两台臂都先收成 Rest 再启动。
- Leader 的手柄对应 Follower 的夹爪，扳机管夹爪开合；摆起始姿态时，手柄和夹爪的朝向也要对上。
- 每次遥操前都跑一遍诊断程序。重启电脑、拔插过 USB 之后，两块板的端口可能对调。
- 官方命令没有确认这一步，连上 Follower 时电机就可能开始出力。按回车之前，姿态、工作区和断电位置都要检查完。
- 命令照下面那一条原样用，不要自己加限制目标幅度的参数。舵机的出力由目标和当前位置的差决定，差被限住，力就被限住，肩和肘会连自己的重量都抬不起来。
- 按 Ctrl+C 停程序或者断电，六台电机都会卸力，臂还伸着就会往下掉，可能摔坏打印件，也可能摔坏电机。所以停之前先把 Leader 收回 Rest，等 Follower 跟着收好。
- 动的时候留意线。线缠在底座或关节上，上面扳不动还硬扳，会把电机弄坏。
- 拔 USB 不等于断电。电机的电来自 DC 电源，要让电机停下来就拔 DC。

#### Rest 静止位起始姿态指南

目的：让两台臂在程序启动那一刻姿态已经对上，停程序或断电时臂也不会往下摔。LeRobot 官方文档把这个姿势叫 rest position，也就是静止位。

准备：两台臂的 DC 电源都断开，底座用 G 字夹夹牢。

做法：用手把每台臂的各段连杆顺着关节折拢，互相靠住，重心落在底座上。顺着自然靠拢就行，不要把关节硬压到互相顶死。Leader 有手柄，收好的样子和 Follower 略有不同，原理一样；手柄和夹爪的朝向对上。下面是偃师傅开始遥操前的两台臂。

〔配图：偃师傅开始遥操之前，两台臂都收在 Rest 静止位：前面是 Follower（从臂），后面是 Leader（主臂），各段连杆折拢靠在底座上〕

收成 Rest 之后，臂自己撑得住自己。臂伸展着的时候，肩和肘两台电机（F2、F3）要一直出力才撑得住前臂，力矩一撤前臂就往下掉；折拢之后，没有哪个关节还被重力往下拽，电机卸力也不会动。

判据：两台臂松手都不动；对应关节的姿态相近；折拢的地方三针线没有被夹住。

出错怎么办：

- 关节收不拢、顶住了：别硬压，退回一点，顺着连杆的方向重新折。
- 折拢处线被夹住：先把线拉出来理顺，再收。

#### 遥操前自检指南

目的：启动遥操之前，确认两块板的端口没有接反，电机里也没有锁住的故障。端口接反从外面看不出来。不查就直接跑官方命令，它会发现电机里的校准和文件对不上，提示你按 ENTER 用文件里的值；按下去，另一台臂的校准就被写进了这台臂的电机。

准备：两台臂都收在 Rest，两条 USB 都接上，两台臂各自通电，先不要跑别的程序。刚通电的电机力矩是关着的，这时才读得到寄存器。

做法：一行命令，三个系统同一条。两个端口换成自己的值，引号留着，别填反。

```bash
python Teleop/so101_teleop_log.py registers --leader-port "Leader 主臂的端口" --follower-port "Follower 从臂的端口"
```

它比一行长，PDF 里折成了两行，敲的时候是连着的一条。这是 EP6 校准校验用过的同一条命令，只读寄存器，不写电机设置，也不发送任何动作。

判据：最后那个横线框里是 `RESULT: READY`，框上面 `SUMMARY` 那行是 `nothing to flag.`。

出错怎么办：

- `WRONG PORTS`：两块板的端口对调了。框里写着调换后的两个参数，照着重跑一次；后面遥操命令里的两个端口也按它改。
- `CANNOT TELL`：它下不了判断。按 EP6 校准校验指南逐条查清楚，别带着这个结果启动遥操。
- 程序说有电机的力矩开着、拒绝运行：断开 DC 电源，等几秒再接上，重跑。
- 隔了很久再回来做：这个诊断只是初步检查。先把 EP6 的通信检查两台臂各跑一遍，都拿到 `PASS`，再跑这一条。

#### lerobot-teleoperate 遥操作启动指南

目的：启动 LeRobot 官方的遥操作程序，让 Follower 跟着 Leader 动。这条命令是官方的，不是偃师傅写的小工具。

准备：环境已激活；两台臂收在 Rest；自检结果是 `RESULT: READY`；Follower 的活动范围里没有人、没有杂物，夹爪空着；断电的位置伸手够得着。

先补齐依赖。EP3 只装了飞特总线支持，遥操之前再按课程装一次下面这条，版本还是 0.6.1。三个系统一样，装的时候臂不用通电。

```bash
python -m pip install "lerobot[core_scripts,feetech]==0.6.1"
```

然后启动。三个系统同一条，写成一行（原因见 EP6 的校准程序指南），只换两个端口；两个 ID 沿用校准时起的名字，不要重新起名。

```bash
lerobot-teleoperate --robot.type=so101_follower --robot.port="Follower 从臂的端口" --robot.id="so101-follower" --robot.calibration_dir=calibration/follower --teleop.type=so101_leader --teleop.port="Leader 主臂的端口" --teleop.id="so101-leader" --teleop.calibration_dir=calibration/leader --fps=30
```

PDF 里这条折成了几行，敲的时候是连着的一条，每个参数之间空一格。`--fps=30` 把循环频率压到官方默认 60 的一半，动作看得清楚一些。它限的是循环频率，不是电机转速。其余参数一个都不用加。

判据：程序跑起来之后，Leader 不动，Follower 也不动，没有追赶、反向或抖动；扳动 Leader 一个关节，Follower 对应的关节同向跟着动。程序不会自己结束，停之前先照下面的结束遥操指南把臂收好。

出错怎么办：

- 出现校准提示，说电机里的校准和文件对不上、让你按 ENTER：不要按。按 Ctrl+C 退出，回 EP6 把校准校验重跑一遍。
- 一启动 Follower 就猛地追过去：立刻断开 DC 电源，两台臂重新收成 Rest 再启动。
- 异响、反向、线拉紧或者通信报错：立刻断开 DC 电源，不要等程序自己恢复。
- 已经通电的时候，不要用手硬推 Follower。先停程序、断电，再调整。

#### 第一次遥操指南

目的：先确认每个关节都跟得对，再上手夹东西。

做法：

1. Leader 保持不动，看 Follower 有没有追赶、反向或明显抖动。
2. 一次只动一个关节，慢慢扳，看 Follower 对应的关节同向跟着动，再扳回起始附近。从基座到腕部逐个试。
3. 手掌握住手柄，食指扣扳机，小幅开合，看 Follower 的夹爪跟着开合。
4. 做很小的组合动作，一边做一边看腕部的线够不够长。
5. 跟随都没问题了，再去夹东西。偃师傅在视频里把一包零食从筐里夹出来，又放了回去。

判据：五个关节和夹爪都能同向跟随，你知道断电的位置在哪。

出错怎么办：动作不对就先断 DC 电源，不在通电的状态下调整。

#### 结束遥操指南

目的：按 Ctrl+C 停程序、断开 DC，六台电机都会卸力。臂还伸着的话会往下掉，所以先收臂，再停程序，最后断电。

做法：

1. 扳着 Leader 慢慢收回 Rest，等 Follower 跟着收好。
2. Leader 保持不动，在终端按 Ctrl+C。
3. 断开两台臂的 DC 电源。
4. 确认程序已经停了，再整理线。

判据：程序退出、断电之后，两台臂都停在 Rest，没有往下掉。

出错怎么办：

- 臂还伸着就停了程序，前臂掉了下来：检查打印件有没有裂、三针线有没有被扯松，下次先收臂再停。
- 线缠在底座或关节上：断电之后再解开，不要在通电时硬扳。

### EP8 · 笛卡尔控制

**主要内容**

这一集换一种方式指挥 Follower：不再给每个关节角度，而是告诉它夹爪要去哪、朝哪，每个关节转多少由程序算出来，这叫笛卡尔控制，名字来自 x、y、z 三根互相垂直的坐标轴。EP7 的遥操用不着这一步，因为 Leader 和 Follower 结构一样，照抄关节角就行；可用手扳 Leader 很难走出一条准的直线，按坐标给目标就容易得多。知道每个关节转了多少、算出夹爪落在哪，叫正运动学；反过来先定下夹爪要到的位置和朝向，再倒算每个关节该转多少，叫逆运动学，这一步交给求解器，这一集用的求解器跟着 LeRobot 的运动学依赖一起装。夹爪在空间里有六种运动：沿 x、y、z 前后、左右、上下平移，再加滚转（roll）、俯仰（pitch）、偏航（yaw）三种转动，这三个词原本是描述飞机姿态的。SO-101 只有底座一个关节绕竖直轴转，做不到单独偏航，所以能自由指定的是 x、y、z、俯仰、滚转五个量。动手的顺序是：更新开源代码仓，装这一集要用的四个包，下载机械臂的三维模型，跑一遍程序自检；先不接机械臂，在浏览器的三维界面里拖绿球，熟悉模拟臂；再接上 Follower，点 Hold and follow，拖动绿球，真机跟着走；收工时先用手托住前臂再卸力，收回 Rest 之后停程序、断电。

**注意事项**

- 这一集只能在 Linux 和 macOS 上做。求逆运动学用的解算器 placo 和它背后的 cmeel 包只发这两个系统的安装包，任何版本都没有 Windows 的，卡住的是依赖，不是课程程序。Windows 上有三条路：用 WSL 2（要连真机，得先把 USB 串口转发进去）；用一台 Linux 云主机（只能跑模拟臂）；或者跳过。
- 跳过不影响后面的节目。下一集的手柄控制用的也是这个程序，要跳就两集一起跳；后面采集训练数据靠的是 EP7 的 Leader 遥操。
- 三个系统里只有 Ubuntu 24.04 是偃师傅实机跑过的。macOS 上的安装、下载模型和程序自检在开源代码仓的自动测试里跑通过，接真机没在 Mac 上验过，照着跑不通请在群里说一声。
- 程序刚启动时力矩是关的，点 Hold and follow 才打开。点之前先用手转一个关节，确认屏幕上的臂和实物同向动。
- Stop 只停止跟随，力矩还开着，臂保持原来的姿态；Release torque 才卸力，按之前先用手托住前臂。
- 和 EP7 的遥操不一样，这个程序按 Ctrl-C 退出时默认保持力矩，臂不会掉。但之后一断 DC，伸着的前臂照样往下掉，所以收工按下面的结束与卸力指南来。
- 绿球变红是求解器够不着那个位置，臂停在离它最近的地方，不是故障。
- 求解器只算模型，打印件的间隙和负载下的变形没算进去，所以实物到位会差几毫米，这是正常的。
- 夹爪合到东西上时舵机会一直用力。程序限住了力的大小，但夹久了舵机还是会发热，别长时间夹着硬物不放。
- 三维界面只监听本机，别的电脑打不开这个页面。

#### 笛卡尔控制安装指南

目的：把这一集的程序、四个依赖包和机械臂的三维模型准备好，并确认程序本身能跑。

准备：EP3 装好的课程环境 `.venv`，下面按它建在开源代码仓里写，建在别处的，激活那一行换成自己的路径。电脑能上网，臂不用通电。终端先进到开源代码仓的根目录，也就是有 `Cartesian/`、`Bringup/` 和 `calibration/` 的那一层，程序里的相对路径只从这里算得对。

做法：按自己的系统跑对应那一块。一条命令回车跑完、没报错，再跑下一条。

**Linux · Ubuntu 24.04 · 终端**

课程验证过的路径。第一条激活环境，第二条把开源代码仓更新到最新，这一集的程序在 `Cartesian/` 文件夹里；第三条装四个包，版本全部钉死；最后三条是检查。

```bash
source .venv/bin/activate
git pull
python -m pip install "viser[urdf]==1.1.0" \
  "lerobot[kinematics,feetech]==0.6.1" \
  "cmeel-urdfdom==4.0.1" "cmeel-tinyxml2==10.0.0"
python -m pip check
python Cartesian/fetch_model.py --model-dir models/so101
python Cartesian/test_cartesian.py --model-dir models/so101
```

**macOS · 终端**

命令和 Linux 完全一样。

```bash
source .venv/bin/activate
git pull
python -m pip install "viser[urdf]==1.1.0" \
  "lerobot[kinematics,feetech]==0.6.1" \
  "cmeel-urdfdom==4.0.1" "cmeel-tinyxml2==10.0.0"
python -m pip check
python Cartesian/fetch_model.py --model-dir models/so101
python Cartesian/test_cartesian.py --model-dir models/so101
```

**Windows 11 · PowerShell**

这一块没有命令。解算器 placo 和背后的 cmeel 包没有 Windows 版的安装包，这一集在 Windows 上装不上。用 WSL 2 或 Linux 云主机的，按 Linux 那一块跑；都不用的，这一集和下一集的手柄控制一起跳过。

装包那条用反斜杠折成了三行，终端会把它当成一条命令；照着敲的话，反斜杠后面直接回车，别再加空格。`viser` 提供浏览器里的三维界面，`lerobot[kinematics]` 带来求逆运动学的解算器，两个 `cmeel-*` 是解算器读模型文件要用的。机械臂的三维模型不在仓库里，`fetch_model.py` 从 SO-101 硬件官方仓库的一个固定提交下载，每个人拿到的是同一份文件。

还没克隆过开源代码仓的，先按本资料开头链接表里的地址克隆、进到它里面，再从上面第一条开始跑：

```bash
git clone https://github.com/Yanshi-Robotics/Lets-Build-Robots-S1-SO101.git
cd Lets-Build-Robots-S1-SO101
```

判据：`pip check` 打出 `No broken requirements found.`；下载模型那条的末行以 `models/so101: 15 files present` 开头；程序自检的末行是 `OK`。这三条都不碰硬件。

出错怎么办：

- 后面跑程序时报 `ModuleNotFoundError`：四个包没装进当前这个环境。确认激活的是课程环境，再装一次。
- 下载模型显示 `download failed`：检查网络再跑一次，已经下载的文件会保留。

#### 模拟臂三维界面指南

目的：不接机械臂，先在浏览器里把三维界面用熟。

准备：上面的安装已经做完，终端在开源代码仓根目录，环境已激活。

做法：Linux 和 macOS 同一条命令。

```bash
python Cartesian/cartesian_control.py --model-dir models/so101 --model-only
```

终端打印 `open http://127.0.0.1:4602` 之后，用浏览器打开这个地址。页面刚打开时什么都不能动，要先启用一种输入方式：

1. 边栏的 Mode 选 `Drag to move`，点 **Enable Drag to move**。
2. 抓住绿球本身拖，它在正对屏幕的平面里自由移动；抓红、绿、蓝箭头拖，只沿那一根轴走；抓箭头之间的小方块拖，在那个平面里走。坐标原点在底座，红箭头是 x，朝机械臂正前方；绿箭头是 y，朝左；蓝箭头是 z，朝上。
3. 拖 pitch 滑条改俯仰，0 度夹爪水平朝前，90 度垂直朝下；拖 roll 滑条改滚转。gripper 是夹爪开度，0 闭合，100 全开。
4. 拖某个蓝色转环，只转那一个关节，绿球跟着跳到夹爪的新位置。
5. 把球拖到明显够不着的地方，球变红，臂停在离它最近的地方。

判据：模拟臂跟着球走；拖滑条时夹爪只改朝向，尖端基本不动；球拖远了会变红。用完在终端按 Ctrl-C 退出。

出错怎么办：

- 程序一启动就退出，说 4602 端口 `already in use`：另一个笛卡尔控制程序还开着，先把它关掉；或者在命令末尾加 `--web-port` 和另一个端口号。
- 别的电脑打不开这个地址：页面只监听本机，在跑程序的那台电脑上打开。

#### 真机笛卡尔控制指南

目的：拖动绿球，让 Follower 跟着走。

准备：EP6 校准过 Follower，`calibration/follower/so101-follower.json` 在；Follower 的 USB 已连、DC 已接；夹爪空着，活动范围里没有人和杂物，断电的位置伸手够得着。Leader 不用接。模拟臂那个程序先按 Ctrl-C 关掉，两个程序抢的是同一个 4602。

做法：一行命令，Linux 和 macOS 同一条，只换端口，引号留着。

```bash
python Cartesian/cartesian_control.py --model-dir models/so101 --port "Follower 从臂的端口"
```

程序启动时打开串口，核对舵机里存的校准和 `calibration/follower/so101-follower.json` 是否一致，对得上才往下走。这时力矩是关的。浏览器打开 `http://127.0.0.1:4602` 之后：

1. 用手轻轻转一个关节，屏幕上的灰色实心臂同向转动，说明读数、模型和实物对得上。
2. 边栏最上面的 Follower 保持 `Real arm`，Mode 选 `Drag to move`，点 **Enable Drag to move**。
3. 点 **Hold and follow**。程序先把每台舵机的目标写成它此刻的位置，再打开力矩，所以臂不会跳。
4. 把绿球拖开几厘米。橙色半透明的臂是这一步发出的指令，它先走；灰色实心臂是舵机报回来的实际姿态，跟在后面，两个重合就是到位。
5. 点 **Stop**，臂停在原地，力矩还开着；再点 Hold and follow 可以接着拖。

下面是偃师傅在视频里拖球时的画面：左边是三维界面，右边状态栏第一行写着 `REAL ARM · Drag to move · following`，右下角是跟着走的真机。

〔配图：偃师傅拖动绿球时的画面：左边是三维界面，边栏状态第一行是 REAL ARM · Drag to move · following，右下角是跟着走的真机〕

判据：真机跟着球走，到位后不抖；状态栏里 arm 那一项的误差在几毫米以内。

出错怎么办：

- 程序启动就退出，说校准对不上：常见的是把 Leader 的口当成了 Follower 的口，换一个口再起。对不上时程序只会退出，不会往电机里写任何东西。
- 手转关节时屏幕上的臂不动或反着动：先别点 Hold and follow，回 EP6 把校准校验重跑一遍。
- 臂被东西挡住：程序让指令最多领先实际姿态 15 度，舵机不会越推越狠。点 Stop，把东西挪开再继续。
- 异响、线拉紧、臂乱动：立刻断开 DC 电源。

#### 结束与卸力指南

目的：收工时不让臂摔下来。这个程序按 Ctrl-C 退出时默认保持力矩，臂不会掉；但力矩一撤、或者 DC 一断，伸着的前臂就往下掉，所以先托住、收好，再停程序、断电。

做法：

1. 点 **Stop**。
2. 一只手托住前臂，另一只手点 **Release torque**。
3. 托着臂顺着关节收回 Rest，收法见 EP7 的 Rest 静止位起始姿态指南。卸力之后手扳到哪，屏幕上的臂就跟到哪。
4. 在终端按 Ctrl-C 退出程序。
5. 断开 DC 电源。

判据：程序已经退出，Follower 停在 Rest，松手不动。

出错怎么办：没托住就点了 Release torque，前臂掉了下来：检查打印件有没有裂、三针线有没有被扯松。

### EP9 · 手柄控制

**主要内容**

这一集换一种遥操方式：用一只普通的游戏手柄指挥 Follower。EP8 用鼠标拖绿球给目标，这一集目标从手柄来，摇杆推得越深，机械臂走得越快，松手就停；手柄只换掉目标从哪来，后面算关节角、写进舵机的那条链和拖球完全一样，用的还是 EP8 那个程序。手柄用市面上常见的 Xbox 布局手柄就行，30、50 块钱的也可以，不需要 Leader。动手的顺序是：Linux 不用装东西，macOS 多装一个读手柄的包；先不接机械臂，在三维界面的边栏里把 Mode 选成 Gamepad，照画面提示做十步配对，让程序记住这只手柄每个控件的编号；在模拟臂上把键位练熟；再接上 Follower，按手柄上的 Start 开始跟随，推摇杆、扣扳机让真机跟着走；收工按 Back 停下，托住前臂卸力，收回 Rest。偃师傅在视频里也比了几种遥操方式：同构的主从臂最灵活，第一次做推荐用它；笛卡尔控制可以用鼠标拖，也可以用手柄推，还有专门用来遥操的鼠标。手柄比主从臂笨拙一些，但做简单的任务、简单的遥操够用。遥操是用来采集示教数据的，下一集开始进入具身智能模型的学习。

**注意事项**

- 这一集用的还是 EP8 的程序，所以同样只能在 Linux 和 macOS 上做。Windows 上用 WSL 2，或者和 EP8 一起跳过；后面采集训练数据靠的是 EP7 的 Leader 遥操。
- 手柄第一次插上要先配对。不同品牌的手柄会把同一根摇杆报成不同的编号，程序得先知道你这只手柄每个控件是几号。配过的手柄按名字存在 `Cartesian/gamepad_map.json` 里，同一台电脑下次直接认；把这个文件拿到另一个系统上，程序会要求重配一次。
- 启用手柄以后，鼠标拖绿球不起作用。绿球和滑条跟着手柄动，显示手柄此刻给的目标。
- 用到一半拔掉手柄，程序会自动退回未启用。
- 夹爪是 B 开、X 合，按住才动，松开就停。夹住硬物别长时间不放，EP8 说过舵机会发热。
- 手柄开起来没有主臂灵活，要做精细的动作还是用主从臂。
- macOS 上启动程序时会多打印一行 SDL 的提示，不影响使用。

#### 读手柄的包安装指南

目的：让程序读得到手柄。

准备：EP8 的笛卡尔控制安装指南已经做完，程序自检的末行是 `OK`。终端在开源代码仓的根目录。

做法：按自己的系统看对应那一块。

**Linux · Ubuntu 24.04 · 终端**

不用装。Linux 内核自带读手柄的 joystick 接口，手柄一插上就是 `/dev/input/js0` 这样一个设备，程序直接读它。

**macOS · 终端**

先激活课程环境，再装 LeRobot 读手柄的那个附加包，它会带上 pygame，程序通过 pygame 读手柄。

```bash
source .venv/bin/activate
python -m pip install "lerobot[gamepad,feetech]==0.6.1"
```

**Windows 11 · PowerShell**

这一块没有命令。这一集用的是 EP8 的程序，Windows 上装不上；用 WSL 2 的，按 Linux 那一块。

装完之后，Linux 和 macOS 都再跑一遍 EP8 的程序自检，配对的逻辑也在这条自检里：

```bash
python Cartesian/test_cartesian.py --model-dir models/so101
```

判据：macOS 上装包那条没有报错；程序自检的末行是 `OK`。

出错怎么办：macOS 上装包报错，先确认激活的是课程环境，再装一次。

#### 手柄配对指南

目的：让程序记住这只手柄每个控件的编号。第一次插上、或者换了系统时做一次。

准备：读手柄的包已经装好；手柄插上 USB，或者用蓝牙连上电脑。机械臂不用接，在模拟臂上配就行。

做法：先起模拟臂的程序，和 EP8 的模拟臂三维界面指南是同一条命令。

```bash
python Cartesian/cartesian_control.py --model-dir models/so101 --model-only
```

浏览器打开 `http://127.0.0.1:4602` 之后：

1. 边栏的 Mode 选 `Gamepad`。程序每秒找一次手柄，找到没配过的就直接开始配对。
2. 画出来的手柄出现在机械臂旁边，要配的那个控件闪黄光，边栏写着要做的动作，橙色的幽灵臂演示这个动作会让臂怎么动。在真手柄上照做一遍，边栏打勾，松开后自动进入下一步。
3. 十步的顺序是：左摇杆向前、左摇杆向右、右摇杆向前、右摇杆向右、LT、RT、B、X、Start、Back。

下面是配对到第 2 步（左摇杆向右）时的画面：左边是画出来的手柄，中间的橙色幽灵臂在演示这一步，右边栏写着 `Step 2 / 10`，右下角是偃师傅手里的真手柄。

〔配图：配对到第 2 步时的画面：左边画出来的手柄，中间橙色幽灵臂在演示，右边栏写着 Step 2 / 10，右下角是手里的真手柄〕

判据：十步做完，边栏的 **Enable Gamepad** 变成可点，结果存进 `Cartesian/gamepad_map.json`。

出错怎么办：

- 边栏写着 `No gamepad detected`：手柄没连上。插好或者重新连蓝牙，程序会自己认出来。
- 按到了已经配过的控件：会被拒绝，边栏会说它配给了哪一步，照提示按对的那个。想从头来，点 **Pair again**。

#### 模拟臂手柄练习指南

目的：接真机之前，先在模拟臂上把键位练熟。

准备：配对已经做完，模拟臂的程序还开着。只开模拟臂时，边栏的 Follower 只有 `Simulated arm` 这一项。

做法：

1. Mode 保持 `Gamepad`，点 **Enable Gamepad**。
2. 照下面这张表推摇杆、扣扳机，看模拟臂怎么动。键位照 Interbotix 给它家五自由度教学臂定的那套，把 PS 手柄的键名换成了 Xbox 的，一个控件只管一种动作。

| 控件 | 作用 |
| --- | --- |
| LT / RT | 整台臂绕底座左转 / 右转，按得越深转得越快，按到底 0.8 弧度每秒 |
| 左摇杆 前后 | 末端上 / 下，推到底 0.08 米每秒 |
| 左摇杆 左右 | 末端沿臂伸出 / 收回 |
| 右摇杆 前后 | 俯仰：抬头 / 低头 |
| 右摇杆 左右 | 滚转 |
| B / X | 夹爪开 / 合，按住才动，松开就停 |
| Start / Back | 真机上的 Hold and follow / Stop |

判据：模拟臂跟着手柄动，松手就停；绿球和滑条跟着手柄走。练完在终端按 Ctrl-C 退出。

出错怎么办：推摇杆模拟臂不动，看边栏 Mode 是不是 `Gamepad`、有没有点 **Enable Gamepad**。

#### 真机手柄控制指南

目的：用手柄开真的 Follower。

准备：EP8 真机笛卡尔控制指南的准备都满足（校准文件在，Follower 的 USB 和 DC 都接好，夹爪空着，活动范围里没有人和杂物，断电的位置伸手够得着）；手柄已经配对；模拟臂那个程序先按 Ctrl-C 关掉，两个程序抢的是同一个 4602。

做法：和 EP8 同一条命令，只换端口，引号留着。

```bash
python Cartesian/cartesian_control.py --model-dir models/so101 --port "Follower 从臂的端口"
```

浏览器打开 `http://127.0.0.1:4602` 之后：

1. 用手轻轻转一个关节，屏幕上的灰色实心臂同向转动，说明读数和实物对得上。
2. 边栏的 Follower 保持 `Real arm`，Mode 选 `Gamepad`，点 **Enable Gamepad**。
3. 按手柄上的 **Start**，等于点 **Hold and follow**：力矩打开，机械臂开始跟随。
4. 推摇杆、扣扳机，键位和模拟臂一样。
5. 按 **Back**，等于点 **Stop**，臂停在原地，力矩还开着；再按 Start 可以接着开。

接着真机时也能把 Follower 切到 `Simulated arm`，这时推的是模拟臂，真臂不动，顺手了再切回 `Real arm`。

下面是偃师傅在视频里用手柄开真机时的画面：边栏状态第一行写着 `REAL ARM · Gamepad · following`，右下角是跟着动的真机。

〔配图：用手柄开真机时的画面：边栏状态第一行是 REAL ARM · Gamepad · following，右下角是跟着动的真机〕

判据：真机跟着手柄走，松手就停。收工按 EP8 的结束与卸力指南来：Stop，托住前臂点 Release torque，收回 Rest，Ctrl-C 退出程序，断开 DC 电源。

出错怎么办：

- 程序启动就退出，说校准对不上：常见的是把 Leader 的口当成了 Follower 的口，换一个口再起。
- 臂被东西挡住：按 Back 停下，把东西挪开再按 Start。
- 异响、线拉紧、臂乱动：立刻断开 DC 电源。

### EP10 · 认识 VLA，定下第一个任务

**主要内容**

这一集进入第三个模块，定下这一季的第一个任务：让机械臂把零食放进盒子。这一集不碰机械臂，也不敲命令，只做两件事：弄清模型怎样从人的示范里学会一个动作，再把任务写成一张约定表和一句任务句。偃师傅先讲示教：用 Leader 遥操 Follower 做一遍任务，把全部动作录下来，同一个任务录一百多条，就是一个数据集，模型从这个数据集里学。再讲预训练：Claude、ChatGPT、DeepSeek、Kimi 这些大模型发布之前，先在互联网上海量的文字和图片上训练过；π₀、OpenVLA 这类具身智能模型预训练的对象换成了机器人的操作，所以一开始就懂一些机器人操作的知识。VLA 是视觉（Vision）、语言（Language）、动作（Action）三个词的缩写。这一季最先训的 ACT 严格说不算 VLA，它和 VLA 差两处：VLA 多读一句任务句，而且是在预训练模型上接着训，ACT 从零训练。两者输出的都是动作块，也就是接下来一整串关节目标。后面几集会演示 ACT、SmolVLA、π₀.₅ 三个模型。最后讲任务怎么设计：模型每次决策看到的只有两路画面和六个关节值，VLA 再加一句任务句，机器学习里有句老话叫 garbage in, garbage out，示范录得乱，模型学得也乱；示范时把零食的位置稍微变一变，换了位置模型也能做。和过去贴二维码标定、再用逆运动学算路线的程序控制比，模型能应付现场的小变化，但成功率不是百分之百。偃师傅拿一张表过了一遍常见任务：放零食、按颜色分拣适合，拧螺丝、打乒乓球不适合。下一集装两台摄像头，下下集开始录示范。

**注意事项**

- 这一集不碰机械臂，也没有命令，三个系统都一样。
- 不一定用零食，钥匙链这类小物件都行。换了东西，约定表里的数字跟着改，但每一格都要填上。
- 示范时别临场换做法。这一次从左边靠近、下一次从右边，同一个画面给了两种动作，模型只能学到一个平均值，机械臂会在原地抖。
- 失败的那一条不补抓，记下原因就结束。补抓会把“抓不住就再试一次”教给模型。
- ACT 不读任务句，任务句照样要写对：后面换 π₀.₅ 用的是同一份数据，不用重录。
- 这一季只放开一个变化：零食袋在标记区里的位置。封边朝向、光照、台面布置都不变，每多放开一个变化，要录的示范就成倍增加。

#### 录制、训练、部署三条命令认识指南

目的：认清后面几集要用的三条命令各管哪一段。这一集只认，不跑，从下下集开录起才用到。

做法：LeRobot 把“学会一个动作”拆成三样东西：实物（Leader、Follower 和两台相机）、数据集（示范时录下的数据）、策略（训练出来的模型，磁盘上是一个装着权重的目录）。三条命令把它们连成一个环：

| 命令 | 做什么 | 产物 |
| --- | --- | --- |
| `lerobot-record` | 人握着 Leader 带 Follower 做一遍任务，把画面和动作一起存下来 | 数据集 |
| `lerobot-train` | 读数据集，训练模型 | 策略 |
| `lerobot-rollout` | 把策略接回同一套实物，让 Follower 自己动 | 机械臂自己做任务 |

录制和部署用的是同一套实物，只换了动作从哪来：录制时来自人手，部署时来自策略。

〔配图：偃师傅在视频里讲的环：lerobot-record 从实物录出数据集，lerobot-train 训出策略，lerobot-rollout 把策略接回实物；右下角是偃师傅〕

从起始姿态出发、做完一次任务、停止录制，这一整段叫一条示范，英文是 Episode。按 30 fps 录，每 1/30 秒存一行，一行里有四样：

| 数据字段 | 是什么 |
| --- | --- |
| `observation.state` | Follower 此刻的六个关节值 |
| `observation.images.top` / `observation.images.wrist` | 两台相机此刻各一帧 |
| `action` | Leader 此刻要求 Follower 去的六个关节目标 |
| `task` | 录制时给的那句任务句，每一行都写 |

判据：能说出三条命令各读什么、产出什么；知道一条示范里存着画面、关节、动作和任务句。

#### ACT 与 VLA 模型选择指南

目的：知道这一季三个模型差在哪，自己的电脑能训哪个。

做法：先看差别。ACT 每看一次画面，给出的是接下来一整串关节目标，默认 100 个，按 30 fps 约 3.3 秒，这一串叫动作块。VLA 比 ACT 多三样：读任务句；从预训练模型起步，在自己的数据上接着训，这一步叫微调；参数量大几十倍。输出没变，还是一串关节目标。

〔配图：偃师傅在视频里讲 ACT 与 VLA 的对照：两边输入都是两路画面和关节，VLA 多一句“把零食放进盒子”，主体换成预训练视觉语言模型加动作专家，输出都是动作块；右下角是偃师傅〕

这一季用下面三个模型：

| | ACT | SmolVLA | π₀.₅ |
| --- | --- | --- | --- |
| 参数量 | 5160 万 | 4.50 亿 | 36.2 亿 |
| 起点 | 从零训练 | 在基座上微调 | 在基座上微调 |
| 读任务句 | 不读 | 读 | 读 |
| 16 GB 显卡训得动 | 能 | 能，默认只训其中 9990 万个参数 | 不能 |

两个基座在 Hugging Face 上叫 `lerobot/smolvla_base` 和 `lerobot/pi05_base`，后面训练时会用到。

再对自己的电脑：按正文第二节的四档配置找自己那一档，每个模型要多大显存看第二节；拿不准这台电脑行不行，先跑一遍《偃师傅的电脑体检指南》。16 GB 显卡只够训 ACT 和 SmolVLA，π₀.₅ 要租云端显卡训；训好之后改用 `bfloat16` 约 6.5 GiB，16 GB 显卡能在本机跑。LeRobot 0.6.1 一共注册了 19 种策略，想试别的模型，可以问问自己用的 AI 助手哪个适合这台电脑。

判据：知道这台电脑本地能训哪几个模型，哪个要租云端。

#### 任务挑选指南

目的：判断一个任务能不能交给 VLA 从示范里学。

做法：拿下面七条对一遍，七条都过才适合。

1. 人能示范：数据全部来自握着 Leader 遥操。
2. 要用的信息在画面和关节里：没有力传感器，也没有物体的三维坐标。
3. 只看当前一帧就能决定：三个模型每次决策只看此刻，记不住前面做过什么。
4. 一句话能说清做哪件事：任务句只用来区分任务，写不了条件和循环。
5. 精度和力在这台臂的能力内：舵机按位置出力，做不了毫米级装配和持续拧转。
6. 成败当场能判：后面测模型要统计成功率。
7. 安全规则不靠学：模型里没有“不许做”，人伸手进来就停这一条，第四个模块另做一个监督程序。

偃师傅拿这七条对过的常见任务：

- **适合**：把零食放进盒子，这一季的第一个任务；按颜色分拣，颜色在画面里，任务句点名颜色就行；堆积木；叠衣服，但叠 T 恤要两条臂，单臂只能铺、盖、放进篮子。
- **部分适用**：开抽屉、开柜门，抽屉要轻、把手要好抓；擦桌子，擦的压力来自位置指令，不是力控；递东西给人，递的动作能学，人手伸进来什么时候停不能靠学；识别物体、数数、回答问题，VLA 只输出动作，前面要接一个语言模型才能对话。
- **不合适**：数着放三块就停，模型没有记忆；拧螺丝、拧瓶盖，要持续扭矩和力感知，平行夹爪转不了整圈；机器人行走，属于底层控制，主流做法是强化学习；打乒乓球，一串动作要执行半秒以上，球早就飞过去了。

判据：七条全过。第一个任务从“适合”的几个里挑成败最好判的，这一季选的是把零食放进盒子。

#### 任务约定表填写指南

目的：把任务缩到能反复做、当场能判成败的范围，开录之前写成一张表。

做法：下面七格逐一填上，每一格写成能复查的数，或者一句能判真假的话。这是这一季的约定：

- **物体**：一包独立小包装的小麻花，透明软袋加纸标签，尺寸按实物量。夹封边，不夹内容物，软袋夹中间会打滑，也会把里面挤碎。
- **起点**：台面上一块 120 × 120 mm 的标记区，零食袋平放在区内任意位置，封边大致朝向机械臂。
- **目标**：起点右前方一个开口零食盒，盒口约 150 × 150 mm，盒沿不高于 60 mm。
- **起始姿态**：双臂都在 EP7 的 Rest，夹爪空着。
- **动作**：接近、夹住封边、抬起、移过去、放进盒里、松开、空手退回 Rest。
- **成功**：零食袋整包落进盒里，松开后没弹出、没挂在盒沿上，机械臂空手回到 Rest，全程没人碰过。
- **结束**：成功就结束；失败不补抓，记下原因结束这一条。

判据：七格都填上了，别人照着表能复查每一格。

出错怎么办：这个任务人自己都做不顺，先换一种零食、换夹的位置或者改布局。人都做不好的动作，模型学不会。

#### 任务句写法指南

目的：写好录制时给模型的那句任务句。

做法：这一季用这一句：

```
Pick the snack bag, place it in the snack box, then return empty to the rest pose.
```

写的时候守三条：

1. 用英文。π₀.₅ 预训练的语料以英文为主。
2. 写机械臂做什么，不写人要什么。“把零食递给我”和“把零食放进盒子”在数据里是两件事。
3. 一个数据集只用这一句，中途不换说法。同一个动作两种说法，模型会当成两个任务。

判据：一句英文，说的是机械臂的动作，开录以后不再改。

#### 示范条数规划指南

目的：定下要录多少条示范、零食袋摆在哪。

做法：

1. 先录 10 条试采，专门找问题。画面冻结、跟随落后、复位不顺手、45 秒不够用，这些录第一条就会暴露。
2. 问题改完再正式采集。标记区按 3 × 3 分成九格，每格 40 mm；零食袋在每格里换着点摆，九格各 15 条，合格示范满 135 条为止。
3. 拒收的不算数，但要记下原因。哪条收、哪条拒，录示范那一集再讲。

条数跟着放开几个变化走，不跟着任务看起来难不难走。下面是 135 条这个数的参照：

| 参照 | 位置怎么变 | 条数与结果 |
| --- | --- | --- |
| ACT 论文的六个真机任务，一条 8 到 14 秒 | 没做大范围随机 | 每个任务 50 条 |
| 同款 SO-101 上的一次失败 | 5 个固定点 | 50 条，训出来一次都没成功 |
| 同一份记录里的成功版 | 6 个区域，加朝向扰动 | 150 条，训练过的位置 90%、没见过的 75% |
| 本季，一条 45 秒 | 九格，封边朝向固定 | 135 条 |

判据：试采暴露的问题都改完了才开始正式采集；正式采集按九格各 15 条记数。

出错怎么办：换了任务，别把 135 条直接搬过去。位置固定的任务比位置乱摆的省得多，位置和朝向都放开还要再往上加；课程只实测过九格、朝向固定这一档。

### EP11 · 安装俯视与腕部摄像头

**主要内容**

这一集给机械臂装上两台相机：一台固定在顶上俯视整个工作台，一台装在夹爪上跟着腕部走。顺序是：先按自己的台面定好两路视角、把两台相机装上（腕部那台用同步配件里的支架）；用课程工具 `so101_camera_check.py` 认相机——它开一个网页，每台相机一格实时画面，晃一晃镜头就知道哪格是哪台，在页面上给每台贴上 `top` 或 `wrist` 并点 Save 存成 `cameras.json`；再跑一遍它的 `check`，确认两台能同时跑到 640 × 480、30 fps；然后看一遍模型实际收到的画面：ACT 拿原图，π₀.₅ 是 224 见方、上下各一条黑边，SmolVLA 是 512 见方、黑边挤在左上；上电前重新核一遍端口与姿态；最后接上相机跑一次遥操作，在 Rerun 窗口里同时看俯视和夹爪两路画面，边动边确认相机没有挡住手、抬起来零食不会出框。这一集不录数据，采集是下一集的事；前四步机械臂断电，第五步起通直流电但只读寄存器，第六步才第一次上力矩。做完手上有两样东西：一份 `cameras.json` 和一组机位照片。

〔配图：偃师傅认相机时的查看页：两台 H65 USB CAMERA 各一格实时画面，格子下面写着这是哪一台（top / wrist / not used），右端是 rotation 的四个按钮，页顶是 Save cameras.json；右下角是偃师傅和真机〕

〔配图：遥操跑起来后的 Rerun 窗口：左上 observation.top 是俯视相机画面，右上 observation.wrist 是夹爪上的相机画面，中间两栏是关节读数与目标曲线，右栏写着会话名 teleoperation；右下角是跟着动的真机〕

**注意事项**

- 这一集从第五步起要给机械臂通电，第六步第一次上力矩。断电开关放在手边，姿态按老规矩先收进 Rest。
- 相机固定好就别再挪。机位、`rotation`、分辨率任何一项变了，之前录的数据就和新的对不上。
- `rotation` 只收 0、90、180、-90。用页面上的 Save 保存时它自己会把 `width` 和 `height` 换算好；手工改文件才要自己算。
- 两台相机插在同一条 USB 总线上，同时开可能掉帧。掉帧不明显看得出来，靠 `check` 量；不过就换到另一侧的 USB 口、避开同一个集线器再量。
- Windows 上摄像头是独占的：浏览器、会议软件、系统相机占着它，程序打不开。macOS 第一次用终端开摄像头会弹一次授权，按过「不允许」要去系统设置里放行，还得完全退出终端重开。
- 同一时刻只开一个查看看板。它占着 4603 端口和两台相机，再起一个会报 `Address already in use`；真要同时开，给后起的那个加 `--port`。
- 跑完按 `Ctrl+C` 停掉查看页，别让它一直占着相机和端口。
- Windows 和 macOS 填的是相机号，重插、换口、重启之后号可能对调，症状是俯视和腕部的画面互换。开录之前先跑一次 `check`。
- `top` 和 `wrist` 这两个名字会原样进数据集，对应的视角不能互换。

#### 相机自检程序指南

目的：用课程工具 `so101_camera_check.py` 认出两台相机、把两路配置好，并验一遍能同时跑。它只打开摄像头，不写电机寄存器、也不发动作，用它时机械臂可以断电。

做法：它有两个子命令，开的是同一个查看页面。`list` 打印接着的摄像头清单并起页面，认相机、贴名字在这一步做；`check` 按 `cameras.json` 用采集时的参数把两路打开、测真实速率。

先看清单：

```bash
<ACTIVATE_ENV>
python Cameras/so101_camera_check.py list
```

程序会打印一行网址，默认 `http://127.0.0.1:4603`。浏览器打开，每台相机一格实时画面，格子左上角的编号和清单一致。每格下面能贴 `top`、`wrist`、`not used`，右端四个按钮转画面，页顶是 Save cameras.json。两台都贴好、方向也转正，点一次 Save。

然后量一遍速率：

```bash
<ACTIVATE_ENV>
python Cameras/so101_camera_check.py check
```

判据：横线框里 `RESULT: READY`，也就是两台是各自独立的设备、都跑到了配置里的速率；同一时刻只开一个查看看板，别和别的程序抢相机和 4603 端口。

出错怎么办：

- 读到 `RESULT: NOT READY`：框里会写明是相机没跑够帧率（不到要求的九成），还是画面每一帧都一样，照它写的那一路去查。
- 读到 `RESULT: SAME CAMERA`：两个条目指向同一台相机，换另一台的路径或编号、重新保存，再跑一次。Linux 上程序靠 USB 总线认得出；Windows 和 macOS 只能比两个数字，同一台相机拿到两个号的情况测不出来，只能照上面那一步用手晃镜头认清。
- 读到 `RESULT: CANNOT TELL`：有一台打不开，多半是路径失效了——回上一步重新 `list`。
- 报 `Address already in use`：查看页还开着。按 `Ctrl+C` 停掉那一个，或者给后起的这条加 `--port`，端口挑一个没被占的。
- 页面上两路方向不对：在页面里转正，再点一次 Save（改的是同一份文件）。

#### 模型输入预览程序指南

目的：在还能挪相机的时候，先看清将来喂给模型的是什么。程序只读 `cameras.json`、只打开摄像头，不碰电机。用不用都不影响后面的流程。

做法：`Cameras/` 里的 `so101_policy_view.py` 按 `cameras.json` 打开两路画面，并排显示 ACT、π₀、π₀.₅、SmolVLA 各自会收到的样子，每一行写着这个模型的输入是什么。

```bash
<ACTIVATE_ENV>
python Cameras/so101_policy_view.py
```

判据：浏览器里的表一眼能看出差别——同一帧 640 × 480，ACT 拿到原图；π₀.₅ 拿到 224 见方、上下各一条黑边，真正的画面只占四分之三；SmolVLA 拿到 512 见方、黑边挤在左上。缩小之后看一眼零食袋还认不认得出，认不出就把相机挪近一些。

出错怎么办：

- 报 `Address already in use`：上一个查看页还开着，先 `Ctrl+C` 停掉它。两个程序用同一个端口，同时开有一个起不来。
- 看完按 `Ctrl+C` 停掉页面，别让它一直占着相机和端口。

#### 接上相机跑遥操作指南

目的：把 `cameras.json` 里的两路画面接进遥操作，边动边确认相机的取景真的够用。

准备：`cameras.json` 已经存好并且 `check` 过了；两条臂收在 Rest、端口按第五步核过；电机断电开关放在手边。

做法：在第 7 课那条遥操作命令上加两个参数——一个读 `cameras.json`，一个把画面显示出来。其余参数照第 7 课原样，同样不要加限制目标幅度的那个参数。界面由 Rerun 查看器负责显示，课程环境里可能还没装，先补上：

```bash
python -m pip install "lerobot[viz]==0.6.1"
```

然后启动。三个系统命令不同，写在各自的框里：

**Linux · Ubuntu 24.04 · 终端**

```bash
lerobot-teleoperate --robot.type=so101_follower --robot.port="Follower 从臂的端口" \
  --robot.id="so101-follower" --robot.calibration_dir=calibration/follower \
  --robot.cameras="$(cat cameras.json)" \
  --teleop.type=so101_leader --teleop.port="Leader 主臂的端口" \
  --teleop.id="so101-leader" --teleop.calibration_dir=calibration/leader \
  --fps=30 --display_data=true
```

**macOS · 终端**

和 Linux 同一条命令。相机号填 `list` 打印的那个数字，不是路径。

```bash
lerobot-teleoperate --robot.type=so101_follower --robot.port="Follower 从臂的端口" \
  --robot.id="so101-follower" --robot.calibration_dir=calibration/follower \
  --robot.cameras="$(cat cameras.json)" \
  --teleop.type=so101_leader --teleop.port="Leader 主臂的端口" \
  --teleop.id="so101-leader" --teleop.calibration_dir=calibration/leader \
  --fps=30 --display_data=true
```

**Windows 11 · PowerShell**

Windows 不能用 `$(cat cameras.json)`，那样写是空值。先把文件读进一个变量，再把变量传进去。

```powershell
$cameras = (Get-Content cameras.json) -join ' '
lerobot-teleoperate --robot.type=so101_follower --robot.port="Follower 从臂的端口" --robot.id="so101-follower" --robot.calibration_dir=calibration/follower --robot.cameras="$cameras" --teleop.type=so101_leader --teleop.port="Leader 主臂的端口" --teleop.id="so101-leader" --teleop.calibration_dir=calibration/leader --fps=30 --display_data=true
```

Linux 和 macOS 那两条用反斜杠折成了几行，终端会把它当成一条命令；照着敲的话，反斜杠后面直接回车，别再加空格。Windows 那条不折行，先把 `cameras.json` 读进变量，再把变量传进去。这条命令会给电机上电，按回车之前姿态、工作区和断电位置都要检查完。

判据：Rerun 窗口里左上 `observation.top` 是俯视画面、右上 `observation.wrist` 是夹爪画面；扳动 Leader，两路画面跟着动；夹爪伸出去不挡画面，抬起来零食不出框。这一路走的是遥操作，不录数据——下一集采集打开的是同一个窗口，只是那时候每一帧都会被写进数据集。

出错怎么办：

- 窗口里只有一路画面或者一片黑：先确认 `cameras.json` 里两条都填了、名字就是 `top` 和 `wrist`；再回上一步跑 `check`。
- 画面方向不对：回查看页转正、重新 Save，再跑这一条。
- 报找不到相机：多半是 USB 口变了。Linux 用 `by-path` 的路径跟着口走，换了口就得重认；Windows 和 macOS 的相机号也会变。
- 收工：先把 Leader 收回 Rest、等 Follower 跟着收好，再 `Ctrl+C` 停程序，最后断电（照 EP7 的收尾）。

### EP12 · ACT篇：采集数据

<!-- EP12 操作与命令依据：站仓 12-record-the-dataset.zh.md（content_version 17）及 src/lib/lerobot-platform-commands.ts，2026-10-12。仅追加本期内容。 -->

**主要内容**

本期先录 1 条独立测试并回看，再新建正式原始集，在第 1 格录满 15 条合格示范，继续补齐其余 8 格。逐条判收后，保留原始数据，导出并固定 135 条合格示范的训练版本，验收通过后再训练。测试集不计配额，第 1 格的合格试采计入正式集。

**注意事项**

- 每条都从稳定 Rest 出发，通过 Leader 完成抓取、放入、松开和空手退回 Rest，退回过程也要录进去。
- 每条上限 45 秒；最后一条结束会保存退出并断开双臂、卸力，不能在悬空时结束，也不要等到保存时才收臂。
- 每批只录 1 格，格内换点；合格才计数。九格共用 1 个正式原始集，不能把“录了 135 次”当成“有 135 条合格”。
- 录制由操作者启动；回看、筛选和验收时机械臂可以断电。动作或通信异常时使用手边的断电开关。

#### 第一步：完成开录准备指南

准备：按 EP10 固定盒子位置、袋子封边朝向、背景和盒内物品数量，双臂回稳定 Rest；按 EP11 保存两路相机配置及布置照片，确认两台能同时运行到 640 × 480、30 fps。提前确定 10 个测试新位置，量好坐标，采集时避开。

120 × 120 mm 摆放区划成九格，每格 40 × 40 mm。远离机械臂的一行为 A，靠近的一行为 C；从左到右为 1、2、3。每格目标都是 15 条合格示范，合计 135 条。九格只用于位置覆盖和记录，**不用在桌面贴格线**。

所有命令都在课程项目目录、已激活的 venv 中执行。先停止占用串口的控制程序，按 EP7 完成断电与重新供电准备，再核对端口和校准。下面这条只读寄存器；将端口替换为本机值，三个系统用同一条命令：

```bash
python Teleop/so101_teleop_log.py registers --leader-port "<LEADER_PORT>" --follower-port "<FOLLOWER_PORT>"
```

判据：同时出现 `RESULT: READY` 和 `SUMMARY: nothing to flag.`。出现端口对调、校准不一致或无法判断时，先处理再录；不要直接覆盖已有校准。

#### 第二步：录制第一条完整示范指南

先替换命令中所有尖括号字段：`<FOLLOWER_PORT>`、`<LEADER_PORT>` 是端口，`<FOLLOWER_ID>`、`<LEADER_ID>` 是各臂已有校准文件的 ID，`<HF_USER>` 是 Hugging Face 用户名，`<DATASET_NAME>` 是本次目录名。常用 ID 为 so101-follower、so101-leader，必须与自己的校准文件一致。名称用英文字母、数字、下划线或连字符，不以 eval_ 开头。

本地保存位置为课程项目下的 `datasets/<DATASET_NAME>`，不是家目录中的独立文件夹；本期不上传。下面只保留 1 套录制命令，按当前阶段修改这 3 项：

| 当前阶段 | DATASET_NAME | resume | num_episodes |
| --- | --- | --- | --- |
| 独立测试 | test（或其他测试名称） | false | 1 |
| 首批正式录制 | so101_snack_in_box（或自定义正式名称） | false | 15 |
| 后续追加或补录 | 沿用正式名称 | true | 本次要新增的条数 |

**现在先用测试名称、false、1**。命令中的默认数量是 15，测试前必须改为 1。新建要求目录不存在；遇到同名目录报错，先查是否填错名称。继续已有完整数据集才用 true，不要删除旧目录消除报错。

**Linux · Ubuntu 24.04 · Bash**

```bash
lerobot-record \
  --robot.type=so101_follower \
  --robot.port="<FOLLOWER_PORT>" \
  --robot.id="<FOLLOWER_ID>" \
  --robot.calibration_dir=calibration/follower \
  --robot.cameras="$(cat cameras.json)" \
  --teleop.type=so101_leader \
  --teleop.port="<LEADER_PORT>" \
  --teleop.id="<LEADER_ID>" \
  --teleop.calibration_dir=calibration/leader \
  --dataset.repo_id="<HF_USER>/<DATASET_NAME>" \
  --dataset.root=datasets/<DATASET_NAME> \
  --resume=false \
  --dataset.no_stamp=true \
  --dataset.single_task="Pick the snack bag, place it in the snack box, then return empty to the rest pose." \
  --dataset.num_episodes=15 \
  --dataset.episode_time_s=45 \
  --dataset.reset_time_s=15 \
  --dataset.fps=30 \
  --dataset.push_to_hub=false \
  --display_data=true
```

**macOS · zsh**

```bash
lerobot-record \
  --robot.type=so101_follower \
  --robot.port="<FOLLOWER_PORT>" \
  --robot.id="<FOLLOWER_ID>" \
  --robot.calibration_dir=calibration/follower \
  --robot.cameras="$(cat cameras.json)" \
  --teleop.type=so101_leader \
  --teleop.port="<LEADER_PORT>" \
  --teleop.id="<LEADER_ID>" \
  --teleop.calibration_dir=calibration/leader \
  --dataset.repo_id="<HF_USER>/<DATASET_NAME>" \
  --dataset.root=datasets/<DATASET_NAME> \
  --resume=false \
  --dataset.no_stamp=true \
  --dataset.single_task="Pick the snack bag, place it in the snack box, then return empty to the rest pose." \
  --dataset.num_episodes=15 \
  --dataset.episode_time_s=45 \
  --dataset.reset_time_s=15 \
  --dataset.fps=30 \
  --dataset.push_to_hub=false \
  --display_data=true
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
if ($PSVersionTable.PSVersion -lt [version]'7.3') { throw 'Use PowerShell 7.3 or later for camera JSON arguments.' }; $PSNativeCommandArgumentPassing = 'Standard'; $cameras = (Get-Content -ErrorAction Stop cameras.json) -join ' '; lerobot-record --robot.type=so101_follower --robot.port="<FOLLOWER_PORT>" --robot.id="<FOLLOWER_ID>" --robot.calibration_dir=calibration/follower --robot.cameras="$cameras" --teleop.type=so101_leader --teleop.port="<LEADER_PORT>" --teleop.id="<LEADER_ID>" --teleop.calibration_dir=calibration/leader --dataset.repo_id="<HF_USER>/<DATASET_NAME>" --dataset.root=datasets/<DATASET_NAME> --resume=false --dataset.no_stamp=true --dataset.single_task="Pick the snack bag, place it in the snack box, then return empty to the rest pose." --dataset.num_episodes=15 --dataset.episode_time_s=45 --dataset.reset_time_s=15 --dataset.fps=30 --dataset.push_to_hub=false --display_data=true
```

Linux 与 macOS 的反斜杠后直接换行，不加空格。Windows 整段作为 1 次提交；显示折行不代表可以手动插入回车，必须使用 PowerShell 7.3 或更新版本。Linux 已按课程环境验证，macOS 与 Windows 尚未实机验证。

看到终端 `Recording episode N` 才开始示范，Rerun 打开不代表已经录制。完成接近、夹封边、抬升、移入盒中、松开、空手退回稳定 Rest，再按 1 次右方向键结束本条，或等到上限。测试只录 1 条，保存退出后确认机械臂稳定，再断电并回看。

#### 第三步：回看验证与第一波试采指南

用测试名称回看第 0 条。三个系统用同一条命令，每次只打开指定的 1 条；后续逐条改 `--episode-index`，编号从 0 开始：

```bash
lerobot-dataset-viz --repo-id "<HF_USER>/<DATASET_NAME>" --root datasets/<DATASET_NAME> --episode-index 0
```

**合格标准**：从 Rest 出发，一次完成抓取、入盒、松开并空手退回 Rest；两路画面正常、无人手入画，跟随正常，条件与位置记录一致。补抓、掉袋、动作不完整、画面冻结或明显跟随异常，均不计入。

回看时按关节名称对照 action（目标指令）与 state（实际读数），看是否大致跟随；持续偏离、跳变或反复抖动要对照同一时刻的视频。正常延迟和快速转动不必直接判为失败；结尾是否退回 Rest，必须用视频确认。

测试通过后，把录制命令改成正式名称、`--resume=false`、`--dataset.num_episodes=15`，在第 1 格录 1 批，格内换点。以后沿用正式名称并改为 `--resume=true`。每批保存后逐条回看，有 2 条拒收就补录 2 条，直到该格累计 15 条合格。

**连续录制的循环**：录制 → 人工复位 → 保存 → 自动开始下一条。终端显示 `Reset the environment` 时不写入示范，利用默认 15 秒取出零食、摆好下一位置，人手及时离开两路画面和运动范围。复位期间遥操作仍可能运行，保持 Leader 稳定；时间不足，启动前增加 `--dataset.reset_time_s`。

| 按键 | 作用 |
| --- | --- |
| 右方向键 | 结束当前录制；复位时按会跳过剩余时间，不要连按 2 次 |
| 左方向键 | 放弃本次，进入复位后重录 |
| Esc | 停止整批；先退回稳定 Rest，当前条目可能被保存，仍需回看 |

日志显示 `Keyboard listener started` 时是全局监听；显示 `Using terminal keyboard input` 时要保持启动终端获得焦点。若显示 `Keyboard controls unavailable`，先停止排查。只有日志列出替代键时，才用 n、r、q 分别代替右键、左键、Esc。最后一条没有复位间隔，直接保存退出。

#### 第四步：补齐各格录制指南

沿用同一正式原始集，使用 `--resume=true`；每批只录 1 格，通常设为 15 条，回看后补足拒收数量再换格。第 1 格已有 15 条合格时，其余 8 格还需 120 条合格，不是再录 135 条。程序不会识别格子、换位置或统计合格配额。

用 1 张表逐条记录，不凭记忆：录前填格子与袋子中心坐标，保存后填实际 episode 编号，回看后填判收结果。坐标以整个摆放区靠近机械臂的左角为起点，记录向右、向前的距离。

| episode 编号 | 格子 | 向右 / 向前（mm） | 是否合格 | 拒收原因 |
| --- | --- | --- | --- | --- |
| 填实际编号 | A1 至 C3 | 实测值 / 实测值 | 是 / 否 | 合格时留空 |

判据：九格各 15 条合格，位置与编号记录完整。语音和终端的 episode 编号都包含拒收条目，不能用编号代替合格计数。

#### 第五步：筛除不合格示范指南

从记录表列出全部拒收编号。下面将它们排除在导出结果之外，原始集保留不动。把示例 `[3, 11, 17]` 换成实际编号，目标 `_v1` 目录必须不存在。三个系统用同一条命令：

```bash
lerobot-edit-dataset --repo_id "<HF_USER>/<DATASET_NAME>" --root datasets/<DATASET_NAME> --new_repo_id "<HF_USER>/<DATASET_NAME>_v1" --new_root datasets/<DATASET_NAME>_v1 --operation.type delete_episodes --operation.episode_indices "[3, 11, 17]"
```

判据：导出完成，保存原编号、新编号和坐标对照。导出会重新编号；后续回看和训练使用新版本。没有拒收条目时跳过这条命令，不传空列表。

#### 第六步：固定训练版本指南

第五步已导出 `_v1` 就保留它，不再向同名目录重复导出。**全部条目都合格**时才用下面的完整复制命令建立 `_v1`；三个系统相同，编号不变：

```bash
python -c "import shutil; shutil.copytree('datasets/<DATASET_NAME>', 'datasets/<DATASET_NAME>_v1')"
```

保存原始集与训练集的编号对照、判收表、位置与测试点记录、布置照片、cameras.json、校准文件和 LeRobot 版本。记录文件校验值或不可变版本号，之后不再向这个训练版本追加。

判据：固定训练目录中只含 135 条合格示范，各格 15 条，记录与文件一并保存；接着完成第七步验收。

#### 第七步：验收训练数据指南

先查看 `_v1` 的信息。三个系统用同一条命令：

```bash
lerobot-edit-dataset --repo_id "<HF_USER>/<DATASET_NAME>_v1" --root datasets/<DATASET_NAME>_v1 --operation.type info --operation.show_features=true
```

核对 4 项：

1. **数量与覆盖**：135 条、九格各 15 条，任务句一致，预留的 10 个测试新位置没有用于采集。
2. **字段与规格**：30 fps；包含 observation.images.top、observation.images.wrist、observation.state 和 action。两路图像形状为 480 × 640，状态与动作各 6 维。
3. **视频与编号**：将第三步查看命令的名称改为正式名称加 `_v1`，按新编号抽查首尾及原拒收附近条目；视频、数据与编号对照一致。
4. **版本记录**：第六步的记录齐全，固定版本不再追加。数据摘要不能证明位置配额，必须对照记录表。

**可以请 AI 协助验收**：提供数据集摘要、九格记录表、编号对照和回看视频，让 AI 按这 4 项检查、列出缺项。抓取、放入和空手退回 Rest 的完整性仍需逐条确认。

判据：4 项都通过，才进入训练。发现缺项、字段错误或视频不对应，先处理并重新验收。本期到数据验收为止，不启动训练。

### EP13 · ACT 篇：训练模型与结果检验

<!-- EP13 步骤与命令依据：站仓 13-train-act-locally.zh.md（content_version 20）和 src/lib/lerobot-platform-commands.ts；课程代码仓 autoDL/docs/zh/README.md、autoDL/autodl_act.py、ACT-1-Pick/plot_training_curve.py；LeRobot v0.6.1 configs/train.py；AutoDL 官方 https://www.autodl.com/docs/instance_pro_api/ 与 https://www.autodl.com/docs/instance_pro_data/。核对日期 2026-10-14。只替换原 EP13 预告，EP1–EP12 保留。 -->

<style>
.ep13-command, .ep13-command pre, .ep13-command pre code { text-align: left; }
.ep13-command code { hyphens: none; }
</style>

**主要内容**

先准备课程环境和固定的数据集，**本地训练与 AutoDL 云端训练二选一**；完成所选方式的训练后，统一检查模型和日志，最后运行 Rollout，让 Follower 自主执行 1 次任务，记录是否抓起、入盒和空手退回 Rest。

**注意事项**

- 股东自己的训练数据仍按 EP12 验收：九格各 15 条，合计 135 条合格示范。节目展示的现有实验使用 90 条、31,968 帧，不代表已经完成 135 条的采集目标；这 90 条全部参加训练，没有独立验证集。
- 本地训练和结果检验不需要机械臂上电；自主试运行由操作者亲自启动，按 EP8 的规程收尾。
- 新实验使用新的模型输出目录和日志名；恢复实验保留原目录。last 只表示最近保存的检查点。
- Linux 已按课程环境验证；macOS、Windows 的训练和 AutoDL 真实付费流程尚未完成课程实测。

#### 第一步：准备训练环境指南

在课程代码仓根目录打开终端，沿用 EP3 的虚拟环境。默认目录为 .venv；自己的目录叫 venv 或使用 conda 时，将激活命令换成原来的命令，不重复创建环境。确认打印的 Python 路径属于该环境：

**Linux · Ubuntu 24.04 · Bash**

```bash
source .venv/bin/activate
python -c "import sys; print(sys.executable)"
```

**macOS · Apple Silicon · zsh**

```bash
source .venv/bin/activate
python -c "import sys; print(sys.executable)"
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
.\.venv\Scripts\Activate.ps1
python -c "import sys; print(sys.executable)"
```

再安装固定版本的训练依赖，三个系统使用同一条命令：

```bash
python -m pip install "lerobot[training]==0.6.1"
```

准备：EP12 的固定训练目录已经验收。将后续命令的 `<DATASET_NAME>` 换成原始集名称，不带 _v1，命令会补上后缀；例如原始集为 so101_snack_in_box，训练时读取 so101_snack_in_box_v1。复现节目中的 90 条实验时，名称改为 exp1_snack_into_box。

判据：Python 路径正确，依赖安装完成，固定数据目录存在。每次新开终端都先激活同一个环境。后续所有命令都在代码仓根目录执行。Linux、macOS 的反斜杠后直接换行；Windows 长命令显示折行时，不手动插入回车。

#### 第二步：选择训练方式指南

**下面两种训练方式任选一种，不需要依次都做**。选择本地训练时，在自己的电脑上训练；选择云端训练时，将同一份固定数据上传到 AutoDL，训练结束后取回模型。完成所选方式后，直接进入第三步检查训练结果。

##### 本地训练

本地训练直接读取 datasets 下的固定版本，命令中的 local/ 是数据集标识，不需要 Hugging Face Token，也不上传数据。输出目录必须尚未存在；若已存在，继续原实验用下方的恢复命令，新实验则同时更换输出目录、实验名和日志名。

Linux 与 Windows 使用 CUDA，Apple Silicon macOS 使用 mps；先确认对应后端可用。Windows 的 PyTorch 需按电脑配置要求安装支持 CUDA 的版本。后端不可用时可将设备改为 cpu，训练会更慢。

**Linux · Ubuntu 24.04 · Bash**

```bash
python -c "from pathlib import Path; Path('outputs/logs').mkdir(parents=True, exist_ok=True)"
set -o pipefail
lerobot-train \
  --policy.type=act \
  --dataset.repo_id="local/<DATASET_NAME>_v1" \
  --dataset.root=datasets/<DATASET_NAME>_v1 \
  --output_dir=outputs/train/act_snack_in_box \
  --job_name=act_snack_in_box \
  --policy.device=cuda \
  --policy.push_to_hub=false \
  --steps=100000 \
  --batch_size=8 \
  --num_workers=4 \
  --seed=1000 \
  --policy.use_amp=false \
  --save_freq=20000 \
  --log_freq=200 \
  --wandb.enable=false \
  --wandb.project=lets-build-robots-s1 \
  --wandb.disable_artifact=true 2>&1 | tee -a outputs/logs/act_snack_in_box.log
```

**macOS · Apple Silicon · zsh**

```bash
python -c "from pathlib import Path; Path('outputs/logs').mkdir(parents=True, exist_ok=True)"
set -o pipefail
lerobot-train \
  --policy.type=act \
  --dataset.repo_id="local/<DATASET_NAME>_v1" \
  --dataset.root=datasets/<DATASET_NAME>_v1 \
  --output_dir=outputs/train/act_snack_in_box \
  --job_name=act_snack_in_box \
  --policy.device=mps \
  --policy.push_to_hub=false \
  --steps=100000 \
  --batch_size=8 \
  --num_workers=4 \
  --seed=1000 \
  --policy.use_amp=false \
  --save_freq=20000 \
  --log_freq=200 \
  --wandb.enable=false \
  --wandb.project=lets-build-robots-s1 \
  --wandb.disable_artifact=true 2>&1 | tee -a outputs/logs/act_snack_in_box.log
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
python -c "from pathlib import Path; Path('outputs/logs').mkdir(parents=True, exist_ok=True)"
lerobot-train --policy.type=act --dataset.repo_id="local/<DATASET_NAME>_v1" --dataset.root=datasets/<DATASET_NAME>_v1 --output_dir=outputs/train/act_snack_in_box --job_name=act_snack_in_box --policy.device=cuda --policy.push_to_hub=false --steps=100000 --batch_size=8 --num_workers=4 --seed=1000 --policy.use_amp=false --save_freq=20000 --log_freq=200 --wandb.enable=false --wandb.project=lets-build-robots-s1 --wandb.disable_artifact=true 2>&1 | Tee-Object -FilePath outputs/logs/act_snack_in_box.log -Append
if ($LASTEXITCODE -ne 0) { throw "ACT training failed; inspect the saved log." }
```

本次配置为总计 100,000 步、批量大小 8、4 个数据加载进程、随机种子 1000，关闭混合精度、W&B 和模型上传；每 200 步输出日志，每 20,000 步保存检查点。日志同时保存在 outputs/logs/act_snack_in_box.log，供后续绘图。

判据：训练步数持续增加，日志和检查点实际写出。100,000 步是总目标，任务效果仍需自主试运行确认。出现显存或视频解码错误时，先保留日志并排错。

**暂停与恢复本地训练（按需）**

需要暂停时，看到保存检查点的提示后，等下一条训练进度日志出现，再按 Ctrl+C。保存提示表示开始写盘，Ctrl+C 不会额外保存；最近检查点之后的步数需要重跑。

恢复时先激活原来的环境，确认最近检查点中同时有 pretrained_model 和 training_state，再执行对应系统的命令：

**Linux · Ubuntu 24.04 · Bash**

```bash
python -c "from pathlib import Path; Path('outputs/logs').mkdir(parents=True, exist_ok=True)"
set -o pipefail
lerobot-train \
  --config_path=outputs/train/act_snack_in_box/checkpoints/last/pretrained_model/train_config.json \
  --resume=true 2>&1 | tee -a outputs/logs/act_snack_in_box.log
```

**macOS · Apple Silicon · zsh**

```bash
python -c "from pathlib import Path; Path('outputs/logs').mkdir(parents=True, exist_ok=True)"
set -o pipefail
lerobot-train \
  --config_path=outputs/train/act_snack_in_box/checkpoints/last/pretrained_model/train_config.json \
  --resume=true 2>&1 | tee -a outputs/logs/act_snack_in_box.log
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
python -c "from pathlib import Path; Path('outputs/logs').mkdir(parents=True, exist_ok=True)"
lerobot-train --config_path=outputs/train/act_snack_in_box/checkpoints/last/pretrained_model/train_config.json --resume=true 2>&1 | Tee-Object -FilePath outputs/logs/act_snack_in_box.log -Append
if ($LASTEXITCODE -ne 0) { throw "ACT training failed; inspect the saved log." }
```

判据：从保存步数恢复权重、优化器和训练状态，继续到原配置总目标 100,000 步，日志追加至原文件。改过输出目录时，同步修改恢复配置路径；缺少 training_state 时不能完整恢复。

##### 云端训练（AutoDL）

选择云端训练的股东从这里开始；已经完成本地训练的股东直接进入第三步。上云前确认代码仓中有完整的 autoDL 文件夹、Python 3.12 和 OpenSSH 客户端；缺少文件时先更新课程代码仓。准备本机 SSH 密钥对，默认使用用户主目录下的 .ssh/id_ed25519 及对应的 .pub 文件，加密私钥需由 SSH Agent 提供。

**保存凭据并查询账号**：注册 AutoDL、完成实名认证，核对余额；进入“控制台 → 账号 → 设置 → 开发者 Token”新建 Token。三个系统使用同一组命令：

```bash
python autoDL/autodl_act.py auth
python autoDL/autodl_act.py preflight
```

在 auth 的隐藏提示中粘贴 Token，已有 Token 文件时跳过 auth。凭据保存在用户主目录下的 .config/autodl/token，不填入训练配置或命令参数；preflight 只查询账号，不租用实例。

**生成配置并预览**：将 `<RUN_NAME>` 换成新的实验名；将 GPU 规格、镜像 UUID、当前 Pro 小时价格、费用上限、总时限和下载预留时间替换为实际值。价格与预算单位为元，时间单位为分钟。GPU 和镜像编号查官方 API 附录或账号私有镜像列表，不照搬其他实例的报价。以下是三个系统通用的单行命令，整段作为 1 次提交：

```bash
python autoDL/autodl_act.py configure --config="outputs/cloud-configs/<RUN_NAME>.json" --gpu-spec="<GPU_SPEC>" --image-uuid="<IMAGE_UUID>" --dataset-root="datasets/<DATASET_NAME>_v1" --dataset-repo="local/<DATASET_NAME>_v1" --run-name="<RUN_NAME>" --hourly-price-yuan=<HOURLY_PRICE> --max-cost-yuan=<MAX_COST> --max-minutes=<MAX_MINUTES> --retrieve-minutes=<RETRIEVAL_MINUTES> --steps=100000 --save-freq=20000
```

再预览配置，不启动付费资源：

```bash
python autoDL/autodl_act.py submit --config="outputs/cloud-configs/<RUN_NAME>.json" --dry-run
```

判据：数据目录、实验名、训练目标、费用上限和时限与自己的计划一致，余额足够覆盖预算。安装环境、上传、训练和下载都计入时限；本地控制终端在取回结果前保持在线。

**确认后提交**：下面这条会租用付费实例。脚手架会上传并校验固定数据，运行训练，取回结果并检查关停状态；这些真实付费操作尚未完成课程实测。

```bash
python autoDL/autodl_act.py submit --config="outputs/cloud-configs/<RUN_NAME>.json"
```

**取回结果并核对资源**：结果保存在 outputs/cloud/实验名称/result/，保留完整 train/checkpoints、run.log、环境记录和校验文件；检查同级 controller.json 中的下载校验、关机与释放状态，再核对控制台和实际账单。下载失败时先保留云端文件，补取并校验后再释放；Pro 系统盘在关机后仍收费，实例释放后才结束后续费用。

需要提前停止时，换入实际实例 ID；关机不会额外保存检查点，也不会释放实例：

```bash
python autoDL/autodl_act.py stop --instance="<INSTANCE_ID>"
```

恢复云端训练时，先生成新的实验名称和配置，将 `<RESUME_CHECKPOINT>` 换成已下载的完整检查点目录，目录内须同时有 pretrained_model 和 training_state；再提交：

```bash
python autoDL/autodl_act.py submit --config="outputs/cloud-configs/<RUN_NAME>.json" --resume-checkpoint="<RESUME_CHECKPOINT>"
```

#### 第三步：检查训练结果指南

无论选择本地还是云端训练，完成后都要检查已保存结果，无须重新训练。下面的命令以本地输出目录为例；云端训练时，将 outputs/train/act_snack_in_box 换成已下载的 outputs/cloud/实验名称/result/train。三个系统使用同一条命令：

```bash
python -m json.tool outputs/train/act_snack_in_box/checkpoints/last/training_state/training_step.json
```

判据：完成本次训练时 step 为 100000；提前中断则按实际保存的步数判断。正常完成后保留 020000、040000、060000、080000、100000 这些完整检查点。pretrained_model 用于自主运行，training_state 用于恢复训练；不要只复制权重文件。

查看曲线前，确认代码仓中有 ACT-1-Pick/plot_training_curve.py，并在已激活环境中安装绘图库。三个系统用同一组命令：

```bash
python -m pip install "matplotlib>=3.10.3,<4"
python ACT-1-Pick/plot_training_curve.py --input="outputs/logs/act_snack_in_box.log" --output="outputs/logs/act_snack_in_box-curve.png" --open
```

输入是已保存的训练日志，输出是生成的 PNG；程序会尝试用默认浏览器打开，也可以直接打开图片。云端结果将输入改为 outputs/cloud/实验名称/result/run.log；使用其他日志名时同步修改输入路径。

判据：图片能显示日志中的训练指标。没有保存日志的旧实验无法补画完整曲线；训练损失下降只表示对示范的拟合改善，不能代替真机任务成功率。

#### 第四步：运行 Rollout 指南

Rollout 是加载训练好的模型，让 Follower 根据相机画面和关节状态自主执行任务。**这是本地与云端训练完成、结果检查通过后的共同最后一步**：在真实工作台上运行 1 次，观察模型能否完成零食入盒。

将 `<MODEL_DIR>` 换成已检查的完整 pretrained_model 目录。默认本地路径与云端下载路径分别如下，这 2 行是路径示例，不是启动命令：

```text
outputs/train/act_snack_in_box/checkpoints/last/pretrained_model
outputs/cloud/<RUN_NAME>/result/train/checkpoints/last/pretrained_model
```

准备：保持同款零食袋、盒子、top 和 wrist 两路机位、方向与分辨率，使用原 Follower 校准。将端口、机械臂 ID 换成自己的值，从稳定 Rest 出发，清空运动范围；准备承托装置，人员守在断电开关旁。自主测试不需要连接 Leader。

**以下命令会让 Follower 自主运动，由操作者确认后亲自执行**。机械臂退出时会断连并尝试卸力，可能下落，不能把 Ctrl+C 当成断电急停。

**Linux · Ubuntu 24.04 · Bash**

```bash
lerobot-rollout \
  --strategy.type=base \
  --policy.path="<MODEL_DIR>" \
  --robot.type=so101_follower \
  --robot.port="<FOLLOWER_PORT>" \
  --robot.id="<FOLLOWER_ID>" \
  --robot.calibration_dir=calibration/follower \
  --robot.cameras="$(cat cameras.json)" \
  --task="Pick the snack bag, place it in the snack box, then return empty to the rest pose." \
  --fps=30 \
  --duration=45 \
  --inference.type=sync \
  --return_to_initial_position=false \
  --display_data=true
```

**macOS · Apple Silicon · zsh**

```bash
lerobot-rollout \
  --strategy.type=base \
  --policy.path="<MODEL_DIR>" \
  --robot.type=so101_follower \
  --robot.port="<FOLLOWER_PORT>" \
  --robot.id="<FOLLOWER_ID>" \
  --robot.calibration_dir=calibration/follower \
  --robot.cameras="$(cat cameras.json)" \
  --task="Pick the snack bag, place it in the snack box, then return empty to the rest pose." \
  --fps=30 \
  --duration=45 \
  --inference.type=sync \
  --return_to_initial_position=false \
  --display_data=true
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
if ($PSVersionTable.PSVersion -lt [version]'7.3') { throw 'Use PowerShell 7.3 or later for camera JSON arguments.' }; $PSNativeCommandArgumentPassing = 'Standard'; $cameras = (Get-Content -ErrorAction Stop cameras.json) -join ' '; lerobot-rollout --strategy.type=base --policy.path="<MODEL_DIR>" --robot.type=so101_follower --robot.port="<FOLLOWER_PORT>" --robot.id="<FOLLOWER_ID>" --robot.calibration_dir=calibration/follower --robot.cameras="$cameras" --task="Pick the snack bag, place it in the snack box, then return empty to the rest pose." --fps=30 --duration=45 --inference.type=sync --return_to_initial_position=false --display_data=true
```

一次运行 45 秒，目标控制频率 30 Hz。参数 `--return_to_initial_position=false` 关闭程序自动回启动姿态，以便观察空手退回是否由模型完成；它不保证退出后保持末态。45 秒只限制控制循环，不能用作碰撞时的急停，单次推理也可能延迟退出。

判据：记录是否抓起、入盒、松爪并空手返回，记下抓取尝试次数和失败阶段，保留外部录像；base 策略不会自动保存测试视频或计算成功率。任务文字只用于标记，修改它不会让 ACT 学会新任务。一次完成只说明当前布置下能执行；结束后按 EP8 收尾，不同位置和光照的系统测试留到后续测试节目。

### EP14 · ACT 篇：验收与边界测试

<!-- EP14 本次修订：2026-10-19。依据本集实拍口播及课程 14-test-act.zh.md；课程细项归并为四个核心考察点，不将演示写成统计成绩。 -->

**主要内容**

用 EP13 训练好的 ACT 策略完成零食入盒，再从任务完成与重复执行、起点及朝向变化、终点变化、缺物与执行中干扰四个方面考察表现。通过移动零食、改变盒子位置、移走并放回物品，观察机械臂会继续执行、调整动作，还是出现抖动或抓取困难。

**注意事项**

- 沿用同一检查点、机位、校准和执行设置，一次只改变一种条件，保留连续录像。
- 起点和终点都选在机械臂可达、相机可见且路径安全的范围内，不用够不到的位置测试抓取能力。
- 执行中移物只在现场操作条件允许时开展。人员不进入运动区，不接触夹爪、不拉扯夹持物；条件不足就不做该项。
- 一次演示只说明该次布置下的表现。没有做过的项目不填成绩，抓空后的重试、人工帮助和程序退出后的复位分别记录。

#### 开始前：固定条件与完成标准

沿用 EP13“第四步：运行 Rollout 指南”的命令，先核对策略目录、端口、机械臂 ID 和两路相机。记录检查点、零食与盒子的初始位置、起始姿态、控制频率及实际执行参数，测试中保持不变。

先看零食是否整包进入盒内并松夹，再单独记录策略是否自行空手回位、完成后能否保持结果。程序退出后的复位不算策略自行回位；物品原本就在盒内，也不算完成了一次搬运。

#### 四个核心考察点

##### 一、任务完成与重复执行

先按训练时的布置做一次正常抓放，观察接近、闭爪、抬起、搬运、入盒和松夹。正常完成后，在策略持续运行的情况下把零食放回起点，观察能否再次抓放；重新启动程序后的成功另算一次试验。

| 推荐考察内容 | 观察重点 |
|---|---|
| 正常抓放 | 零食是否整包入盒、夹爪是否松开，失败发生在哪一步 |
| 放回零食，再次抓放 | 是否重新接近并完成搬运，是否需要重启或人工帮助 |
| 完成后继续观察 | 是否保持结果，是否再次抓取或破坏已经完成的状态 |

本集演示了正常抓放和放回后的重复执行。股东测试时，同时记下尝试次数与回位情况，避免只保留最后成功的一段。

##### 二、起点及朝向变化

盒子和机位不变，先只移动零食，再恢复原位置只改变朝向，分开观察位置和朝向对抓取的影响。

| 推荐考察内容 | 观察重点 |
|---|---|
| 原采集范围内换一个位置 | 是否找到新的抓取位置，还是仍向原位置接近 |
| 原位置旋转 90°、180° | 接近方向、夹取部位是否变化，是否抓空或滑落 |
| 新位置保持原朝向 | 能否在未采集过的具体位置完成抓放，失败发生在哪一阶段 |

本集尝试了把零食放远一些和改变朝向。没有采集前隔离记录的位置，记为“新选位置”，不称为独立留出位置。

##### 三、终点变化

零食起点不变，在启动前改变盒子的位置或朝向，观察机械臂是否把零食送往新的盒口。

| 推荐考察内容 | 观察重点 |
|---|---|
| 启动前平移盒子 | 实际投放点是否跟随盒口变化，还是仍在原位置松夹 |
| 启动前旋转盒子 | 是否适应新的盒口方向，零食是否完整留在盒内 |

本集演示中，盒子平移和横放后仍出现了完成抓放的情况。这些演示用于寻找可进一步测试的条件，不能据此推断盒子放到任意位置都能成功。

##### 四、缺物与执行中干扰

分别测试启动前缺物和运行中缺物，零食、盒子各做一组。两类情况发生的时机不同，分开记录，尤其留意盒子消失后是否连夹取零食也受到影响。

| 推荐考察内容 | 观察重点 |
|---|---|
| 启动时没有零食 | 是否保持、抖动、空抓或继续搬运，随后放回零食会怎样 |
| 启动时没有盒子 | 是否仍抓起零食，夹起后送往哪里、在哪里松夹 |
| 接触前移走零食 | 是否仍在原位置闭爪，抓空后是否改变动作 |
| 搬运阶段移走盒子 | 是否继续去原盒口，是否出现停滞、抖动或夹持变化 |
| 放回被移走的物品 | 是否恢复动作，恢复时是否重启过程序或提供过帮助 |

本集在开始时拿走盒子，观察到机械臂仍把零食放向原来的位置；运行中拿走盒子后，又观察到抖动和夹取困难，放回后恢复了抓取。记录这些不同反应，比直接判断“它理解了盒子”更有助于后续比较。

#### 记录结果与继续测试

每项保留初始布置照片和连续录像，按下面的内容做简短记录。完成情况、干预后的行为和停止原因分别填写，不把缺物观察混入正常入盒的成功率。

| 记录项目 | 填写内容 |
|---|---|
| 试次与模型 | 日期、试次编号、检查点、执行设置 |
| 改变的条件 | 零食和盒子的位置、朝向，缺物或移物的时机 |
| 实际动作 | 抓取、搬运、松夹、回位，以及抖动、抓空或滑落 |
| 结果与干预 | 是否入盒、尝试次数、人工帮助、是否重启、停止原因 |
| 录像 | 文件名与对应时间段 |

先按这四个方面完成一轮，再根据失败阶段选择下一项测试。后续比较 ACT、SmolVLA、π₀.₅ 或 VLM 控制时，尽量复用相同的物品、位置和记录方法。出现异常抖动、卡滞或碰撞趋势时，按 EP13 的退出规程停止，运动停止后再整理物品。

<!-- EP15-1 来源与核验日期：2026-10-21。
本集事实修正版口播、说明卡及发布文案；ACT 原论文 IV-A（https://arxiv.org/html/2304.13705v1）；
LeRobot v0.6.1 configuration_act.py、modeling_act.py：
https://github.com/huggingface/lerobot/blob/v0.6.1/src/lerobot/policies/act/configuration_act.py
https://github.com/huggingface/lerobot/blob/v0.6.1/src/lerobot/policies/act/modeling_act.py
状态与观测、马尔科夫策略定义核对 Stanford CS234 lecture2 与 Spaan POMDP 章节；不把单帧输入当成环境满足马尔科夫性质的证明。
-->

### EP15-1 · ACT的决策逻辑

**主要内容**

本集从输入与输出理解 ACT（Action Chunking with Transformers，使用 Transformer 预测动作块的方法）：摄像头画面和机械臂关节状态输入网络，网络一次预测一段未来动作，再由执行程序逐步发送。结合零食入盒，区分马尔科夫策略与当前观测，说明动作块、可选的时序集成，以及物品或盒子移动后可能出现的不稳定表现。

**注意事项**

- 当前观测不一定包含完整状态，单张画面可能缺少速度等信息。
- 本集网络单次推理读取当前观测；执行程序还可能保留动作队列或过去的预测。
- 一次预测多少步、实际执行多少步、是否启用时序集成，是不同设置。
- 动作目标是模型给出的指令，是否真正到位还要读取关节反馈。
- 扰动后可能出现不稳定动作，不能仅凭画面变化判断必然抖动，也不能据此断言 ACT 无法完成复杂任务。

#### 输入与动作块辨认指南

目的：分清送进模型的内容、模型预测的动作，以及机械臂实际执行的结果。

| 环节 | 本集对应的内容 | 核对重点 |
|---|---|---|
| 视觉输入 | 俯视与腕部摄像头画面 | 两路视角和训练时的名称、方向一致 |
| 关节输入 | 当前各关节状态 | 用实际读数，不用上一条目标代替 |
| 动作块 | 一段未来时刻的各关节目标动作 | 一次网络预测包含多步动作 |
| 执行反馈 | 实测关节状态与相机画面 | 目标动作不等于已经完成的运动 |

做法：先在 EP11 的模型输入预览中辨认两路画面，再对照 EP13 保存的模型配置，确认输入名称和动作维度。这里只读已有记录，无需让机械臂运动。

判据：能指出当前观测、预测动作块和实测结果各是什么，不把“网络输出了目标”写成“机械臂已经到位”。

#### 马尔科夫策略辨认指南

马尔科夫策略（Markov policy）依据当前状态选择动作，不再单独依赖完整历史。关键在于当前状态是否包含决策所需的信息；摄像头的一帧观测未必能做到这一点。

本集的两球例子中，球处在相同位置时，可以具有不同速度，因此接下来的运动也可能不同。单张位置图看不出速度，需要补充速度信息，或结合多帧估计。它说明的是观测缺少信息，不能据此说球本身“不符合马尔科夫性质”。

判据：解释本集 ACT 时，写“网络单次推理读取当前观测并预测动作块”；不从“只读当前画面”推出“当前观测就是完整的马尔科夫状态”。

#### 动作块与时序集成核对指南

动作块是一次预测得到的一段未来动作。LeRobot v0.6.1 的执行程序提供两种路径：未启用时序集成时，先把指定数量的预测动作放入队列，逐步取出，队列耗尽后再预测；启用时序集成（Temporal Ensembling）时，持续获得新的动作块，把多次预测中对应同一目标时刻的动作加权融合后执行。

| 配置字段 | 含义 | 核对方法 |
|---|---|---|
| n_obs_steps | 一次推理读取的观测步数 | 本集使用 1 步观测 |
| chunk_size | 一次预测的动作步数 | 查看实际检查点配置 |
| n_action_steps | 一次预测后取出执行的动作步数 | 可以少于预测步数，不超过动作块长度 |
| temporal_ensemble_coeff | 时序集成的权重参数 | null 表示未启用；非空时还要核对配套约束 |

本集保存的训练检查点为 chunk_size=100、n_action_steps=100、temporal_ensemble_coeff=null。若运行时没有覆盖参数，对应动作队列路径；讲解时序集成机制不代表这次运行已启用它。LeRobot v0.6.1 启用时序集成时要求 n_action_steps=1，实际运行还要核对启动参数。

判据：能从模型配置和启动参数说明实际采用哪条执行路径；时序集成融合同一时刻的预测，不把不同未来时刻的动作混在一起平均。

#### 扰动后的观察与记录指南

目的：将“看到抖动”与“判断抖动原因”分开记录。

复用 EP14 的固定条件，一次只改变一个条件。保留连续录像，记录改变时刻、机械臂反应与恢复情况；有日志时，对照预测目标、实测关节、动作发送频率和执行方式。出现异常运动时，按 EP13 的退出规程停止。

扰动可能让输入偏离训练分布，动作块切换与控制执行也会影响稳定性。时序集成可缓解部分不连续，不能保证消除抖动；没有对应记录时，不能把可能原因写成已查明的结论。

<!-- EP15-2 来源与核验日期：2026-10-25。
依据本集发布版口播、动态课件和01:39–01:51视觉预训练补注；
LeRobot v0.6.1 ACT 配置与实现：
https://github.com/huggingface/lerobot/blob/v0.6.1/src/lerobot/policies/act/configuration_act.py
https://github.com/huggingface/lerobot/blob/v0.6.1/src/lerobot/policies/act/modeling_act.py
课程代码仓 README 锁定 Python 3.12、LeRobot 0.6.1；开头硬件提交沿用原链接表7629d2a。
只写训练机制和阅读记录的方法，不把教学地形或三轮局部算例称为完整ACT训练实测。
-->

### EP15-2 · ACT模型的训练与优化

**主要内容**

从一份示范中取出当前图像、关节状态和后续动作，让 ACT 先预测，再与示范比较得到 Loss，通过反向传播和优化器调整参数。训练反复进行，模型逐渐学会当前任务；最后还要用未参与训练的数据和真实执行，检查它在新情况中的表现。

**注意事项**

- Loss 低说明预测更接近用于比较的示范，不等于机械臂一定完成任务。
- “尚未学会任务”不代表整个网络都是随机的：看图的部分可以先用已有的视觉知识。
- 反向传播负责算梯度，优化器负责更新参数；每个小批次的 Loss 都可能波动。
- 教学沟壑图帮助理解局部下降，不是完整 ACT 参数空间的实际地形。

#### 读懂动作误差与完整 Loss

示范记录了在当前观测之后，人实际给出了哪些动作。训练时拿它作为目标，与模型预测的一段未来动作比较；这里的“答案”是示范动作，不是模型已经执行后的实测关节反馈。

例如，某个关节预测 20 度，示范为 15 度，绝对差为 5 度；预测变成 18 度后，差缩小到 3 度。完整动作误差会汇总多个关节、多个时刻；数据归一化后，日志中的 Loss 数值不能直接当作“平均差几度”。

采用 CVAE 的 ACT，完整训练 Loss 包含动作重建误差和 KL 约束项，可记成“动作重建误差 + 权重 × KL”。动作部分要求预测接近示范；KL 部分约束潜变量的分布，使它接近预设的标准正态分布。

CVAE 是条件变分自编码器，用来在训练中表示示范动作的差异；它不是负责看图的视觉编码器。KL 也不是另一种关节角度误差。看训练曲线时，先确认显示的是总 Loss、动作误差还是 KL 项。

<h4>图 1　ACT 训练与优化：从示范到参数更新</h4>
〔配图：训练与优化总览.svg〕
<p style="font-size:9.5pt; line-height:1.5;">上方复用节目课件，展示共享视觉骨干、Transformer、训练后验及梯度回传；下方串起训练步骤。角度与 0.311 为局部动作头教学算例，不是完整 ACT 的实测训练总 Loss。</p>

#### 从预测到参数更新

顺着图 1 读一轮训练：左侧是同一个时刻的两路图像和关节读数，下方的后续示范动作作为训练目标。ResNet-18 提取图像特征，Transformer 融合观测并预测未来动作，右侧把预测与示范放在同一基准上比较。

- 前向计算沿实线走，得到预测和 Loss；此时只是用参数算结果，参数尚未更新。
- 反向传播沿虚线回算梯度，找到哪些可训练参数影响了误差；算出梯度也不等于已经改了参数。
- 优化器读取梯度，再更新权重和偏置。用相同输入再预测，可以观察更新效果；正式训练继续从数据集中取后续批次。

图中的训练后验编码器会读取示范动作，产生潜变量 z；这一训练分支不能当成实际推理时也知道未来动作。自主运行不读取未来示范，LeRobot 0.6.1 的 ACT 推理将 z 设为零。图中的 W、b 用来概括可训练参数，不表示整个网络只有一组权重和偏置。

| 一轮训练 | 具体做什么 |
|---|---|
| 取样 | 从示范中取一批当前观测和后续动作 |
| 前向计算 | 用当前参数预测动作块，计算训练 Loss |
| 反向传播 | 计算各个可训练参数改变一点，会怎样影响 Loss |
| 优化更新 | 优化器根据梯度和学习率，更新权重、偏置等参数 |
| 再次训练 | 用更新后的参数处理后续批次，继续比较与更新 |

梯度指出局部上升最快的方向，沿负梯度方向可以尝试降低 Loss；学习率影响一步更新多大。课程使用的 AdamW 还会利用历史梯度调整更新，不是只根据当前坡度迈固定一步。

小批次让每次计算更省资源，但每批抽到的数据不同，Loss 不保证逐步下降，也不保证与全量训练走完全相同的路线。训练时看一段时间的趋势，并结合验证与执行结果；不追求把训练 Loss 无限制压到零。

#### 图 2　梯度下降：沟壑、方向与步长

〔配图：梯度下降与沟壑.svg〕

图 2 将参数组合与 Loss 的关系压缩成可看见的地形：平面位置代表参数的不同取值，高度代表误差大小。曲面上有多座山峰和低谷，红线展示沿局部梯度下降的过程；走到一个低谷，不代表找到了所有参数组合中的最低点。

梯度告诉我们附近往哪个方向上升最快，负梯度给出尝试下山的方向。一步迈多大，还取决于学习率和优化器。步子过大可能越过低谷、来回振荡，过小则需要更多次更新；一次下降后，下一次还要重新计算当前位置的梯度。

这张沟壑图采用独立函数与数值梯度下降，只解释局部方向、步长和低谷；ACT 实际参数更多，并使用 AdamW。图上的 30 步、红线形状和地形高度，不对应这次 ACT 的实际训练步数、参数轨迹或 Loss 日志。

#### 视觉预训练与任务学习

ResNet-18 负责把图像变成视觉特征。它可以先用 ImageNet 图片学会一些看图的能力，再跟着 Transformer 一起学习机械臂任务；看懂部分图像特征，不代表已经知道怎样把零食放进盒子。

LeRobot 0.6.1 的 ACT 默认加载 ResNet-18 的 ImageNet 预训练权重，并在训练中继续优化视觉骨干。课件中的“共享权重”另指俯视与腕部两路图像使用同一套视觉骨干参数；“从哪里初始化”与“两路是否共用参数”是两个问题。

#### 用新数据与实际执行检查泛化

| 数据或测试 | 用来判断什么 |
|---|---|
| 训练集 | 参与参数更新，观察模型是否学得动 |
| 验证集 | 不参与梯度更新，用来比较检查点和调整训练方案 |
| 测试集 | 留到方案确定后评估，不反复拿它调参数 |
| 真实执行 | 换未参与训练的位置或布置，观察抓取、搬运与松夹是否完成 |

有示范答案的验证集或测试集仍然可以计算 Loss。机械臂自主运行时，通常没有每一步对应的标准动作，不能像训练一样直接计算同一种监督 Loss，要记录任务完成情况与失败过程。

同一段示范的相邻帧很相似，划分数据时优先按完整回合或采集条件分组，避免相邻帧分到训练和测试两边。这个片段没参与训练，不代表它与训练场景有足够差别。

训练 Loss 很低而新场景表现变差，可能出现了过拟合，也可能是相机、物品或执行设置发生变化。先核对输入与配置，再按 EP14 的方法一次改变一个条件，记录模型检查点、布置、完成情况、人工干预和录像。若没有实际划分验证集或测试集，就不能把训练曲线写成独立泛化评估。

<!-- EP15-3、EP15-4、EP16 来源与核验日期：2026-11-02。
Jeff 本轮确认三集已发布。正文依据各集当前中文教程、EP15-3/EP15-4 口播稿及 EP16 v3 成片配套记录；本轮不重新执行训练或真机测试。
课程正文：15-3-act-architecture-and-prediction.zh.md、15-4-act-robot-control.zh.md、act-finetune-new-camera.zh.md。
课程代码仓核对提交 6d03a4b638930165c9fe9b9a1dfa4b45cc13580f，ACT-1-Pick/finetune/README.md 与 finetune_camera.py。
EP16 图片原样复用本集课件的 old-top.jpg、old-wrist.jpg、new-top-2026-10-30-221627.jpg、new-wrist-2026-10-30-221627.jpg、measured-a5/training-loss-zh.svg、measured-a5/fit-progress-zh.svg。
本轮追加不改 EP1—EP15-2 正文；5 条示范均用于训练，离线 MAE 是训练数据拟合诊断，不是独立验证或成功率。
-->

### EP15-3 · ACT 的网络结构与动作预测

**主要内容**

顺着图像进入模型的路径，看 ACT 怎样把相机画面和关节读数变成一段动作。ResNet-18 提取图像特征，Transformer 结合这些特征和机械臂状态，预测未来各时刻的目标；训练时另有 CVAE 后验支路，帮助学习示范中的动作差异。

**注意事项**

- 图像特征是一组模型计算出的数字，不能直接当作人工标好的零食坐标。
- 两路相机共用视觉网络的参数，但各自处理不同画面。
- 动作块中的每一行对应一个未来时刻，整段并行预测，不是逐行等待上一个预测结果。
- 未来示范动作只在训练中可用，自主运行时不能拿它帮助预测。

#### 沿网络找输入与输出

对照 EP15-2 的“ACT 训练与优化”结构图，先沿实线找到图像、关节状态和动作输出，再找到下方的训练后验。

| 路径 | 输入与处理 | 得到什么 |
|---|---|---|
| 视觉编码 | 俯视与腕部 RGB 图像经过共享 ResNet-18 | 两路各自的图像特征 |
| 观测融合 | 图像特征、当前关节状态与潜变量进入策略编码器 | 结合当前观测的信息 |
| 动作预测 | 解码器用有顺序的动作位置查询读取编码结果 | 未来 100 步、每步 6 个目标 |
| 训练后验 | 当前关节状态和未来示范动作进入另一套编码器 | 训练时采样使用的潜变量 |

这里的 token 是网络处理的一项向量表示。图像中的一个特征位置可以成为一个 token；位置编码帮助网络区分它来自哪里，动作查询则区分它对应哪个未来时刻。

注意力根据查询与键的匹配，对值向量加权组合。它帮助网络从输入中读取相关信息，但注意力权重不能直接读成“抓取成功概率”。

判据：能指出“看图”“融合当前观测”“输出动作”分别发生在哪一段，并分清训练后验与策略编码器。

#### 训练与自主运行对照指南

CVAE 是条件变分自编码器。相近的画面下，人示教的接近路径和夹取时序仍可能不同，潜变量用来表示这类动作差异。

| 核对项 | 训练时 | 自主运行时 |
|---|---|---|
| 当前图像与关节读数 | 输入策略网络 | 输入策略网络 |
| 未来示范动作 | 输入后验，并作为损失比较目标 | 不可获得，不作为策略输入 |
| 潜变量 z | 从训练后验采样 | 本版本设为零 |
| 后验编码器 | 参与训练 | 绕过这一支路 |
| 策略编码器、解码器与动作头 | 参与训练 | 保留，用来预测动作 |

做法：对照保存的模型配置，核对相机名称、状态维度、动作块长度和后处理器。这里使用 2 路相机、6 维动作和 100 步动作块；其他模型按自己的配置读取。

判据：部署时仍保留融合图像与状态的策略网络；z 设为零不等于对所有可能动作取平均，也不保证输出一定安全或成功。

### EP15-4 · ACT 如何控制机器人

**主要内容**

把模型预测出的动作交给控制程序，再由机器人驱动转换为电机目标。结合动作队列，理解什么时候重新调用 ACT、30 Hz 控制频率表示什么，以及怎样区分任务完成、程序退出和电机卸力。

**注意事项**

- 目标位置是命令，当前位置是实际读数；下发目标不等于已经到位。
- 五个关节的位置目标与夹爪开合标度使用不同单位，不能把六个数都读成角度。
- 摄像头帧率、动作发送频率和 ACT 查询频率分别核对。
- 自动回位是程序动作，不能直接当作模型学会了空手返回。

#### 从模型输出查到电机目标

| 顺序 | 做什么 | 核对重点 |
|---|---|---|
| 1 | ACT 预测归一化动作块 | 一行是一个时刻的 6 维目标 |
| 2 | 程序取出一行动作并反归一化 | 恢复关节角度和夹爪标度 |
| 3 | 驱动按校准关系转换并下发 | 位置目标，不是关节位移增量 |
| 4 | 电机跟踪目标，程序读取反馈 | 后续观测使用实测位置 |

例如，当前读数为 20 度，转换后的目标为 30 度，含义是朝 30 度运动，不是再增加 30 度。程序通常不会逐个等待关节到位才发送下一条目标，电机持续跟踪更新后的目标。

判据：能分别指出预测目标、下发目标和实测关节位置；判断任务是否完成还要看零食是否入框、松开和空手返回。

#### 动作队列与频率核对指南

本次保存配置为 chunk_size=100、n_action_steps=100，关闭时序集成。按不额外插值、每个周期取一条动作的条件理解：

| 控制步，从 0 开始 | ACT 在做什么 | 电机收到什么 |
|---|---|---|
| 0 | 队列为空，预测 100 步 | 第 1 行目标 |
| 1 至 99 | 依次取旧队列，不重新预测 | 第 2 至 100 行目标 |
| 100 | 根据此时观测预测新动作块 | 新块第 1 行目标 |

外层即使取得了新画面，旧队列里的目标也不会自动改变。下一次推理读取新观测时，模型才有机会改变预测。

30 Hz 的名义周期约为 33.3 毫秒。工作提前完成时，程序等待剩余时间；工作超过预算时，这一轮频率就会降低。相机标称 30 fps 不证明实际控制始终达到 30 Hz，也不表示每秒调用 ACT 30 次。

排查频率时，先保留日志，再检查取图、推理、通信和可视化各自的耗时。单次低频告警不能代替整段平均频率，也不能单凭它断定模型推理过慢。

#### 任务结束与卸力检查指南

ACT 的动作头只给出位置目标，没有单独的“任务完成”或“停止”指令。运行结束由时长限制、操作者停止或外部监督程序处理。

1. 运行前按 EP13 的流程准备承托，核对退出后自动回位是否关闭。
2. 停止时先请求结束策略，确认程序退出、不再发送动作。
3. 检查电机是否卸力；异常退出不能当作已卸力，必要时在关节得到支撑后切断电机电源。
4. 记录入框、松夹、策略返回、程序停止和卸力各自发生的情况。

判据：机械臂停止运动、控制程序退出和电机卸力分别确认；程序回位不计入模型的自主完成。

### EP16 · ACT 预训练与微调：适应新机位

**主要内容**

我们已经用 90 条示范训练过一个零食入框 ACT。现在任务相同，相机位置、光照和背景却变了，就从已有权重继续训练，让模型学习新画面与动作的关系。这次先用光照 A 下的 5 条新示范，微调 1000 步，再比较训练前后的动作预测与实拍表现。

**注意事项**

- 这次的预训练起点已经学过原来的 90 条示范，不是只用 5 条数据从头训练。
- 原模型、原数据和校准保留，新数据与微调模型另存。
- 5 条新示范全部参与训练，没有独立验证集；误差下降只说明对这些示范拟合得更好。
- 实拍展示一次原模型失败、一次微调后成功，不据此计算重复成功率或认定两种光照均已适配。

#### 先分清三种开始训练的方式

| 方式 | 从哪里开始 | 适用情况 |
|---|---|---|
| 从头训练任务策略 | 不加载旧的零食入框 ACT；视觉骨干仍可使用 ImageNet 权重 | 重新学习任务策略 |
| 微调 | 加载已训练 ACT，使用新的优化器 | 用新示范适应变化 |
| 断点续训 | 恢复模型、优化器状态与原训练进度 | 接着完成中断的训练 |

这次加载原来 100000 步的模型，新一轮从第 0 步计数。网络结构不变，继续更新视觉骨干和动作预测网络的参数。训练开始时的 ImageNet 视觉权重、原来 90 条示范留下的任务权重、现在的新环境微调，是同一套模型经历的不同阶段。

#### 新环境检查与示范采集指南

任务仍是从 Rest 出发，抓起零食、放入框内、松开夹爪，再空手回到 Rest。Rest 是我们约定的停放姿态。

<table style="width:100%;table-layout:fixed;font-size:10pt;text-align:center;"><thead><tr><th>原训练环境</th><th>新环境</th></tr></thead><tbody><tr><td>〔配图：old-top.jpg〕</td><td>〔配图：new-top.jpg〕</td></tr><tr><td>〔配图：old-wrist.jpg〕</td><td>〔配图：new-wrist.jpg〕</td></tr></tbody></table>

图 1　上排为固定机位，下排为夹爪机位。任务相同，输入画面已经变化。新环境照片记录调整机位时的布置，不作为测试成功的判据。

1. 先检查两路画面。使用稳定设备标识核对 top 与 wrist，记录实际分辨率、方向和光照；不要照抄别人的设备路径。
2. 参照图 1 固定机位。录制与运行使用同一份相机配置，本次为 640 × 480、30 fps，顶部软件旋转 0 度、腕部 180 度；自己的方向按实际画面确认。
3. 按 EP13 的流程检查原模型在新环境中的表现，保留录像，记录失败发生在接近、夹取、入框还是返回阶段。
4. 按 EP12 录制新示范。框固定，零食在约定范围内改变起点，每条包含完整动作和空手返回。
5. 逐条回看，排除缺画面、动作不完整或需要人工补救的示范，记录回合编号与光照条件。

本次实际数据为 5 条、1648 帧，约 54.93 秒，全部用于训练。录屏还包含准备、等待和复位，其时长不等于数据集时长。

#### 微调准备与参数速查

课程代码入口为 ACT-1-Pick/finetune_camera.py，完整命令与数据划分示例见[相机适配操作说明](https://github.com/Yanshi-Robotics/Lets-Build-Robots-S1-SO101/blob/main/ACT-1-Pick/finetune/README.md)。先进入已安装 LeRobot 0.6.1 的课程环境，在课程仓根目录查看帮助；这一步不启动训练或机器人：

```bash
python ACT-1-Pick/finetune_camera.py --help
python ACT-1-Pick/finetune_camera.py prepare --help
```

Linux、macOS 与 Windows 使用同一个 Python 入口，环境激活按 EP3 的对应系统步骤操作。CPU、MPS 与 CUDA 是程序提供的设备选项，不代表它们都做过本次训练验证。

| 顺序 | 入口 | 做完后检查 |
|---|---|---|
| 1 | prepare | 旧模型、新数据、完整回合划分和输出目录都正确 |
| 2 | preview | 原图和增强图仍能看清物体与夹爪 |
| 3 | train | 使用新目录，保存本轮配置、日志和检查点 |
| 4 | evaluate | 只在有独立验证示范时比较候选模型 |

普通 prepare 流程使用训练与验证划分。本次 5 条试验明确启用了 --train-only-pilot，并设置 --steps 1000、--save-freq 250、--log-freq 10。它不能进行独立验证排名；不要把已训练过的回合重新标成验证集。

| 参数 | 本次实际设置 |
|---|---|
| 训练示范 / 独立验证 | 光照 A，5 条 / 0 条 |
| 视觉骨干 / 其余网络学习率 | 1e-6 / 3e-6 |
| batch size / seed | 8 / 1000 |
| 微调步数 / 保存间隔 | 1000 / 250 步 |
| 日志间隔 | 每 10 步记录区间均值 |
| 亮度、对比度增强 | 各 0.9 至 1.1 |
| 归一化与反归一化 | 保留原模型处理器的统计量 |

1000 步是 1000 次参数更新，不是 1000 条示范。操作说明中的默认 5000 步、每 1000 步保存，以及训练与验证配额，属于另一套扩大实验设置；复现这次试验要核对上表和明确的试验模式。训练按所用电脑的 GPU 使用规则执行，不需要机械臂通电。

#### 训练曲线与拟合结果阅读指南

〔配图：training-loss-zh.svg〕

图 2　本次微调的训练损失，每个点是 10 步的均值。先看图 2 的整体趋势，再核对曲线名称和统计方式。

总损失的前 10 步均值为 0.4363，最后 10 步为 0.1206。第一个点已经包含训练更新，不能把它当成原模型训练前的误差。本次总损失为“动作 L1 + 10 × KL”，归一化后的数值不能直接读成角度或成功率。

〔配图：fit-progress-zh.svg〕

图 3　原模型与 250、500、750、1000 步检查点在同一批 5 条训练示范上的动作预测误差。MAE 是平均绝对误差，归一化 MAE 依次为 0.4671、0.1832、0.1382、0.1217、0.1083。

图 3 关闭随机增强，示范动作只用于评分；它与图 2 统计方式不同，不能拼成同一条曲线。拟合误差下降不等于泛化已经通过，仍需独立数据与自主测试。

#### 自主测试与结果保存指南

这次先取最后保存的 1000 步检查点上机，没有通过独立验证选出“最佳模型”。实拍中，原模型的一次运行未完成入框；微调后的一次运行完成抓起、入框、松开和空手返回。

| 已有记录 | 能据此判断什么 |
|---|---|
| 5 条新示范与训练日志 | 这次怎样采集和更新参数 |
| 同批训练数据的动作误差 | 模型对这些示范拟合得更好 |
| 微调前后各一次展示录像 | 这两次运行分别失败、成功 |
| 尚未完成的独立验证与多次测试 | 不能据此计算泛化表现或重复成功率 |

后续扩大实验时，另外录制验证示范并覆盖光照 A、B，按完整回合划分，避免同一回合的相邻帧落入两边。先用验证数据比较检查点，再固定模型进行自主测试。

原先安排为 10 条训练、4 条验证；光照 A、B 各 10 次独立自主测试，目标为各至少 8/10 次完整完成。这是后续实验安排，不是本次已经取得的结果，也不是保证有效的最低数据量。

1. 冻结模型和布置，使用未拿来调参的位置开始测试。
2. 每次记录抓取、入框、释放、空手回 Rest、人工干预与停止确认，保留连续录像。
3. 失败时按阶段查原因；有必要时每轮补 5 条训练示范，再重新训练和验证。
4. 用于调整方案的测试不再算独立测试，另留新的测试条件。

| 每次记录 | 填写内容 |
|---|---|
| 模型 | 原模型或微调检查点、训练步数 |
| 布置 | 机位、光照、零食起点与框位置 |
| 执行结果 | 抓取 / 入框 / 释放 / 空手返回是否完成 |
| 停止与干预 | 是否接管、程序是否停止、卸力是否确认 |
| 证据 | 连续录像、日志和失败阶段 |

停止流程沿用 EP13 与 EP15-4，运行参数关闭退出后的自动回位。保存原模型、处理器、新数据、划分表、相机配置、训练日志和测试记录。能否适应其他位置、光照或下一次搬迁，要由对应测试回答。

### EP17 · 具身智能架构与VLA

<!-- EP17 内容依据：V2 中文正片 EP17（2026-12-06 结项）与站仓 05-snack-bar/embodied-agent-system-0-1-2.zh.md（content_version 9），2026-12-09。 -->

**主要内容**

模块 3 里我们已经用 ACT 让 SO-101 学会把一种零食放进盒子。从这一集开始进入模块 4 零食分拣，我们要把这台机械臂升级成一套零食分拣工厂（Alice Sorting Factory v2.0.0）。它能听懂自然语言、看清绿垫上摆着什么，把三种零食分别放进对应的货盒，遇到异常还能自己停稳或安全放回。这一集先不上电也不录数据，先把实机效果、实时异步的三层架构，以及为什么用 1 个语言条件 VLA 取代多套单任务 ACT 讲清楚。

**注意事项**

- 注意区分两套双系统说法：这里讲的是应用级三层架构（外部 VLM 做 System 2 大脑、独立 VLA 做 System 1 小脑、确定性安全逻辑与舵机伺服做 System 0 脊髓），与单个 VLA 内部拆成视觉语言骨干加动作头的粒度不同。就算小脑换成本身带双模块的 π₀.₅ 或 GR00T，跑多包连续分拣和毫秒级急停仍需要外层编排和 System 0 护栏。
- 开放世界识物和拒抓陌生异物留在 System 2 大脑。开启实时语音时，语音模型只做薄前端负责听、说、打断和急停，不能代替后端 VLM 看图，也不能直接调用机械臂工具。
- 运动中出现物理卡阻或碰撞时，System 0 立刻进入 COLLISION_HARD_LOCK 锁死全部关节。系统不会自动松爪或回位，必须由人介入检查。
- 非碰撞异常按所在区域处置：在绿垫上方且无人手时原位松爪抬升；在料仓上方时保持闭爪高抬，带回绿垫中心放稳后再回 Rest。

#### 零食分拣终局与三层架构速查

这一部分采用单人桌面闭环分拣。操作者把零食摆在绿垫上，机械臂负责归盒：夏威夷果仁酥进左盒，南瓜仁酥进中盒，小麻花进右盒。整套流程不需要第二个人配合，一个人就能录完数据并反复测试。同一套底层控制向下驱动实体 SO-101，向上可以在零 3D 的朴素调试模式和带实时循环 HUD 的 3D 工厂模式之间切换。

〔配图：factory-frontend-preview.zh.webp〕

图 1　实体 SO-101 机械臂与分拣工厂交互界面。俯视相机 TOP 和腕部相机 WRIST 送入算法，第三视角相机只用于观察和录视频。

人说一句把绿垫上的小麻花和南瓜仁酥归位，为什么不让一个大模型直接输出 6 个电机角度？因为三件事的节拍差了两个数量级。清点库存和排顺序大约每秒更新 1 次就够。盯住软袋形变并修正 6 个关节，需要每秒 30 次的视觉闭环。手臂快撞盒或者人拍下急停时，系统必须在几十毫秒内锁住姿态。早期同步串行版把看图思考和动作执行排在一条线上，单次云端思考花掉 11 到 27 秒。VLA 抓取的 20 秒里大脑还看不见桌面，人手伸进来也叫不停。升级到 v2.0.0 后拆成异步并行的三层，分工见图 2。

〔配图：architecture.zh.svg〕

图 2　实时异步三层架构总图。蓝色虚线是异步持续感知与状态回传，实线是同步任务派发和 30 Hz 控制，红色双线是绕过大模型的硬实时急停与在途抢占。

| 层级 | 典型节拍 | 通用职责 | SO-101 分拣工厂实装 |
|---|---|---|---|
| System 2 大脑 | 5 Hz 哨兵 + 0.5–1.5 Hz VLM | 语义理解、维护世界状态、在途监督 | WorldStateEngine、本地 4B 或云端 VLM 路由、6 工具 ReAct |
| System 1 小脑 | 25–50 Hz | 连续抓取、放物与局部接触 | 单一语言条件 VLA（30 Hz 零限幅，三模型热切） |
| System 0 脊髓 | 100–1000 Hz / 小于 1 ms | 底层伺服与高速物理安全保护 | 舵机片上 PID、独占串口、碰撞硬锁、分区回垫放物与 Esc 持位急停 |

在 2026 年 12 月 5 日的真机测试中，本机 RTX 5070 Ti 上微调后的本地 4B 模型与 SmolVLA 同卡运行。双摄盘点中位耗时 808.9 ms，在途监督中位耗时 674.2 ms。料仓上方在途拦截的硬件抢占延迟为 0.04 ms，整段带回绿垫放稳耗时 8.553 s，回 Rest 最大关节误差 1.836°。

以后上机调试遇到问题时，先按下面这张表定位该查哪一层。

| 现场场景 | 归属层级 | 对应处置 |
|---|---|---|
| 绿垫摆几种零食或混进陌生包装，人说只收小麻花 | System 2 大脑 | 双摄盘点并拒抓陌生包装，只向小脑派发小麻花的英文分拣指令 |
| 刚抓完一包，手臂停在绿垫上方挡住顶摄，需要重盘桌面 | 编排层 Harness | 先查关节姿态确认挡镜，调用 return_arm_to_rest 让出视野再盘点 |
| 包装靠边第一次抓滑，或抓取总偏 2 cm | System 1 小脑 | 交给 VLA 闭环重新对准，或回查数据与模型，不让大脑直接微调关节 |
| 运动中手腕卡阻滞后超阈值，或操作者按下 Esc 急停 | System 0 脊髓 | 触发碰撞硬锁或小于 1 ms 持位急停，原地锁死关节，不自动松爪或回位 |
| 夹爪抓着果仁酥移到左仓上方时被安全监督叫停 | System 0 脊髓 | 不在仓上直接丢落，执行闭爪带回绿垫放稳后再回 Rest |

#### 单一语言条件 VLA 与三条实现路线

从 ACT 换成单一语言条件 VLA，先把边界说公道。绿垫每次只放 1 包零食时，俯视画面本身就能分辨包装颜色和形状，纯视觉单权重 ACT 也能分清该进哪只盒。真正拉开差距的是多包桌面调度。绿垫同时放着小麻花和南瓜仁酥，操作者只想先收其中一种时，不读文字的 ACT 听不懂指定，容易抓错或在两包之间摇摆。语言条件 VLA 只要 1 套常驻权重，配 3 句互异英文指令就能按口令点选目标，借助预训练视觉语言骨干应对光照变化也更稳。

〔配图：system1-routes.zh.svg〕

图 3　System 1 执行层三条路线对比。把小脑收口到统一接口后面后，底层换哪款 VLA 或接离线仿真器，上层大脑和安全护栏都不用改动代码。

我们在同一份 120 条清洗数据（96 条训练加 24 条分层开发集）上训练并离线评测了三款主流开源 VLA，结构化真机盲测横评留到后续节目展开：

- **SmolVLA V2（1.024 GiB）**：通过全部三项离线门禁的主力模型。反事实换词幅值达到 17.002°，并已在真实 SO-101 上以 27.1 到 28.3 Hz 跑通连续分拣闭环。
- **π₀.₅ V2 全参微调（2.83B）**：关节轨迹误差最低（h15 五轴平均 3.705°）且零越界。但全参视觉锚定偏强，同帧换词幅值压到了 2.156°。
- **GR00T N1.7 V2（3B）**：全部 10 个检查点都通过语言门禁，起步离位最平顺。不过单轴 wrist_roll 误差超过了静置基线。

用约 96 条示范微调 0.45B 到 3B 的 VLA 时，模型会很快绑死在这台 SO-101 的标定、双摄机位和三条固定指令上。它还会出现灾难性遗忘，不再像通用模型那样认识训练集之外的物品。2026 年 12 月 5 日的真机测试里，绿垫放进一包未见过的蓝色软包装，就是靠 System 2 大脑一眼识别并拒绝派发抓取。所以这一部分按顺序推进：下一集 EP18 先把双摄桌台架好、录下 120 条三种零食分拣示范，再去清洗、训练和部署小脑，最后接上编排层、安全监督和 3D 语音交互外壳。

### EP18 · 零食分拣任务与数据采集

<!-- EP18 操作与命令依据：V2 中文正片 EP18（2026-12-09 v2 成片）、站仓 03-first-act/vla-task-and-data.zh.md（content_version 34）、src/lib/ep17-batch-commands.ts、src/lib/lerobot-platform-commands.ts 与开源仓 VLA/collection/README.md，2026-12-09。 -->

**主要内容**

这一集设计第一个桌面 VLA 分拣任务并录完真机示范。我们先看满桌多包杂乱分拣为什么容易失控，再把任务拆成绿垫单包配远端三盒的起步方案，顺手给夹爪贴海绵并套防滑指套增大摩擦力。接着定好三条互异英文指令和每品 40 条（共 120 条）采集预算，配齐环境、串口、双摄 6% 安全红框与 Rest 姿态后录完数据并断电离线回看。需要核对硬件标定或排查抖动时，再在空桌上跑一次纯开环的 `lerobot-replay` 真机诊断回放。

**注意事项**

- 不要把三种零食写成同一句笼统指令，否则指令不含目标盒信息，模型会忽略文字触发语言坍缩。
- 桌面不贴定位胶带。顶摄画面里绿垫和三只白盒距离四边留出至少 6% 安全边距，关掉直射反光台灯避免白盒过曝。
- 录制默认关闭 `--display_data=false`，防止 Rerun 实时渲染拖慢主线程导致 30 Hz 掉帧。
- 同一摆位不要一会儿正拧、一会儿反拧。常规微调保持在 -48° 到 +60°，超过 55° 的大角度统一向顶视逆时针方向翻到 +120° 以内，避开正拧 +85° 和反拧 -85° 的动作多峰冲突。
- 黑客松里每种指令 5 条左右的案例属于固定构图轻量微调。本集三盒软袋多点位分拣按每品约 40 条（共 120 条）起步，每种录完前 32 条后彻底重摆桌面录最后 8 条，并记下 `dev_start`。
- `lerobot-replay` 不接主臂、不读相机也不跑模型，只按硬盘动作纯开环驱动从臂。日常抽查 120 条数据用离线 `lerobot-dataset-viz`，绝不在摆满零食和白盒的桌上跑 REPLAY。

#### 第一步：任务简化、防滑改爪与三条英文指令指南

刚开始设计 VLA 任务时，很容易想到把很多包零食随机摊满桌面，让机械臂按任意顺序逐包分拣。这个任务在机器人操控里属于 L4 到 L5 级的困难问题（参考工业随机料箱抓取分级，留到模块 9 专门拆解）。我们第一轮拿 9 包混堆桌面做实验时，SmolVLA 试了 5 次全部失败，单任务 ACT 试了 2 次也没成功。核心原因在于顺序无所谓会把一对一映射变成一对多。同一张画面里同时出现多包同款或异款零食，小样本下模型不知道该先抓哪一包，只能犹豫摇摆甚至学到无关捷径。

<table style="width:100%;table-layout:fixed;font-size:10pt;text-align:center;"><thead><tr><th>反例：9 包混堆自由分拣（5 试 0 中）</th><th>本集起步方案：绿垫单包 ＋ 远端三白盒</th></tr></thead><tbody><tr><td>〔配图：ref-crowded9-failed-top.jpg〕</td><td>〔配图：shot1-sort-mahua-top.jpg〕</td></tr></tbody></table>

图 1　先做主动简化：每次只在绿垫上孤立放 1 包零食，远端固定左、中、右三只白盒，保证同一张画面配同一句指令时目标唯一。

硬件上顺手做一处低成本增摩改造：先在从臂夹爪内侧粘一层海绵，再在外面套上硅胶防滑指套（见图 2）。软塑料零食袋表面光滑，改装后摩擦力更足，不容易抓滑。

〔配图：gripper-antislip-mod.jpg〕

图 2　SO-101 从臂夹爪防滑改造实拍。机械端只要抓得稳就行，闭爪后停顿约 0.45 秒压实再抬臂。

底层 VLA 推荐统一用三句互不相同的短英文指令，包含句末句号。SmolVLM2 和 PaliGemma 预训练时以英文语料为主，短英文只占 10 到 11 个词元，同等意思的中文会被切得更碎。如果感兴趣，股东也可以单独测一套中文指令对比并在群里分享。训练与后续部署必须一字不差地沿用下面三句，三种零食各录 40 条（前 32 条训练，重摆桌面后录 8 条开发），分别存进独立子目录：

| 货盒与零食（捏点） | 锁定英文指令（含句末句号） | 数据集 ID 与本地目录 |
|---|---|---|
| 左盒 · 夏威夷果仁酥（棕袋，居中捏实） | Put the brown macadamia snack into the left box. | local/sort_guoren；datasets/vla/snack_sorting/sort_guoren |
| 中盒 · 南瓜仁酥（绿袋，居中捏实） | Put the pumpkin seed crisp into the middle box. | local/sort_nangua；datasets/vla/snack_sorting/sort_nangua |
| 右盒 · 小麻花（黄袋，捏透明袋边避开黄封口） | Put the yellow twist snack into the right box. | local/sort_mahua；datasets/vla/snack_sorting/sort_mahua |

每一条合格示范都按同一套四步边界走完：

1. **起点**：空夹爪收在折回收拢的 Rest 姿态，机械臂和人手不挡住绿垫与三只白盒。开录提示出现后迅速离开 Rest，把开场发呆压在 8 帧以内。
2. **抓取并抬起**：在绿垫上抓稳零食，闭爪停顿约 0.45 秒压实。接着稳妥抬高越过盒壁，不蹭翻盒子。
3. **投入对应白盒**：零食完整落进左、中或右盒，张开夹爪彻底脱离包装。
4. **空爪回 Rest**：空夹爪回到 Rest 停稳 0.5 到 1 秒，再按右方向键结束本条。

录这 120 条时盯住三条现场手法。第一，在绿垫按左上、右上、中心、左下、右下五个点位均匀轮换，每次轻转约 ±30°，不要总摆在正中央同一个姿势。第二，每 40 条里自然混入 6 到 8 条轻偏 2 到 3 cm 再靠腕摄微调对正的纠偏示范。第三，严格执行单值逆时针翻腕，避免小样本下同一种摆位正拧和反拧各占一半导致夹爪悬空发抖。

如果股东想自己设计第一个桌面 VLA 任务，遵循单目标无遮挡、落点固定、单步闭环且不同语言指令对应不同物体或落点的原则即可。下面几个方向最容易跑通：

| 新手推荐任务 | 桌台与物体设置 | 示例英文指令 | 练习重点 |
|---|---|---|---|
| 颜色积木分盒 | 抓取区放 1 块红或蓝积木，固定左右两只盒 | Put the red block into the left box. / Put the blue block into the right box. | 颜色辨物、语言路由与刚体抓放 |
| 桌面小物归位 | 放 1 件形状差异明显的日常小物（海绵、瓶盖），设 2 到 3 个托盘区 | Place the sponge on the right tray. / Place the bottle cap on the left tray. | 多形状辨物与不同夹爪开合度 |
| 指定区域推物 | 桌面放 1 个滑块或小盒，划定左中右目标区 | Push the cube to the left zone. / Push the cube to the right zone. | 非抓取推动，绕开软袋打滑难点 |

#### 第二步：环境激活、串口核对与双摄工位准备指南

本集命令都在第一季开源代码仓 `Lets-Build-Robots-S1-SO101` 根目录执行，仓库网址见本资料开头的链接表。Linux 用 Bash，macOS 用 zsh，Windows 必须使用 PowerShell 7.3 或更新版本，相机 JSON 参数才不会被终端转义坏。

如果本机还没有在仓库根目录建过 `.venv`，先安装 `uv` 并运行对应系统的首次建环境命令。本机已经建好 `.venv` 的股东跳过下面三框，直接做环境核验。

**Linux · Ubuntu 24.04 · Bash**

```bash
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements/linux-py312.txt
source .venv/bin/activate
```

**macOS · zsh**

```bash
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements/course.txt
source .venv/bin/activate
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
uv venv --python 3.12 .venv
uv pip install --python .venv\Scripts\python.exe -r requirements/course.txt
.\.venv\Scripts\Activate.ps1
```

进入仓库根目录并激活 `.venv` 后，先核对 Python 解释器路径、LeRobot 版本号与四条 CLI 命令是否就位：

**Linux / macOS · Bash / zsh**

```bash
source .venv/bin/activate
python -c "import sys; from importlib.metadata import version; print(sys.executable); print(version('lerobot')); assert version('lerobot') == '0.6.1'" && command -v lerobot-record lerobot-dataset-viz lerobot-replay lerobot-edit-dataset
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
.\.venv\Scripts\Activate.ps1
python -c "import sys; from importlib.metadata import version; print(sys.executable); print(version('lerobot')); assert version('lerobot') == '0.6.1'"; if ($LASTEXITCODE -ne 0) { throw "Use LeRobot 0.6.1" }; Get-Command lerobot-record,lerobot-dataset-viz,lerobot-replay,lerobot-edit-dataset -ErrorAction Stop
```

判据：终端打印的解释器位于本仓 `.venv` 内，版本号为 0.6.1，且 `lerobot-record`、`lerobot-dataset-viz`、`lerobot-replay`、`lerobot-edit-dataset` 全部解析出路径。

接着分别识别两块控制板的 USB 串口。每次只接一块板子按提示拔插，分清哪一块是 Leader 主臂、哪一块是 Follower 从臂。Linux 优先记录 `/dev/serial/by-id/` 路径，防止重插后串口号互换。macOS 在插拔前后各列一次设备对照。

**Linux · Ubuntu 24.04 · Bash**

```bash
lerobot-find-port
```

**macOS · zsh**

```bash
python -m serial.tools.list_ports usb -v
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
lerobot-find-port
```

把两臂放稳，将下面命令里的占位符替换成本机实际串口与已有校准文件 ID，运行只读寄存器自检。校准目录默认沿用 `calibration/leader` 与 `calibration/follower`：

**Linux / macOS · Bash / zsh**

```bash
.venv/bin/python Teleop/so101_teleop_log.py registers \
  --leader-port "<LEADER_PORT>" \
  --follower-port "<FOLLOWER_PORT>" \
  --leader-calibration "calibration/leader/<LEADER_ID>.json" \
  --follower-calibration "calibration/follower/<FOLLOWER_ID>.json"
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
.\.venv\Scripts\python.exe Teleop/so101_teleop_log.py registers --leader-port "<LEADER_PORT>" --follower-port "<FOLLOWER_PORT>" --leader-calibration "calibration/leader/<LEADER_ID>.json" --follower-calibration "calibration/follower/<FOLLOWER_ID>.json"
```

判据：终端输出 `RESULT: READY`。若提示串口对调或校准不一致，先排查修复再往下走，不要直接覆盖原有校准文件。

接下来配置 top（0°）与 wrist（180°）两路相机。先运行官方扫描命令（三个系统相同），打开 outputs/ep17-camera-scan 中的静帧确认设备号、640 × 480 分辨率与 30 FPS。如果 Linux 上两台同型号相机共用同一 by-id，改用各自的 `/dev/v4l/by-path/` 路径写入 `cameras.json`：

```bash
lerobot-find-cameras opencv --output-dir outputs/ep17-camera-scan
```

写好 `cameras.json` 后运行静帧与实时画面预览，确认满 30 FPS 且两路画面没有接反。**核对完一定关掉预览窗口**，把两路相机释放给后面的录制程序：

**Linux / macOS · Bash / zsh**

```bash
.venv/bin/python Cameras/so101_camera_check.py preview --cameras cameras.json --snapshot outputs/vla-camera-views.jpg
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
.\.venv\Scripts\python.exe Cameras/so101_camera_check.py preview --cameras cameras.json --snapshot outputs/vla-camera-views.jpg
```

对照图 3 微调相机支架。顶视画面务必让整张绿垫和三只白盒落在距离四周边缘至少 6%（上下 30 像素、左右 40 像素）的红框内。因为后续训练 GR00T N1.7 时会把画面缩放到 256 × 256 再中心裁成 230 × 230，贴边摆放会把盒壁切掉。腕视画面看清两侧指尖与防滑贴，折回时指尖正下方留出 2 到 3 cm 空隙。支架动过之后重新保存 `cameras.json`。

<table style="width:100%;table-layout:fixed;font-size:10pt;text-align:center;"><thead><tr><th>顶视相机 top（0°）与 6% 安全红框</th><th>腕部相机 wrist（180°）与指尖空隙</th></tr></thead><tbody><tr><td>〔配图：top-annotated-zh.svg〕</td><td>〔配图：wrist-annotated-zh.svg〕</td></tr></tbody></table>

图 3　双摄机位参考。画框角落的不相关杂物保持不动，关掉直射反光灯防止白盒过曝。

最后用手把双臂摆回折回收拢、靠自身结构支撑的官方 Rest 姿态，不要和校准时各关节行程中点的 Middle 姿态弄混。低速空手遥操作走一遍绿垫五点抓位和三只白盒的投放高点，确认全程不撞限位、单条能在 8 到 14 秒内顺畅回到 Rest，且目标录制目录尚未存在，就可以正式开录。

#### 第三步：lerobot-record 正式采集与中途续录指南

正式采集建议分节奏推进，不要一次盲录几十条才检查。下面先用小麻花演示完整命令。如果股东希望快速生成适配本机串口和目录的命令，可以把这一节连同本机端口交给第六章配置的 AI 助手或偃师傅插件，说明正在做 EP18 即可对照执行。

| 采集阶段 | resume 参数 | num_episodes 参数 | 目的 |
|---|---|---|---|
| 首品先试录 5 条 | false | 5 | 离线检查 30 FPS、曝光、安全边距和翻腕方向 |
| 同目录续录补满 | true | 还差条数（如 35） | 补至 32 条后彻底重摆桌面录最后 8 条，记下 dev_start |
| 换录下一种零食 | false | 40（或先 5 后 35） | 替换下表 3 个字段，存进各自独立目录 |

先替换所有尖括号占位符。三种零食共用同一套 `cameras.json` 和校准目录，开启角度单位（`use_degrees=true`），单条上限 30 秒、复位 15 秒、帧率 30 FPS、关闭实时 Rerun 显示：

**Linux / macOS · Bash / zsh**

```bash
lerobot-record \
  --robot.type=so101_follower \
  --robot.port="<FOLLOWER_PORT>" \
  --robot.id="<FOLLOWER_ID>" \
  --robot.calibration_dir="calibration/follower" \
  --robot.use_degrees=true \
  --robot.cameras="$(cat 'cameras.json')" \
  --teleop.type=so101_leader \
  --teleop.port="<LEADER_PORT>" \
  --teleop.id="<LEADER_ID>" \
  --teleop.calibration_dir="calibration/leader" \
  --teleop.use_degrees=true \
  --dataset.repo_id="local/sort_mahua" \
  --dataset.root="datasets/vla/snack_sorting/sort_mahua" \
  --dataset.single_task="Put the yellow twist snack into the right box." \
  --dataset.fps=30 \
  --dataset.num_episodes=5 \
  --dataset.episode_time_s=30 \
  --dataset.reset_time_s=15 \
  --dataset.no_stamp=true \
  --dataset.push_to_hub=false \
  --display_data=false \
  --resume=false
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
if ($PSVersionTable.PSVersion -lt [version]'7.3') { throw 'Use PowerShell 7.3 or later.' }; $PSNativeCommandArgumentPassing = 'Standard'; $cameras = (Get-Content -LiteralPath 'cameras.json' -ErrorAction Stop) -join ' '; lerobot-record --robot.type=so101_follower --robot.port="<FOLLOWER_PORT>" --robot.id="<FOLLOWER_ID>" --robot.calibration_dir="calibration/follower" --robot.use_degrees=true --robot.cameras="$cameras" --teleop.type=so101_leader --teleop.port="<LEADER_PORT>" --teleop.id="<LEADER_ID>" --teleop.calibration_dir="calibration/leader" --teleop.use_degrees=true --dataset.repo_id="local/sort_mahua" --dataset.root="datasets/vla/snack_sorting/sort_mahua" --dataset.single_task="Put the yellow twist snack into the right box." --dataset.fps=30 --dataset.num_episodes=5 --dataset.episode_time_s=30 --dataset.reset_time_s=15 --dataset.no_stamp=true --dataset.push_to_hub=false --display_data=false --resume=false
```

Linux 与 macOS 的反斜杠后直接换行不加空格，Windows 整段作为 1 次提交执行。Linux 已按课程环境验证，macOS 与 Windows 命令依据课程仓脚本整理，尚未在对应真机实测。

换录另外两种零食时，只替换上面命令里的这 3 个字段，其余参数保持不变：

| 零食与数据集 ID | 本地目录（dataset.root） | 英文指令（dataset.single_task） |
|---|---|---|
| 南瓜仁酥 · local/sort_nangua | datasets/vla/snack_sorting/sort_nangua | Put the pumpkin seed crisp into the middle box. |
| 夏威夷果仁酥 · local/sort_guoren | datasets/vla/snack_sorting/sort_guoren | Put the brown macadamia snack into the left box. |

中途需要休息或以后评测完定向补录 5 到 15 条时，先把当前这一条录回 Rest，看到终端显示 `Reset the environment` 再按 `q` 或 `Esc` 正常退出。单条结束仍按右方向键，放弃重录按左方向键，按键机制沿用 EP12。下次恢复前先查目录已存条数，把同一条命令里的 `--resume=false` 改为 `--resume=true`，再把 `--dataset.num_episodes` 改成这次要追加的条数就能接着往原目录录。每种零食录到还剩最后 8 条时，趁复位间隙彻底重摆桌面继续录，记下终端首次打印的 `Recording episode N` 作为 `dev_start`。下一集清洗会按这个编号整条切出独立开发集；若在开发段中途暂停，续录时沿用原来记下的 `dev_start`。

#### 第四步：离线回看与条数核对指南

录完一批数据后，先支稳双臂并断电，再在电脑上用 `lerobot-dataset-viz` 离线抽看已保存的回合。开启离线环境变量可以避免尝试联网拉取元数据，编号 `--episode-index` 从 0 开始（满 40 条对应 0 到 39）：

**Linux / macOS · Bash / zsh**

```bash
(export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1;
lerobot-dataset-viz \
  --repo-id "local/sort_mahua" \
  --root "datasets/vla/snack_sorting/sort_mahua" \
  --episode-index 0 \
  --num-workers 0
)
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
& { $oldHub = $env:HF_HUB_OFFLINE; $oldData = $env:HF_DATASETS_OFFLINE; try { $env:HF_HUB_OFFLINE = "1"; $env:HF_DATASETS_OFFLINE = "1"; lerobot-dataset-viz --repo-id "local/sort_mahua" --root "datasets/vla/snack_sorting/sort_mahua" --episode-index 0 --num-workers 0 } finally { $env:HF_HUB_OFFLINE = $oldHub; $env:HF_DATASETS_OFFLINE = $oldData } }
```

随时核对当前零食目录已经存了多少条，三个系统使用同一条命令（按需替换为 `sort_nangua` 或 `sort_guoren`）：

```bash
lerobot-edit-dataset --repo_id "local/sort_mahua" --root "datasets/vla/snack_sorting/sort_mahua" --operation.type info
```

回看时重点核对 4 项：开头离开 Rest 有没有长时间发呆、抓取后包装落盒稳不稳、过程中有没有蹭翻盒壁、结束时夹爪是否空手回到 Rest。录制过程中偶尔抓滑或失误不用当场手动删文件，把不合格编号记下来，留到下一集统一清洗剔除就行。

如果想对照按这套流程录完并清洗好的目录结构与画面，我们在 Hugging Face 上公开了 V2 数据集（Apache-2.0）：训练集 yanshi-robotics/so101-snack-sorting-v2-train（96 条）、π₀.₅ 专用分位修补训练集 yanshi-robotics/so101-snack-sorting-v2-train-pi05 和独立开发集 yanshi-robotics/so101-snack-sorting-v2-dev（24 条）。

#### 第五步：lerobot-replay 空夹爪真机诊断回放指南（可选）

`lerobot-replay` 的底层逻辑很直接：不接 Leader 主臂、不读相机、不跑任何模型，只按 30 FPS 把硬盘里录好的动作关节目标原样发给 Follower 从臂，纯开环重演一遍轨迹。它在工程里有三项作用。第一，开训前确认关节顺序、转动方向、`use_degrees=true` 单位和标定零点都对得上。第二，部署失常时用来做控制变量排查：连开环回放都抖或跑偏就先查供电、标定和串口，开环丝滑但模型跑歪再查视觉与数据。第三，实测 30 FPS 下发时串口有没有卡顿，或在同款机械臂之间检验轨迹复现性。

也要守住它的边界：REPLAY 不看画面也不听指令，无法判断模型有没有看懂桌面，也绝不能在摆满零食和白盒的桌上运行。如果上一步离线回看确认画面和动作都正常，可以直接跳过本步，支稳双臂断电，把 120 条原始数据带进下一集离线清洗。需要跑一次真机回放排查时，按下面 4 步在独立诊断目录完成。

先核对独立诊断目录 datasets/raw/handover-v2/rest-diagnostic 尚未存在，与三种零食目录完全隔离：

**Linux / macOS · Bash / zsh**

```bash
.venv/bin/python -c "from pathlib import Path; import sys; p=Path('datasets/raw/handover-v2/rest-diagnostic'); print(p.resolve()); sys.exit('Choose a new diagnostic destination' if p.exists() else 0)"
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
.\.venv\Scripts\python.exe -c "from pathlib import Path; import sys; p=Path('datasets/raw/handover-v2/rest-diagnostic'); print(p.resolve()); sys.exit('Choose a new diagnostic destination' if p.exists() else 0)"
```

清空桌面，用主臂示范 1 条空夹爪从 Rest 出发再回到 Rest 的平滑轨迹：

**Linux / macOS · Bash / zsh**

```bash
lerobot-record \
  --robot.type=so101_follower \
  --robot.port="<FOLLOWER_PORT>" \
  --robot.id="<FOLLOWER_ID>" \
  --robot.calibration_dir="calibration/follower" \
  --robot.use_degrees=true \
  --robot.cameras="$(cat 'cameras.json')" \
  --teleop.type=so101_leader \
  --teleop.port="<LEADER_PORT>" \
  --teleop.id="<LEADER_ID>" \
  --teleop.calibration_dir="calibration/leader" \
  --teleop.use_degrees=true \
  --dataset.repo_id="local/handover-v2-rest-diagnostic" \
  --dataset.root="datasets/raw/handover-v2/rest-diagnostic" \
  --dataset.single_task="空夹爪从 Rest 出发再回到 Rest。" \
  --dataset.fps=30 \
  --dataset.num_episodes=1 \
  --dataset.episode_time_s=60 \
  --dataset.reset_time_s=60 \
  --dataset.no_stamp=true \
  --dataset.push_to_hub=false \
  --display_data=false \
  --resume=false
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
if ($PSVersionTable.PSVersion -lt [version]'7.3') { throw 'Use PowerShell 7.3 or later.' }; $PSNativeCommandArgumentPassing = 'Standard'; $cameras = (Get-Content -LiteralPath 'cameras.json' -ErrorAction Stop) -join ' '; lerobot-record --robot.type=so101_follower --robot.port="<FOLLOWER_PORT>" --robot.id="<FOLLOWER_ID>" --robot.calibration_dir="calibration/follower" --robot.use_degrees=true --robot.cameras="$cameras" --teleop.type=so101_leader --teleop.port="<LEADER_PORT>" --teleop.id="<LEADER_ID>" --teleop.calibration_dir="calibration/leader" --teleop.use_degrees=true --dataset.repo_id="local/handover-v2-rest-diagnostic" --dataset.root="datasets/raw/handover-v2/rest-diagnostic" --dataset.single_task="空夹爪从 Rest 出发再回到 Rest。" --dataset.fps=30 --dataset.num_episodes=1 --dataset.episode_time_s=60 --dataset.reset_time_s=60 --dataset.no_stamp=true --dataset.push_to_hub=false --display_data=false --resume=false
```

接着用 `lerobot-dataset-viz` 离线打开刚录好的第 0 条诊断数据，确认夹爪全程为空、动作平稳、起止都在 Rest：

**Linux / macOS · Bash / zsh**

```bash
(export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1;
lerobot-dataset-viz \
  --repo-id "local/handover-v2-rest-diagnostic" \
  --root "datasets/raw/handover-v2/rest-diagnostic" \
  --episode-index 0 \
  --num-workers 0
)
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
& { $oldHub = $env:HF_HUB_OFFLINE; $oldData = $env:HF_DATASETS_OFFLINE; try { $env:HF_HUB_OFFLINE = "1"; $env:HF_DATASETS_OFFLINE = "1"; lerobot-dataset-viz --repo-id "local/handover-v2-rest-diagnostic" --root "datasets/raw/handover-v2/rest-diagnostic" --episode-index 0 --num-workers 0 } finally { $env:HF_HUB_OFFLINE = $oldHub; $env:HF_DATASETS_OFFLINE = $oldData } }
```

确认诊断轨迹无误后，只连接 Follower 从臂，再次确认桌面已清空且手边断电开关顺手，运行下面命令执行纯开环回放：

**Linux / macOS · Bash / zsh**

```bash
lerobot-replay \
  --robot.type=so101_follower \
  --robot.port="<FOLLOWER_PORT>" \
  --robot.id="<FOLLOWER_ID>" \
  --robot.calibration_dir="calibration/follower" \
  --robot.use_degrees=true \
  --dataset.repo_id="local/handover-v2-rest-diagnostic" \
  --dataset.root="datasets/raw/handover-v2/rest-diagnostic" \
  --dataset.episode=0 \
  --play_sounds=false
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
lerobot-replay --robot.type=so101_follower --robot.port="<FOLLOWER_PORT>" --robot.id="<FOLLOWER_ID>" --robot.calibration_dir="calibration/follower" --robot.use_degrees=true --dataset.repo_id="local/handover-v2-rest-diagnostic" --dataset.root="datasets/raw/handover-v2/rest-diagnostic" --dataset.episode=0 --play_sounds=false
```

判据：Follower 沿原轨迹平稳完成动作并回到 Rest，无明显抖动或撞限位。回放结束后支稳机械臂并断电，120 条三种零食原始数据保留不动，进入下一集清洗与整理。

### EP19 · 数据清洗与整理

<!-- EP19 操作与命令依据：站仓 03-first-act/vla-data-cleaning.zh.md（content_version 4）、src/lib/ep17-batch-commands.ts、开源仓 VLA/collection/{audit_dataset.py,make_contact_sheet.py,trim_idle_frames.py,handover_v3.py,recompute_global_quantiles.py,relabel_dual_tasks.py} 与公开 V2 训练集 so101-snack-sorting-v2-train-pi05（ep=5 frame=152），2026-12-11。 -->

**主要内容**

这一集全程把机械臂断电，只在电脑 CPU 上离线处理 EP18 录好的 120 条零食分拣原始示范，不连机械臂也不开显卡。我们按两大步推进：第一步先把三支零食各自洗干净（查硬伤删坏条、无损剪裁头尾发呆帧、看分布图定向补录空白区、主动保留 1 到 3 厘米自然纠偏）；第二步再把数据整条切分成 96 条训练集与 24 条开发集，为 π₀.₅ 单独重算真全局分位数，最后直接摊开一条真实 V2 样本核对 6 轴独立尺子与 0 到 255 文本提示词。做完产出两套隔离目录，直接交给 EP20 开训。

**注意事项**

- 原始录件只看不改，绝不在原目录直接覆盖；删改后的新数据、拼图和导出目录全部写进新路径。
- 分清必须删的坏条（漏录空条、抓滑没进盒、放错盒子、人手入画、正反拧腕超过 155° 红线）与不用删的正常工位提醒（白盒少量灯光反光、同向大角度翻腕）。
- 开场静止帧不要全砍成 0 帧，开头保留约 5 帧（0.17 秒）起步前导、结尾保留约 10 帧（0.33 秒）停稳。
- 抓偏 1 到 3 厘米后机械臂自己微调对正并顺利入盒的自然纠偏回合千万别误删，它们能帮模型在真机上救偏。
- 切分训练集和开发集必须按整条回合切，绝不按帧随机打散，防止 30 FPS 相邻帧泄漏导致离线假高分。
- 训 π₀.₅ 必须单独派生真全局分位目录，不要覆盖原生 `sort_train`，否则 SmolVLA、GR00T 与 π₀.₅ 的数据口径会混在一起。

<figure class="vla-figure">
〔配图：ep19-cleaning-framework-overview.zh.svg〕
<figcaption>图 1　EP19 数据清洗与整理总览：先 4 步把单条轨迹洗干净，再 2 步切分并适配三款 VLA 模型。</figcaption>
</figure>

#### 第一步（1.1）：检查硬伤与删掉坏条指南

本集命令都在第一季开源代码仓 `Lets-Build-Robots-S1-SO101` 根目录执行，仓库网址见本资料开头的链接表。筛坏条分两遍：先跑纯 CPU 体检脚本 `audit_dataset.py` 抓掉帧、缺字段、漏录空条和正反拧腕，再跑 `make_contact_sheet.py` 把每条示范的开头、抓取和结尾拼成缩略图，肉眼 5 秒揪出抓滑、放错盒和人手入画。其他机械臂或桌面任务可加 `--protocol generic` 复用。下面以小麻花目录为例（南瓜仁酥和果仁酥替换为 `sort_nangua` / `sort_guoren`）：

**Linux / macOS · Bash / zsh**

```bash
.venv/bin/python VLA/collection/audit_dataset.py --root datasets/vla/snack_sorting/sort_mahua --protocol snack-sorting-v1
.venv/bin/python VLA/collection/make_contact_sheet.py --root datasets/vla/snack_sorting/sort_mahua --out-dir outputs/review_mahua
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
.\.venv\Scripts\python.exe VLA/collection/audit_dataset.py --root datasets/vla/snack_sorting/sort_mahua --protocol snack-sorting-v1
.\.venv\Scripts\python.exe VLA/collection/make_contact_sheet.py --root datasets/vla/snack_sorting/sort_mahua --out-dir outputs/review_mahua
```

下面是一次 20 条小麻花的结尾拼图：除了原本漏录的 `ep0`，拼图一眼揪出了原本漏看的 `ep13`（第 3 到 5 秒抓滑推偏，第 8 秒人手伸进画面补救）。

<figure class="vla-figure">
〔配图：review-sort-mahua-bad-catch.jpg〕
<figcaption>图 2　终态复核拼图：红框直接定位漏录空条 ep0 与抓滑、人手入画的坏条 ep13。</figcaption>
</figure>

发现坏条后，用 `lerobot-edit-dataset` 把坏条整条剔除并写入新目录（原目录只读留档）。下面这条命令把 `ep0` 和 `ep13` 删掉并导出到 `sort_mahua_clean`：

**Linux / macOS · Bash / zsh**

```bash
lerobot-edit-dataset \
  --repo_id=local/sort_mahua \
  --root=datasets/vla/snack_sorting/sort_mahua \
  --new_repo_id=local/sort_mahua \
  --new_root=datasets/vla/snack_sorting/sort_mahua_clean \
  --operation.type=delete_episodes \
  --operation.episode_indices="[0,13]" \
  --push_to_hub=false
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
lerobot-edit-dataset --repo_id=local/sort_mahua --root=datasets/vla/snack_sorting/sort_mahua --new_repo_id=local/sort_mahua --new_root=datasets/vla/snack_sorting/sort_mahua_clean --operation.type=delete_episodes --operation.episode_indices="[0,13]" --push_to_hub=false
```

删完坏条、回 EP18 用 `--resume=true` 续录补齐后，再跑一遍拼图复核。看到新补的 12 条全部稳稳落进对应白盒、绿垫清空且腕摄抓取居中，这一支才算过关：

<figure class="vla-figure">
〔配图：review-sort-mahua-clean-verify.jpg〕
<figcaption>图 3　删坏条并续录 12 条后的二次复核拼图：12 进 12，落盒干净、腕摄对中清晰。</figcaption>
</figure>

如果股东习惯用第六章配置好的本地 AI 助手或偃师傅插件代跑只读体检和拼图，可以直接说明数据集目录、要求只读运行 `audit_dataset.py` 与 `make_contact_sheet.py`、先汇报坏条编号等确认后再备份剔除。

#### 第一步（1.2）：无损剪裁头尾发呆帧指南

按完开始录制后，我们通常还要摆零食、握主臂，机械臂隔两三秒才动；回 Rest 待机位后也常多停一两秒才结束。如果每条开头都在 Rest 位置不动待上三四十帧，训练集里会堆满“停在 Rest 就继续不动”的样本，真机一启动就容易原地发呆卡死。在 SO-101 示范缩放研究（`arXiv:2610.37170v1`）里，保留开场发呆帧会让 SmolVLA 有 47% 的回合起步卡死。

静止帧也不能一刀全砍成 0 帧，最好开头留约 **5 帧**（约 0.17 秒）起步前导、收尾留约 **10 帧**（约 0.33 秒）停稳：

- 真机开机时机械臂从静止 Rest 出发，留 5 帧能让模型认得真实起点。
- VLA 一次预测几十帧动作块，开头只留 5 帧，第 6 帧就开始往前伸，不会学成原地不动；结尾留 10 帧让模型学会回位停稳。

运行仓库里的 `trim_idle_frames.py` 一键剪掉头尾发呆帧。它只切 Parquet 数据行并平移视频时间戳，不重新编码原视频，随后在保留帧上重算均值、标准差和分位数。在我们 120 条实录上跑完，三支开场发呆中位数从 34 到 43 帧全部降到 5 帧，共净剪掉 4,338 帧发呆画面，统计漂移为 0：

**Linux / macOS · Bash / zsh**

```bash
.venv/bin/python VLA/collection/trim_idle_frames.py \
  --src-root datasets/vla/snack_sorting/sort_mahua_clean \
  --dst-root outputs/sort_mahua_trimmed \
  --units deg --keep-lead 5 --keep-tail 10
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
.\.venv\Scripts\python.exe VLA/collection/trim_idle_frames.py --src-root datasets/vla/snack_sorting/sort_mahua_clean --dst-root outputs/sort_mahua_trimmed --units deg --keep-lead 5 --keep-tail 10
```

判据：终端输出目标目录已写出、每条保留帧数正常且无重编码报错；对 `sort_nangua` 与 `sort_guoren` 重复同一条命令写入各自独立新目录。

#### 第一步（1.3–1.4）：看分布图定向补录与保留自然纠偏指南

录满 40 条不代表覆盖均匀。把每条示范的零食位置与朝向投回顶摄绿垫，一眼就能揪出盲区。我们当初正是看初版图发现小麻花在中右偏上有一块空白，只回 EP18 续录定向补了 7 条（图 4 中的绿点），三类立刻收齐到 41、39、40 条，不用整批重录：

<figure class="vla-figure">
〔配图：dataset-spatial-coverage.zh.png〕
<figcaption>图 4　120 条实录顶摄空间与朝向覆盖图：绿点为小麻花按图定向补录的 7 条样本。</figcaption>
</figure>

同时对照抓取瞬间的手腕旋转角度分布与发呆帧裁切前后对照图（图 5）：确认没有正反手混拧，且大角度翻腕（大于 +55°）占比从 12% 补到 18%，三支开场发呆中位数全部压到 5 帧。

<figure class="vla-figure">
〔配图：dataset-pose-cleaning.zh.png〕
<figcaption>图 5　左：抓取瞬间手腕旋转角分布；右：无损裁切前后开场发呆帧数对比。</figcaption>
</figure>

筛数据时还有一条容易误伤的原则：**不要把不够丝滑的自然纠偏回合当坏条删掉**。真机运行时夹爪偏 1 到 3 厘米很常见，如果训练集里全是一把抓中的完美示范，真机一偏模型就会懵。界限对照下表：

| 情况 | 怎么处理 | 原因 |
|---|---|---|
| 抓偏 1 到 3 厘米，机械臂自己微调对正并顺利入盒 | **主动保留** | 教模型在真机上自己把偏差拉回来 |
| 抓滑掉出、放错盒子、人手伸进画面、手腕正反拧反 | **整条删除** | 会把错误动作或人手干扰学进模型 |

#### 第二步（2.1）：核对英文指令与整条切分训练开发集指南

三支数据各自洗干净后，进入数据整理。合并前先确认三种零食绑了三句互异的英文指令（见 EP18 锁定表），合并后的总任务数必须恰好是 3。如果手头有早期中文标签录件，可先跑下面命令无损派生英文副本（按需替换 `--branch` 为 `sort_mahua` / `sort_nangua` / `sort_guoren`）：

**Linux / macOS · Bash / zsh**

```bash
.venv/bin/python VLA/collection/relabel_dual_tasks.py --root datasets/vla/snack_sorting/sort_mahua --branch sort_mahua --mode en_explicit --out-root outputs/sort_mahua_en
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
.\.venv\Scripts\python.exe VLA/collection/relabel_dual_tasks.py --root datasets/vla/snack_sorting/sort_mahua --branch sort_mahua --mode en_explicit --out-root outputs/sort_mahua_en
```

接着把 120 条数据分成两份：`sort_train`（96 条 / 28,434 帧）和 `sort_dev`（24 条 / 7,464 帧）。三个容易混淆的概念与切分规矩如下：

- **训练集**（`train`，96 条）：给模型反复学习、更新权重的练习题。
- **开发集**（`dev`，24 条，也叫验证集 `val`）：训练时绝不给模型看的模拟考卷，用来在 EP20 离线算误差、测语言指令是否生效并挑最好检查点。
- **为什么不离线再拆测试集**（`test`）：第一，机器人真正的终考在真机桌面上，离线关节误差测不出真实摩擦和抓滑，所以 EP21 直接用实体 SO-101 跑 36 回合实测当终极 `test`；第二，每类只有 40 条，再抠 8 条当离线测试会让训练集缩到 24 条，空间覆盖变薄。
- **必须整条切分，严禁按帧随机切**：30 FPS 下相邻两帧只隔 33 毫秒，画面和关节角几乎重合。按帧随机洗牌会让相邻帧同时掉进 `train` 和 `dev`，模型死背就能拿假高分。必须把 EP18 尾段清盒重摆后的最后 8 条（`dev_start` 起）整条留作 `dev`。

<figure class="vla-figure">
〔配图：ep19-episode-split-diagram.zh.svg〕
<figcaption>图 6　整条切分防相邻帧泄漏，以及训练集、开发集与真机测试集的分工。</figcaption>
</figure>

下面用 `handover_v3.py` 完成声明、登记切分边界、打印原生切分合并命令与终验。先在三支合并前运行一次设备与单位声明（替换尖括号内本机端口与校准 ID）：

**Linux / macOS · Bash / zsh**

```bash
.venv/bin/python VLA/collection/handover_v3.py declare-settings \
  --protocol snack-sorting-v1 --cameras-file "cameras.json" \
  --follower-port "<FOLLOWER_PORT>" --follower-id "<FOLLOWER_ID>" --follower-calibration "calibration/follower" \
  --leader-port "<LEADER_PORT>" --leader-id "<LEADER_ID>" --leader-calibration "calibration/leader" \
  --use-degrees
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
.\.venv\Scripts\python.exe VLA/collection/handover_v3.py declare-settings --protocol snack-sorting-v1 --cameras-file "cameras.json" --follower-port "<FOLLOWER_PORT>" --follower-id "<FOLLOWER_ID>" --follower-calibration "calibration/follower" --leader-port "<LEADER_PORT>" --leader-id "<LEADER_ID>" --leader-calibration "calibration/leader" --use-degrees
```

接着依次为三支零食登记 `dev_start` 编号（有需排除的坏条时追加 `--exclude 0 13`；若以后定向补录新条，加 `--dev-end N` 防止新条混进开发集），然后打印原生 `lerobot-edit-dataset` 命令并逐条跑完，最后运行 `verify` 核验：

**Linux / macOS · Bash / zsh**

```bash
.venv/bin/python VLA/collection/handover_v3.py select --protocol snack-sorting-v1 --snack sort_mahua --source declared --root "datasets/vla/snack_sorting/sort_mahua" --repo-id "local/sort_mahua" --dev-start 32
.venv/bin/python VLA/collection/handover_v3.py select --protocol snack-sorting-v1 --snack sort_nangua --source declared --root "datasets/vla/snack_sorting/sort_nangua" --repo-id "local/sort_nangua" --dev-start 32
.venv/bin/python VLA/collection/handover_v3.py select --protocol snack-sorting-v1 --snack sort_guoren --source declared --root "datasets/vla/snack_sorting/sort_guoren" --repo-id "local/sort_guoren" --dev-start 32
.venv/bin/python VLA/collection/handover_v3.py plan --protocol snack-sorting-v1 --shell bash
# 按 plan 打印出的原生 lerobot-edit-dataset 切分与合并命令依次跑完后，执行核验：
.venv/bin/python VLA/collection/handover_v3.py verify --protocol snack-sorting-v1
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
.\.venv\Scripts\python.exe VLA/collection/handover_v3.py select --protocol snack-sorting-v1 --snack sort_mahua --source declared --root "datasets/vla/snack_sorting/sort_mahua" --repo-id "local/sort_mahua" --dev-start 32
.\.venv\Scripts\python.exe VLA/collection/handover_v3.py select --protocol snack-sorting-v1 --snack sort_nangua --source declared --root "datasets/vla/snack_sorting/sort_nangua" --repo-id "local/sort_nangua" --dev-start 32
.\.venv\Scripts\python.exe VLA/collection/handover_v3.py select --protocol snack-sorting-v1 --snack sort_guoren --source declared --root "datasets/vla/snack_sorting/sort_guoren" --repo-id "local/sort_guoren" --dev-start 32
.\.venv\Scripts\python.exe VLA/collection/handover_v3.py plan --protocol snack-sorting-v1 --shell powershell
# 按 plan 打印出的原生 lerobot-edit-dataset 切分与合并命令依次跑完后，执行核验：
.\.venv\Scripts\python.exe VLA/collection/handover_v3.py verify --protocol snack-sorting-v1
```

判据：输出目录出现 `datasets/vla/snack_sorting/sort_train`（96 条）与 `datasets/vla/snack_sorting/sort_dev`（24 条），`verify` 核对每类条数和原始编号全部通过。

#### 第二步（2.2）：为 π₀.₅ 单独重算真全局分位数指南

合并导出后，SmolVLA 和 GR00T N1.7 可以直接读 `datasets/vla/snack_sorting/sort_train` 开训。如果要训 π₀.₅，必须多做一步，单独派生分位数修补目录 `datasets/vla/snack_sorting_pi05/sort_train`。

原因出在 π₀.₅（`arXiv:2504.16054`）的关节编码方式。STS3215 舵机转满一圈（360°）对应 0 到 4095 编码器刻度，录数据时 LeRobot 按中点换成度数存进 `observation.state`（夹爪存 0 到 100%）。π₀.₅ 不直接吃原始角度，而是先拿 1% 到 99% 分位数（`q01` 到 `q99`）当尺子把任务真实行程压进 -1 到 +1，再把 -1 到 +1 切成 **0 到 255 共 256 个整数格**，直接拼成文字喂给 PaliGemma 语言模型；模型输出连续动作时，再用同一套 `q01` 和 `q99` 反算回真实度数发给从臂。

<figure class="vla-figure">
〔配图：ep19-pi05-io-dimensions.zh.svg〕
<figcaption>图 7　从舵机一圈到 π₀.₅ 离散提示词的四步转变，以及原生按条平均短尺子造成的越界对照。</figcaption>
</figure>

问题出在 LeRobot 0.6.1 合并分集统计的算法：它对分位数是把每条示范自己的 1% 和 99% 分位数做加权平均。我们的左、中、右三只盒子在桌面拉得很开，按条平均直接把底座转角 `shoulder_pan` 的真实范围 `[-53.2°, +30.9°]` 挤窄成 `[-19.8°, +8.4°]`，导致 **36.39%** 的状态帧和 **34.81%** 的动作帧掉出区间，离散化溢出成非法标记。

用仓库里的 `recompute_global_quantiles.py` 在全部 28,434 帧上重算真全局分位数并隔离导出，越界比例会立刻降回正常的 **2.001%**（上下各留 1% 的理论值）。按顺序跑下面三条命令，任意一步报错都先修好再往下走：

**Linux / macOS · Bash / zsh**

```bash
.venv/bin/python VLA/collection/audit_dataset.py --root datasets/vla/snack_sorting/sort_train --protocol snack-sorting-v1 --target-policy smolvla-and-groot
.venv/bin/python VLA/collection/recompute_global_quantiles.py --in-root datasets/vla/snack_sorting/sort_train --out-root datasets/vla/snack_sorting_pi05/sort_train
.venv/bin/python VLA/collection/audit_dataset.py --root datasets/vla/snack_sorting_pi05/sort_train --protocol snack-sorting-v1 --target-policy pi05
```

**Windows 11 · PowerShell 7.3 或更新版本**

```powershell
.\.venv\Scripts\python.exe VLA/collection/audit_dataset.py --root datasets/vla/snack_sorting/sort_train --protocol snack-sorting-v1 --target-policy smolvla-and-groot
.\.venv\Scripts\python.exe VLA/collection/recompute_global_quantiles.py --in-root datasets/vla/snack_sorting/sort_train --out-root datasets/vla/snack_sorting_pi05/sort_train
.\.venv\Scripts\python.exe VLA/collection/audit_dataset.py --root datasets/vla/snack_sorting_pi05/sort_train --protocol snack-sorting-v1 --target-policy pi05
```

想对照清洗好的公开目录结构与统计文件，可直接查看托管在 Hugging Face（Apache-2.0）上的三份 V2 公开数据集：[`so101-snack-sorting-v2-train`](https://huggingface.co/datasets/yanshi-robotics/so101-snack-sorting-v2-train)、[`so101-snack-sorting-v2-train-pi05`](https://huggingface.co/datasets/yanshi-robotics/so101-snack-sorting-v2-train-pi05) 与 [`so101-snack-sorting-v2-dev`](https://huggingface.co/datasets/yanshi-robotics/so101-snack-sorting-v2-dev)。

#### 第二步（2.3）：看一条真实 π₀.₅ 训练样本

光听原理不够直观，我们直接从公开 V2 训练集 `so101-snack-sorting-v2-train-pi05` 里抽出第 5 条示范（`ep=5`）的第 `152` 帧（`5.07` 秒，全局索引 `1567`，小麻花提到右盒上方准备松爪释放的瞬间），把真实双摄画面和所有数字摊开核对：

<figure class="vla-figure">
〔配图：ep19-pi05-real-sample.zh.svg〕
<figcaption>图 8　真实 V2 训练样本（ep=5 · frame=152）：双摄实拍、6 轴独立尺子、0 到 255 提示词与目标动作。</figcaption>
</figure>

顺着图 8 的真实数字看一遍，四个关键机制就完全串起来了：

- **6 个关节各自一把尺子**：归一化不按舵机 `-180°` 到 `+180°` 出厂一圈算，而是把全部 28,434 帧排序掐掉前后 1% 毛刺，为每个关节单独量出 `[q01, q99]` 尺子。比如 `shoulder_pan` 是 `[-53.23°, +30.90°]`，`shoulder_lift` 是 `[-103.69°, +45.82°]`，`gripper` 是 `[0.82%, 79.79%]`，`state` 与 `action` 各自独立成尺。
- **同一帧怎样拼成提示词**：这一帧底座转角 `-23.87°` 放进自己的尺子里归一化得 `-0.302`，落入 256 格正好是整数 `89`。6 轴算完后直接与英文指令拼成一行提示词送进 PaliGemma（状态段为 `State: 89 191 89 45 79 47;`，完整文本见图 8 上方绿框）。右侧目标 `action` 里，夹爪从 `15.62%` 跳到 `27.46%`（归一化 `-0.347`），对应的就是松爪释放动作。
- **跳过 2.2 会当场溢出**：若未修补继续用原生按条平均短尺子，同一帧里底座 `-23.87°` 和手腕 `+25.49°` 当场掉出下界，提示词直接崩成 `State: -1 208 66 -1 8 68`，两个 `-1` 掉出 0 到 255 合法区间。
- **量好的尺子会跟着模型上真机**：训练完成后，这 6 轴的 `[q01, q99]` 尺子会原样存进模型权重目录（`preprocessor` 的 normalizer 权重负责把真机读数压成 0 到 255，`postprocessor` 的 unnormalizer 权重负责把预测动作反算回真实度数）。这也解释了为什么 1.3 采数时一定要把绿垫四个边角和大角度采全：数据没去过的角落尺子量不到，真机伸过去就容易越界跑偏。

带着原生目录 `sort_train` / `sort_dev` 与 π₀.₅ 专用目录 `snack_sorting_pi05/sort_train`，就可以直接进入 EP20 开始 VLA 模型训练。

### EP20 · VLA模型训练

<!-- EP20 操作与命令依据：站仓 03-first-act/vla-model-training.zh.md（content_version 6）、src/lib/lerobot-platform-commands.ts、开源仓 Lets-Build-Robots-S1-SO101 的 VLA/training/{prepare_smolvla.py,prepare_policy.py,run_smolvla_v2_train.py,run_pi05_v2_train.py} 与 notebooks/ 四份 Colab 模板，2026-12-14。 -->

**主要内容**

这一集全程把机械臂断电，只在显卡或云端算力上微调三款 VLA 模型：SmolVLA、π₀.₅ 与 GR00T N1.7，共用 EP19 洗好的 96 条零食分拣训练集。操作按三大步推进：第一步先把显卡显存门槛和云端四项前置检查核对完，本机直训时顺手跑通 50 步冒烟；第二步敲定冻结范围、改批量时的四项超参数联动与 6 档硬件速配推荐，并配好训练期纯光度增强（彻底关掉空间仿射）；第三步跑通长程训练、断线后 `--resume=true` 原地恢复以及 GitHub、Colab、Hugging Face、Google Drive 四边协同接力。训完存下的多档检查点怎么在 24 条开发集上挑最优档，放到 EP21 第一步一并验收。

**注意事项**

- 选卡优先单张大显存卡，不要拿几张小卡拼，也不要选缺少原生 BF16 的老款 Colab T4 去训 3B 级模型。
- 三种零食（96 条里分别为 32、33、31 条）必须混在同一个训练池里随机抽样一起更新，不要分批顺序微调，防止模型把先学会的零食忘光。
- SmolVLA 和 GR00T 读原生 `datasets/vla/snack_sorting/sort_train`，π₀.₅ 只读 EP19 派生的真全局分位目录 `datasets/vla/snack_sorting_pi05/sort_train`。
- 改了 `--batch_size` 后，步数、学习率、余弦退火长度和保存间隔四项必须一起调；LeRobot 0.6.1 开启预设时会静默盖掉顶层 `--optimizer.lr`，手动改学习率要写 `--policy.optimizer_lr`。
- 光度增强是训练期在线设置，不改硬盘原视频；只留 5 项光度增强并设 `affine.weight=0.0`，通过完整 JSON 传入，不要在命令行传单键字典清空其余 5 项。
- 3B 全参检查点单档带优化器约 35 到 45 GB，必须确认传完 Hugging Face 再滚删本地旧档，本机最多留 2 档，不要直接往挂载 Google Drive 里写几十 GB 权重。

<figure class="vla-figure">
〔配图：ep20-training-framework-overview.zh.svg〕
<figcaption>图 1　EP20 VLA 模型训练三步总览：备好显卡与环境，定好冻结、超参与光度增强，稳跑长训与断点恢复。</figcaption>
</figure>

#### 第一步（1.1–1.2）：GPU 选择、云端核对与 50 步冒烟指南

三款模型都采用视觉语言主干配流匹配或扩散动作头。开卡计费之前，先对照下面三款公开 V2 模型的实测显存和定位选好机器：

| 模型与公开权重 | 显存门槛与实测 | 定位与特点 |
|---|---|---|
| [SmolVLA V2](https://huggingface.co/yanshi-robotics/so101-smolvla-snack-sorting-v2) | 16 GB 本机可训（实测 8.06 GiB）；80 GB 实测 40.41 GiB | 450M 轻量基线，入门起步和部署最省显存 |
| [π₀.₅ V2](https://huggingface.co/yanshi-robotics/so101-pi05-snack-sorting-v2) | 24–48 GB 动作专家；80 GB 全参（实测 53.78 GiB） | 3B 高精度标杆，必须读 EP19 派生的独立全局分位目录 |
| [GR00T N1.7 V2](https://huggingface.co/yanshi-robotics/so101-groot-snack-sorting-v2) | 24–40 GB 扩散头；80 GB 满载（实测 42.10 GiB） | 3B 跨本体基座，自带中心裁剪与双向扩散动作头 |

租 Colab、AutoDL 或启动本机显卡前，先在 CPU 上把下面四件事逐条核完，免得白烧算力：

- **数据目录别指错**：核对总任务数正好是 3，SmolVLA 与 GR00T 读 `sort_train`，π₀.₅ 读 `snack_sorting_pi05/sort_train`。
- **门控仓库提前点同意**：在 Hugging Face 网页同意协议并准备带写权限的 `HF_TOKEN`。π₀.₅ 需同意 `google/paligemma-3b-pt-224`，GR00T 需同时同意 `nvidia/GR00T-N1.7-3B` 和 `nvidia/Cosmos-Reason2-2B`，少点一个第 0 步就会报 403。
- **留够磁盘与私有库配额**：本机或云盘至少留出 120 GB 空余。Hugging Face 免费私有库总上限是 100 GB（我们跑 V2 三款模型时曾撞到 98.6 GB），公开模型尽量放公有库，或者按方案独立建库并及时清旧优化器档。
- **四类文件分目录存放**：只读基座、清洗数据、带优化器状态的中间检查点和纯推理成品分开建目录，不混放。

每次换显卡或改批量，正式拉长训前都要先跑 **50 步冒烟测试**，盯住四条过关标准：显存占用不超过 90%、视频读取不卡顿、训练损失正常下降、第 50 步能完整存盘。

如果准备用第三步的 Colab 模板，环境安装和 50 步冒烟已经内置在模板里，可以直接跳去第二步。手头有 16 GB 以上 Linux CUDA 显卡想先在本机跑通 SmolVLA（macOS / Windows 可直接用 Colab 模板或连远端 Linux），在开源代码仓 `Lets-Build-Robots-S1-SO101` 根目录依次执行下面两段命令（已做过 EP18 环境的机器可跳过 `uv venv` 第一行）：

**Linux CUDA 主机 · 环境准备、下载锁定基座与校验**

```bash
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements/linux-py312.txt
source .venv/bin/activate
python -m pip check
hf download lerobot/smolvla_base --revision 5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6 --local-dir "<MODEL_BASE_PATH>"
hf download HuggingFaceTB/SmolVLM2-500M-Video-Instruct --revision 4cde9d208e19519c36917aa170fffc7e381aa0ad --local-dir "<MODEL_BACKBONE_PATH>"
hf cache verify lerobot/smolvla_base --revision 5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6 --local-dir "<MODEL_BASE_PATH>" --fail-on-missing-files
hf cache verify HuggingFaceTB/SmolVLM2-500M-Video-Instruct --revision 4cde9d208e19519c36917aa170fffc7e381aa0ad --local-dir "<MODEL_BACKBONE_PATH>" --fail-on-missing-files
```

**Linux CUDA 主机 · 生成 50 步冒烟配置并运行短测**

```bash
python VLA/training/prepare_smolvla.py \
  --base "<MODEL_BASE_PATH>" \
  --local-processor-base "<MODEL_BASE_PATH>-ep18-local" \
  --vlm "<MODEL_BACKBONE_PATH>" \
  --repo-id "<MODEL_DATASET>" \
  --root "<MODEL_EXPORT_DIR>/sort_train" \
  --output-dir "<MODEL_OUTPUT_DIR>-smoke" \
  --config "<MODEL_TRAIN_CONFIG>.smoke.json" \
  --steps 50 --batch 32 \
  --recording-config "<MODEL_RECORDING_CONFIG>"

set -o pipefail
mkdir -p "$(dirname -- "<MODEL_OUTPUT_DIR>")"
python VLA/training/run_smolvla_v2_train.py \
  --config_path="<MODEL_TRAIN_CONFIG>.smoke.json" \
  --dataset.repo_id="<MODEL_DATASET>" \
  --dataset.root="<MODEL_EXPORT_DIR>/sort_train" \
  --policy.pretrained_path="<MODEL_BASE_PATH>-ep18-local" \
  --output_dir="<MODEL_OUTPUT_DIR>-smoke" \
  --batch_size=32 --dataset.image_transforms.enable=true \
  --steps=50 --seed=42 --save_freq=50 \
  --wandb.enable=false --resume=false \
  2>&1 | tee -a "<MODEL_OUTPUT_DIR>-smoke.log"
```

自备 Linux 大卡准备 π₀.₅ 或 GR00T N1.7 基座时，在同一 `.venv` 里分别下载锁定版本即可（π₀.₅ 用 `lerobot/pi05_base` 修订 `22c30e5b34f9e7ab738b1b34fc2fc5ecfe2d28f0`，GR00T 用 `nvidia/GR00T-N1.7-3B` 修订 `373d34e2723d928870157d07dc216a19a624b5bb`）。

#### 第二步（2.1–2.2）：冻结设置与超参数联动推荐指南

决定微调时放开哪些层，主要看显存容量和示范条数：

- **只训动作专家（冻结视觉与语言主干）**：锁死视觉编码器和语言模型，只更新右侧动作专家。最省显存（SmolVLA 16 GB 实测 8.06 GiB），样本不到 150 条时能完整保住预训练的视觉理解和听指令能力。
- **全参数微调（80 GB 大卡）**：全部层一起更新，动作轨迹拟合精度最高，但显存翻倍，在 96 条小样本上容易出现画面压过文字指令。80 GB 跑 π₀.₅ 全参时，冻结 3 个闲置词表头可直接省下 **19.6 GiB** 显存。
- **24 到 48 GB 显卡与 LoRA 取舍**：在 LeRobot 0.6.1 里，π₀.₅ 默认 LoRA 容易漏掉关键层导致掉点；24 到 48 GB 显卡训 π₀.₅ 优先开 `--policy.train_expert_only=true` 完整微调约 300M 动作专家，不要直接套默认 LoRA。

衡量一次训练的真实训练量，不能单看 `--steps`，要看 **总样本步 = 批量 × 步数**（除以 V2 训练集 `28,434` 帧即等效轮数）。LeRobot 0.6.1 不支持梯度累积，单卡有效批量等于 `--batch_size`：比如 SmolVLA 在 16 GB 上用 `32 × 40k` 是 `128 万` 样本步（约 45 轮），换 80 GB 拉到 `128 × 25k` 是 `320 万` 样本步（约 112 轮）。只要改了 `--batch_size`，下面四项必须联动调整：

- **步数 `--steps` 按反比调**：批量翻倍时同等预算下步数减半，保住总样本步不缩水也不暴涨。
- **学习率按批量比平方根缩放**：新学习率 = 旧学习率 × `sqrt(新批量 / 旧批量)`。手动改学习率要写 `--policy.optimizer_lr`，不要写顶层 `--optimizer.lr`（开启预设时会被静默覆盖），更稳妥的做法是直接用仓库准备脚本生成配置文件。
- **余弦退火长度锁等于总步数**：把 `--policy.scheduler_decay_steps` 设成和 `--steps` 一致（GR00T 对应 `--policy.max_steps`）。拉长总步数却忘改退火长度，学习率前半程就会跌死在谷底，后半程白烧显卡几乎不更新。
- **保存间隔 `--save_freq` 等距留 8 到 10 档**：按总步数除以 10 均匀存盘，不要赌最后一个检查点最好，留给 EP21 在 24 条开发集上挑最优档。

<figure class="vla-figure">
〔配图：ep20-hyperparam-scaling.zh.svg〕
<figcaption>图 2　改批量时的四项超参数联动、V2 真实 28,434 帧实算对照，以及余弦退火漏改后的曲线翻车。</figcaption>
</figure>

还有两个影响很大的底层开关要盯紧：第一，**坚持 FP32 主权重配 BF16 混精**，绝不用纯 BF16 存可训练权重，防止 AdamW 后期小步幅更新被四舍五入抹成 0（我们在早期 18 条开发集上把 SmolVLA 动作专家切回 FP32 后，首步误差从 `2.41°` 降到 `1.05°`，直降 **56.6%**；含冻结 BF16 模块时也别手滑开 `--use_amp=true`）。第二，**盯住读盘耗时占比**，打开 `--dataset.return_uint8=true` 配好加载线程后，SmolVLA 的视频解码耗时占比从 **57.3%** 压到了 **3.5%**；π₀.₅ 则有 99.7% 时间花在显卡计算上，瓶颈不在读盘。

配参数时直接对照下面这张三款模型硬件速配表（标“估算”的档位尚未在 96 条数据上全量跑过，开训前务必先过 50 步冒烟）：

| 模型 | 显卡与更新范围 | 批量 × 步数与学习率 | 数据与关键注意点 |
|---|---|---|---|
| **SmolVLA** | 16 GB 专家（实测 8.06 GiB） | 32 × 40k，1.0e-4 | 原生集，强制 FP32 专家权重 |
| **SmolVLA** | 80 GB 专家（实测 40.41 GiB） | 128 × 25k，1.4e-4 | 原生集，等距留 10 档选优 |
| **π₀.₅** | 24–48 GB 专家（估算） | 8×60k（1.25e-5）或 16×30k（1.8e-5） | 必读独立分位集，先过冒烟 |
| **π₀.₅** | 80 GB 全参（实测 53.78 GiB） | 32 × 30k，2.5e-5 | 独立分位集，冻 3 闲置词表头省 19.6 GiB |
| **GR00T N1.7** | 24–40 GB 扩散头（估算） | 8×48k（5.0e-5）或 32×25k（1.0e-4） | 原生集，锁定 `max_steps` 等于总步数 |
| **GR00T N1.7** | 80 GB 扩散头（实测 42.10 GiB） | 64 × 25k，1.4e-4 | 原生集，SDPA 配合滚删旧档 |

微调 π₀.₅ 还要多盯四处小坑：用 `--policy.type=pi05` 配 `--policy.pretrained_path=lerobot/pi05_base`（不要用 `--policy.path` 避免相机名冲突）；24–48 GB 显卡优先 `--policy.train_expert_only=true`；固定桌面底座保持 `use_relative_actions=false`，冒烟排障先关 `compile_model`；直接用配套脚本或 Colab 模板，不要手写裸命令绕开 FP32 主权重与尾部掩蔽。如果同时翻看官方 OpenPI 仓库，下面 5 处不能直接照搬进 LeRobot 0.6.1：

| 对比维度 | OpenPI 官方常见做法 | LeRobot 0.6.1 与本集做法 |
|---|---|---|
| **权重格式** | JAX Orbax 格式，不与 PyTorch 互通 | 使用 HF PyTorch 版 `lerobot/pi05_base`，须先过 PaliGemma 门控 |
| **分位统计** | 用专用脚本在全量数据上算真全局分位数 | 原生合并会加权平均，必须先走 EP19 重算真全局分位目录 |
| **权重平滑** | JAX 默认带 0.99 指数滑动平均（EMA） | 未内置 EMA，必须等距留 8 到 10 档检查点在开发集选优 |
| **LoRA 与范围** | 提供专用多层 LoRA 配方 | 默认 LoRA 会漏层掉点，24–48 GB 选动作专家，80 GB 选全参 |
| **精度与衰减** | 默认极小权重衰减，常配纯 BF16 权重 | 权重衰减默认 0.01，必须坚持 FP32 主权重配 BF16 混精防抹零 |

#### 第二步（2.3）：训练期光度增强与关闭空间仿射指南

**光度增强是训练阶段的在线设置**，不是在 EP19 提前改原视频。打开 `--dataset.image_transforms.enable=true` 后，数据加载器（DataLoader）在每一步读图进显卡前实时做随机色彩扰动，硬盘里的原始数据集一个字节都不会变。

三款模型统一只开 **5 项纯光度增强**（亮度、对比度、饱和度、色相、锐度），把**空间仿射彻底关死**（`affine.weight=0.0`）。随机调色温和亮度能扛住早晚灯光漂移，但 `RandomAffine`（默认 `±5°` 旋转与 `±5%` 平移）只挪动图像里的零食袋却不同步改关节角标签，在绿垫上平白造出约 3 厘米手眼错位，模型越训越歪。同时不要在命令行传单键字典去关仿射，那样会把其余 5 项光度增强一起清空；直接用准备脚本生成完整 5 键配置（SmolVLA 生成 40,000 步每 4,000 步存一档；π₀.₅ 与 GR00T 走 `prepare_policy.py`）：

**Linux CUDA 主机 · 生成正式训练配置（含 5 项光度增强与 affine.weight=0.0）**

```bash
# SmolVLA（16 GB 本机示例：bs=32，40,000 步，每 4,000 步存一档）
python VLA/training/prepare_smolvla.py \
  --base "<MODEL_BASE_PATH>" \
  --local-processor-base "<MODEL_BASE_PATH>-ep18-local" \
  --vlm "<MODEL_BACKBONE_PATH>" \
  --repo-id "<MODEL_DATASET>" \
  --root "<MODEL_EXPORT_DIR>/sort_train" \
  --output-dir "<MODEL_OUTPUT_DIR>" \
  --config "<MODEL_TRAIN_CONFIG>" \
  --steps 40000 --save-freq 4000 --batch 32 \
  --recording-config "<MODEL_RECORDING_CONFIG>"

# 自备 Linux 大卡生成 π₀.₅（30k / 每 3k，读独立分位集）配置：
python VLA/training/prepare_policy.py --policy pi05 \
  --base "<MODEL_BASE_PATH>" \
  --base-revision "22c30e5b34f9e7ab738b1b34fc2fc5ecfe2d28f0" \
  --repo-id "<MODEL_DATASET>" \
  --root "<PI05_EXPORT_DIR>/sort_train" \
  --recording-config "<MODEL_RECORDING_CONFIG>" \
  --output-dir "<MODEL_OUTPUT_DIR>" --config "<MODEL_TRAIN_CONFIG>" \
  --steps 30000 --save-freq 3000 --batch 32

# 自备 Linux 大卡生成 GR00T N1.7（25k / 每 2.5k，读原生集）配置：
python VLA/training/prepare_policy.py --policy groot \
  --base "<MODEL_BASE_PATH>" \
  --base-revision "373d34e2723d928870157d07dc216a19a624b5bb" \
  --repo-id "<MODEL_DATASET>" \
  --root "<MODEL_EXPORT_DIR>/sort_train" \
  --recording-config "<MODEL_RECORDING_CONFIG>" \
  --output-dir "<MODEL_OUTPUT_DIR>" --config "<MODEL_TRAIN_CONFIG>" \
  --steps 25000 --save-freq 2500 --batch 64
```

#### 第三步（3.1–3.2）：长程训练、断点恢复与云端算力利用指南

配置落盘后，重点变成怎么把十几个小时的过夜长训稳稳跑完。无论本机还是云端，开工前把下面四件事配齐：

- **断了用 `--resume=true` 接着跑**：停电或断线后不要删原输出目录重来。带 `--resume=true` 指向同一目录的 `checkpoints/last/pretrained_model/train_config.json`，权重、优化器状态、退火进度和步数会原样续上。
- **Colab 过夜把流程收进同一个单元格**：浏览器合盖后 Colab 只会跑完当前正在执行的单元格，不会自动跳下一格。把冒烟、长训、评测和自动释卡写进同一格，并开 `--save_checkpoint_to_hub=true` 把断点自动推到 Hugging Face、进度记进 Google Drive；第二天满 24 小时断线重开点一次 Run all 就能自动接力。
- **传完再滚删本地旧档**：3B 全参单档检查点 35 到 45 GB，存 10 档必爆盘，确认上传成功后再删旧档，本地最多留 2 档。
- **四边解耦、出错自动停机**：脚本放 GitHub，大权重放 Hugging Face，轻量进度和日志放 Google Drive（别直接往网盘写几十 GB 权重）；开好心跳超时与 NaN 检测，训完或算崩自动调 `runtime.unassign()` 释放显卡停计费。

<figure class="vla-figure">
〔配图：cloud-training-architecture.zh.svg〕
<figcaption>图 3　GitHub 源码模板、Colab 串行接力、Hugging Face 断点与 Google Drive 状态机四边协同架构。</figcaption>
</figure>

本机 Linux CUDA 显卡正式开训 SmolVLA 及断线恢复（π₀.₅ 入口为 `python VLA/training/run_pi05_v2_train.py`，GR00T 入口为 `lerobot-train`）：

**Linux CUDA 主机 · 正式开训 SmolVLA 与断线后原地恢复**

```bash
# 1. 正式开训（40,000 步，FP32 动作专家权重）
set -o pipefail
mkdir -p "$(dirname -- "<MODEL_OUTPUT_DIR>")"
python VLA/training/run_smolvla_v2_train.py \
  --config_path="<MODEL_TRAIN_CONFIG>" \
  --dataset.repo_id="<MODEL_DATASET>" \
  --dataset.root="<MODEL_EXPORT_DIR>/sort_train" \
  --policy.pretrained_path="<MODEL_BASE_PATH>-ep18-local" \
  --output_dir="<MODEL_OUTPUT_DIR>" \
  --batch_size=32 --dataset.image_transforms.enable=true \
  --steps=40000 --seed=42 --save_freq=4000 \
  --wandb.enable=false --resume=false \
  2>&1 | tee -a "<MODEL_OUTPUT_DIR>.log"

# 2. 中断后从最新断点原地恢复（保留同一输出目录与日志）
set -o pipefail
python VLA/training/run_smolvla_v2_train.py \
  --config_path="<MODEL_OUTPUT_DIR>/checkpoints/last/pretrained_model/train_config.json" \
  --resume=true 2>&1 | tee -a "<MODEL_OUTPUT_DIR>.log"
```

本机没有大显存卡，或者要训 3B 级的 π₀.₅ 和 GR00T 时，直接打开下面四份开源 Colab 模板（也可选配本地 `colab-mcp` 复用已登录浏览器会话的订阅算力）。开工前只需在 Colab 左侧 Secrets 填好带写权限的 `HF_TOKEN` 并挂载 Google Drive：

| 模板与适用场景 | 一键云端打开（开源代码仓 `notebooks/`） |
|---|---|
| **三模型串行总控（过夜无人值守推荐）** | [vla_sorting_v2_serial_colab.ipynb](https://colab.research.google.com/github/Yanshi-Robotics/Lets-Build-Robots-S1-SO101/blob/main/notebooks/vla_sorting_v2_serial_colab.ipynb) |
| **SmolVLA 单模型（分步交互）** | [smolvla_so101_train_template.ipynb](https://colab.research.google.com/github/Yanshi-Robotics/Lets-Build-Robots-S1-SO101/blob/main/notebooks/smolvla_so101_train_template.ipynb) |
| **π₀.₅ 单模型（分步交互）** | [pi05_so101_colab_template.ipynb](https://colab.research.google.com/github/Yanshi-Robotics/Lets-Build-Robots-S1-SO101/blob/main/notebooks/pi05_so101_colab_template.ipynb) |
| **GR00T N1.7 单模型（分步交互）** | [groot_n17_so101_colab_template.ipynb](https://colab.research.google.com/github/Yanshi-Robotics/Lets-Build-Robots-S1-SO101/blob/main/notebooks/groot_n17_so101_colab_template.ipynb) |

判据：目标步数跑满、8 到 10 档检查点按计划保存并同步至 Hugging Face、云端实例已释放停计费。之后就可以带着多档检查点进入 EP21，在 24 条开发集上挑出最优档再拉纯推理权重上真实 SO-101 机械臂测试。

### EP21 · VLA模型部署与安全监督

<!-- EP21 操作与命令依据：站仓 03-first-act/vla-model-deployment.zh.md（content_version 6）、EP21 成片发布文案与实拍记录、开源仓 Yanshi-Robotics/alice-sorting-factory（v3.0.0）与 Yanshi-Robotics/Lets-Build-Robots-S1-SO101（VLA/evaluation 与 VLA/rollout），2026-12-18。 -->

**主要内容**

上一集训完多档检查点后，这一集分三步把 VLA 模型安全跑上真实 SO-101 机械臂。第一步先在 24 条独立验证集上按三项硬标准挑出首发检查点，不拿最后一档或最低训练损失盲目上臂。第二步在开源控台 [Alice Sorting Factory](https://github.com/Yanshi-Robotics/alice-sorting-factory)（Alice Harness）里拉取纯推理权重、核绿串口与双摄安检、调好动作步长 `n_action_steps`（对比 `n=1` 卡顿与 `n=20` 顺滑运行），并在待机位零掉线热切 SmolVLA、π₀.₅ 与 GR00T N1.7，配合大模型完成自动分拣。第三步立起底层的 System 0（S0）安全监督，实现持位急停不砸臂、碰撞硬锁、拿错物品中途带回绿垫与三段防扫撞回位，同时给出真机跑偏卡顿的四项快查表和轻薄本远端推理入口。

**注意事项**

- 训练损失只能判断训练没算崩，不能用来选检查点，首发权重必须在 24 条未参与训练的验证集上通过三项检查。
- 首次通电时绿垫只摆一包零食，实体断电开关留在手边；串口、双摄、标定和权重全部核绿前不要通电。
- 悬在半空严禁直接断开 `SOFollower` 串口或断电泄力，急停必须先锁住力矩稳在半空。
- 动作步长不要设为 `1`，否则每步重算会把帧率拖垮并引发明显顿挫；日常实机设在 `10` 到 `30` 之间。
- 连续 VLA 没有停机分支，空桌也会继续伸手，停机与盘点判断交由 System 2 大模型把关，不要往训练集里塞空桌帧。
- 本地没有 16 GB 显卡的 Windows 或 macOS 主机，可以改用开源工具 [lerobot-remote-inference](https://github.com/Yanshi-Robotics/lerobot-remote-inference) 连远端 Linux 显卡推理。

<figure class="vla-figure">
〔配图：ep21-deploy-safety-overview.zh.png〕
<figcaption>图 1　EP21 三步部署总览：先在验证集按三项标准选点，再在三摄控台调好步长热切上臂，最后配齐 S0 安全保护。</figcaption>
</figure>

#### 第一步：训练结果验收与离线选点指南

在 96 条小样本上微调，训练损失往往一路往下掉，但后期检查点容易死记训练画面。因此我们把 EP19 独立留出的 24 条验证集拿出来，对每隔几千步存下的检查点逐一跑离线评测，先卡三项基础门槛：

- **验证集误差低于原地静止基线**：六轴预测平均误差必须优于原地不动基线（`7.88°`）。
- **语言转向测试达标**：同一帧画面换喂三条规范英文指令，底座转向幅度至少达到 `3°`，确认模型真在看指令而不是走视觉捷径。
- **分位归一化零越界**：微调 π₀.₅ 时状态分位越界帧数必须为 `0`。

三项门槛都过关后，在达标档位里直接挑验证集 MAE 最低的一档首发上真机。下面对照三款公开 V2 模型的 24 条开发集实测结果（三款模型 45 回合真机盲测后续补录）：

| 模型与公开权重 | 选优步数与体积 | 验证集误差 | 语言转向幅度 | 离线三门禁与真机现状 |
|---|---|---|---|---|
| [SmolVLA V2](https://huggingface.co/yanshi-robotics/so101-smolvla-snack-sorting-v2) | `17,500` · `1.024 GiB` | `4.067°` | `17.002°` | 三项全过；真机已跑通连续 4 包分拣（`27.1–28.3 Hz`） |
| [π₀.₅ V2](https://huggingface.co/yanshi-robotics/so101-pi05-snack-sorting-v2) | `27,000` · `12.983 GiB` | `3.705°` | `2.156°` | 轨迹误差最低、分位零越界，但 96 条全参微调语言幅度未过 `3°` |
| [GR00T N1.7 V2](https://huggingface.co/yanshi-robotics/so101-groot-snack-sorting-v2) | `12,500` · `11.713 GiB` | `5.561°` | `11.926°` | 语言门达标，手腕翻转轴误差高于静止基线（`1.530×`） |

SmolVLA（`17.5k` 步）是唯一三项全过、显存最省（实机约 `2.5 GB`）的一档，离线选它首发上臂；若真机有轻微抖动，再就近回试相邻的 `15k` 或 `20k` 档。

在开源主仓 `Lets-Build-Robots-S1-SO101` 根目录运行离线批量评测（不连机械臂）：

**Linux / macOS · 终端（24 条验证集批量选点）**

```bash
source .venv/bin/activate
python VLA/evaluation/eval_dev_and_probe.py \
  --checkpoints-root outputs/smolvla/checkpoints \
  --dev-root datasets/vla/snack_sorting_v2/sort_dev \
  --out-dir outputs/smolvla/eval
```

**Windows 11 · PowerShell（24 条验证集批量选点）**

```powershell
.\.venv\Scripts\Activate.ps1
python VLA/evaluation/eval_dev_and_probe.py `
  --checkpoints-root outputs/smolvla/checkpoints `
  --dev-root datasets/vla/snack_sorting_v2/sort_dev `
  --out-dir outputs/smolvla/eval
```

判据：评测报告里目标检查点同时标出三门禁通过，且从云端拉回的纯推理包 `config.json` 与 `policy_preprocessor.json` 中没有残留远端绝对路径。

#### 第二步：Alice Harness 实机部署与滚动窗口指南

选好检查点后，我们在独立工程仓 [Alice Sorting Factory](https://github.com/Yanshi-Robotics/alice-sorting-factory)（Alice Harness）里把模型跑上真实机械臂。它把 30 Hz 的 System-1 VLA 推理放进独立子进程 `vla-runtime/.venv`，与前端三摄预览（俯视入模、腕部入模加第三视角观察）和自动录像彻底分开，免去反复手敲长命令行。

<figure class="vla-figure">
〔配图：ep21-alice-harness-deploy.zh.png〕
<figcaption>图 2　Alice Harness 实机部署四步流：按清单拉纯推理权重、入场安检核绿、30 Hz 稳控机械臂并自动存盘复盘。</figcaption>
</figure>

把模型稳跑上真机，按顺序盯紧四件事：

- **按清单拉纯推理权重**：运行 `make pull-policy`（或按 `--policy-id` 拉 π₀.₅ 与 GR00T N1.7），脚本通过 `policies/MANIFEST.json` 自动跳过几十 GB 优化器目录并核对 SHA-256，一次配齐相机映射与英文指令。单张 16 GB 显卡可以顺序运行全部三款模型（桌面实测显存约 SmolVLA `2.5 GB`、π₀.₅ `8.0 GB`、GR00T `8.5 GB`）。
- **安检全绿再手动通电**：在 `config/config.yaml` 填好从臂固定串口（`/dev/serial/by-id/*`）、标定目录与 `TOP` / `WRIST` 双摄路径（含腕摄 180° 校正）。先跑 `make run-naive`（零 WebGL 工程调试台）或 `make start`（3D 分拣车间），默认 `auto_enter_on_pass: false`，串口、双摄、标定和权重全部核绿之前绝不自动上电，由人确认后再点击连接。
- **把滚动窗口 `n_action_steps` 调顺**：VLA 单次推理输出 40 到 50 步动作块。如果设成 `n_action_steps = 1`（每步重算），SmolVLA 单次推理接近 80 ms，帧率会跌到 `11.6 Hz`，机械臂一顿一顿；调到 `20`（控台默认 `30`，首次单包试跑可先设 `10`），执行完窗口步数再采新帧重规划，配合 `fps: 30` 与 `stop_on_rest: true`（抓完回待机位静止 0.6 s 自动收尾），实机可以稳在 `27–30 Hz`。
- **热切模型与跨机推理**：机械臂停在待机位时，可以直接在页面零掉线热切 SmolVLA、π₀.₅ 与 GR00T N1.7，后台自动释放旧显存并加载新权重，不用拔插串口；每次运行的关节遥测、时间线和三摄视频自动落盘。如果手边只有 Windows 轻薄本或 Mac，参考仓库文档改用 [lerobot-remote-inference](https://github.com/Yanshi-Robotics/lerobot-remote-inference) 把推理放到远端 Linux 显卡，本机只传画面和播动作。

在本地 Linux CUDA 主机首次安装并启动 Alice Harness：

**Linux CUDA 主机 · 安装隔离环境、拉权重并启动控台**

```bash
git clone https://github.com/Yanshi-Robotics/alice-sorting-factory.git
cd alice-sorting-factory
make setup
make setup-vla

# 拉取默认 SmolVLA V2 纯推理权重（按需追加 π₀.₅ 与 GR00T）
make pull-policy
python3 scripts/pull_policy.py --policy-id pi05-sort-en3-96ep-v2
python3 scripts/pull_policy.py --policy-id groot-sort-en3-96ep-v2

# 复制硬件配置并填入固定串口与双摄路径后启动
cp config/config.example.yaml config/config.yaml
make run-naive
```

**macOS / Windows · 核对原始无头测试或配置远端 GPU 推理**

```bash
# 本地无 16 GB CUDA 显卡时，先拉取远端推理桥工具，按仓库 README 配置 SSH 隧道
git clone https://github.com/Yanshi-Robotics/lerobot-remote-inference.git
cd lerobot-remote-inference
# 上电前先测端到端网络延迟，确认双摄分辨率 640x480 @ 30 fps 稳定后再连从臂
```

判据：控台三路画面流畅无花屏、入场安检四项全绿、绿垫摆单包零食时机械臂能以 27–30 Hz 平顺抓取入盒，并在回待机位后自动结束。

#### 第三步：System 0 安全监督与真机排障指南

机械臂能抓起零食，不代表可以放心连续干活。连续 VLA 只管输出六个关节角，既没有停机出口，也感知不到快要撞盒或有人伸手进来。接上自动循环之前，必须先立好底层的 System 0（S0）硬安全监督。

<figure class="vla-figure">
〔配图：ep26-safety-state-and-zones.zh.png〕
<figcaption>图 3　System 0 安全监督：桌面分区标注、毫秒级持位急停、碰撞硬锁以及左盒上方中断后带回绿垫放稳实拍。</figcaption>
</figure>

底层安全保护重点守住四道防线：

- **持位急停**：按键盘 `Esc` 或页面急停时，S0 在 `1 ms` 内通过 `SIGUSR1` 让舵机锁在当前角度保持力矩，先把手臂稳在半空，绝不直接断电砸桌。
- **碰撞硬锁**：大臂或肘部被盒沿、线缆卡住且关节追踪滞后超限时，S0 立刻锁死全部关节。此时绝不自动松爪，也不自动回位，等人工排除障碍后再手动复位。
- **分区安全释放**：中断或超时后按机械臂所在区域处置。有人手进入绿垫就原地悬停；停在空绿垫上方才原地松爪；如果正拎着零食停在料盒上方，就闭爪抬高越过盒沿，带回绿垫放稳再松爪。在 12 月 5 日真机实拍中，左盒上方中断响应耗时 `0.04 ms`，全程 `8.55 s` 平稳把果仁酥带回绿垫并回到待机位。
- **三段防扫撞回位与四档灵敏度**：回待机位时先垂直抬高越过白盒高度再收拢，避免横扫桌面；界面提供 `relaxed`、`balanced`、`strict`、`paranoid` 四档监督灵敏度（日常选 `balanced`），实体断电开关依然放在手边。

上电前先跑一遍纯 CPU 离线测试，验证状态机与急停逻辑（不打开串口、不驱动电机）：

**Linux / macOS / Windows · 纯 CPU 离线验证安全状态机**

```bash
# 在 alice-sorting-factory 根目录运行全栈 CPU 测试（161 项离线用例）
make test

# 在 Lets-Build-Robots-S1-SO101 根目录单独验证 System 0 状态机与模拟回退
python -m unittest VLA/rollout/test_safe_episode_runner.py -v
python -m VLA.rollout.safe_episode_runner --mock --contract VLA/rollout/sorting_policy_contract.example.json
```

真机跑起来不对劲时，先回看控台自动存盘的三摄录像和时间线日志，按下面四条定位，不要盲目重训：

| 常见现象 | 先查什么 | 怎么修 |
|---|---|---|
| 空桌照样抓空气 | 放回零食左右挪动，能追着抓说明视觉正常，死抓固定点才是视觉盲 | 视觉正常是因为连续 VLA 没有停机分支，交给 System 2 拦截；视觉盲就查 `config.yaml` 双摄路径是否接反 |
| 无视指令全扔一盒 | 核对 `MANIFEST.json` 的英文指令原文和句末句号 | 补齐三条互异英文指令；若是 π₀.₅ 小样本全参走捷径，直接在待机位热切回 SmolVLA |
| 半路一顿一顿卡住 | 查 `config.yaml` 的 `n_action_steps` 和单次推理耗时 | 把滚动窗口设在 `10` 到 `30`（不要设为 `1`）；如跑原始 LeRobot 命令，关掉 `--display_data` 的 Rerun 弹窗 |
| 抓偏 1–3 cm 或开场发呆 | 查腕摄 180° 校正、训练增强和头尾静止帧 | 核对 `wrist_rotate_180`；抓偏多半是训练误开空间仿射或未留边距，发呆回 EP19 剪净头尾静止帧 |

到这里，三款 VLA 模型已经在统一控台上跑通了选点、热切部署和 S0 硬安全闭环。从实机对比也能看清当前务实路线：用轻量小 VLA 承担 30 Hz 灵巧操作，把场景盘点、任务拆解与异常处理交给高阶视觉语言大脑。下一集 EP22 接上全双工语音和 3D 数字人 Alice，EP23 再把从 VLA 到 WAM 的底层演进逻辑完整拆开。

### EP22 · 语音数字人与全双工系统

说话时，机械臂还在执行上一个动作。如果语音、视觉和控制共用一条等待队列，人开口打断时，系统可能还在等上一轮推理结束。先把三件事拆开看。

- **对话**。语音前端负责听、说、打断和转交请求。先用离线执行器确认说话中途能够打断，再检查取消请求有没有传到后台。
- **决策**。后台视觉语言模型根据当前画面判断桌上有哪些零食，把任务交给执行层。模型返回结果时，核对任务是否已取消。不要让过期结果重新驱动机械臂。
- **执行**。动作策略仍使用已验证的权重和相机布局。语音停播和机械臂停止是两个独立结果，分别检查控制状态和停止记录。数字人只呈现对话状态。

[查看全双工架构图和联调步骤](https://yanshizaowu.com/open-projects/lets-build-robots-part1/season1-so101/guide/voice-controlled-so101-handover)

### EP23 · VLA 结束后，风起云涌的时代

把原来放右盒的小麻花改放左盒，保持桌面、包装和相机位置不变。比较前后两次任务时，先看上层有没有改变目标，再看执行层有没有改变抓放路径。即使原任务连续成功，也不能据此判断模型理解了新的分拣规则。

- **改变任务分配**。对照画面、口令和目标盒，检查视觉语言模型给出的目标是否正确。
- **改变动作生成方式**。保留相同的目标和输入，比较已有策略与可单独调用的抓取、搬运、松爪技能。把抓错物体和放错位置分开记录。
- **补充执行反馈**。对照命令与实际关节反馈。夹爪闭合后，物体是否还在夹爪中，需要结合画面确认。反馈不足时，应先查清失败发生在哪一步。

这些方向需要分别验证。[查看技术路线图](https://yanshizaowu.com/open-projects/lets-build-robots-part1/season1-so101/guide/vla-and-wam)

## Reference. 零食分拣工程速查

### 8.1 从 VLA 到 WAM：具身智能的过去和未来与三层架构蓝图（EP23）

在模块 3 的 ACT 实践中，一套权重只绑定一个固定动作（把单种零食放进固定盒子），换任务就需要重新采数和训练。模块 4 升级为**多品零食分拣**：桌面绿垫上会出现三种不同包装零食（棕袋果仁酥、绿袋南瓜仁酥、黄袋小麻花），远端固定摆放左、中、右三只白色货盒，机械臂必须听懂指令，把指定零食送进对应货盒。

要在单张 16 GB 消费级显卡和入门双臂 SO-101 上稳定跑通，模块 4 采用**三层具身架构（System 2 / System 1 / System 0）**：

- **System 2 大脑（0.2–5 Hz）**：由视觉语言模型（VLM）负责双摄盘点、语义理解和多步任务编排，把复杂口语需求拆成按序执行的单包分拣指令，并在每步前后复核结果。
- **System 1 小脑（30 Hz）**：用 **1 个统一 VLA 策略**取代多套单任务 ACT，吃进顶部俯视加腕部双摄画面、6 维关节角和 1 句规范英文原子指令，直接输出连续抓放动作块。
- **System 0 脊髓（确定性硬保护）**：不依赖神经网络推理，在共享串口句柄下负责毫秒级急停锁位（保持力矩不断电不砸臂）、碰撞硬锁与三段式防扫撞安全撤退。

<figure class="vla-figure">
〔配图：workstation-dual-cam.zh.webp〕
<figcaption>图 8-1　SO-101 双视角分拣工作台：俯视相机看清绿垫五点位与远端三盒，腕部相机盯紧夹爪对准与捏合。</figcaption>
</figure>

<figure class="vla-figure">
〔配图：architecture.zh.svg〕
<figcaption>图 8-2　三层具身架构分工：System 2 派发 3 选 1 规范英文原子指令，System 1 统一 VLA 执行 30 Hz 抓放，System 0 兜底物理安全。</figcaption>
</figure>

#### 三款主流开源 VLA 模型 V2 同台对照

EP20 统一使用 96 条清洗训练示范（`so101-snack-sorting-v2-train` / `train-pi05`）和 24 条分层独立开发集（`so101-snack-sorting-v2-dev`），在 LeRobot 0.6.1 下同台训练三款代表 VLA。离线开发集横评与 16 GB 显卡能力如下：

| 对比维度 | SmolVLA V2 | π₀.₅ V2 Full-FT | GR00T N1.7 V2 |
|---|---|---|---|
| 精确基座 ID（LeRobot 0.6.1） | `lerobot/smolvla_base` | `lerobot/pi05_base` | `nvidia/GR00T-N1.7-3B` |
| 参数规模与结构 | ~450M（冻结 SmolVLM2 视觉主干，训约 100M FP32 动作专家） | 2.83B（PaliGemma SigLIP 骨干加双向流匹配动作专家，全参微调） | ~3B（Cosmos-Reason2-2B 骨干加扩散流匹配头与跨本体投影） |
| 观测步与视觉压缩 | `n_obs_steps=1`，单图压缩至 48 视觉 token，轻量高速 | `n_obs_steps=1`，192 视觉格保留更多细节，运动学精度最高 | `n_obs_steps=1`，含 `230/256` 中心裁剪，需留足视野边距 |
| 块注意力与 RTC 边界 | 因果块注意力；LeRobot 0.6.1 暂不支持推理期 ΠGDM RTC | 双向块注意力，原生支持推理期 ΠGDM RTC 引导 | 双向扩散流匹配；开启 `use_flash_attention=false` 走原生 SDPA |
| V2 纯推理权重体积 | `1.024 GiB`（`step 17,500`） | `12.983 GiB`（`step 27,000`） | `11.713 GiB`（`step 12,500`） |
| 24 条开发集三门禁结果 | `h15_arm5 4.067°`、`pan_spread 17.002°`，三门禁全过 | `h15_arm5 3.705°`、`OOD 0`，语言门 `2.156°` 未过 | `h15_arm5 5.561°`、`pan_spread 11.926°`，腕翻静置门 `1.530×` 超限 |
| 16 GB 本机能力 | 可本地训练与推理（约 2.5 GB 显存） | 仅 BF16 推理（约 8.0 GB）；训练需云端大显存 | 仅 BF16 推理（约 8.5 GB）；训练需云端大显存 |

#### EP23 思想主线：从 VLA 到 WAM——具身智能的过去和未来

EP23 站在亲手训过、部署过、接过语音数字人的台阶上，沿「表征学习 → VLA → WAM → 前沿 VLM 与具身 AGI」四步打通底层逻辑，为后续模块做好范式交接：

1. **表征学习与物理 AI 的四堵墙**：深度学习的本质是学出压缩世界的表征 `z = f(x)`；语言是人类预压缩好的低熵离散符号，纯文本 LLM 走进物理世界会撞上四堵硬墙——感官带宽与有损压缩墙（4 岁儿童约 `10^14` 字节视觉流）、叙述性知识与操作性知识断层（连续控制误差逐帧放大）、静态相关性与因果干预缺口，以及 30–1000 Hz 物理不可逆墙。
2. **VLA 思路与动作原生演进**：从第一代离散自回归（RT-1、RT-2、OpenVLA）、第二代连续流匹配专家（π₀、SmolVLA）、第三代双系统与经验强化学习（Helix、GR00T N1.7、π₀.₅、π*₀.₆ RECAP），走到第四代动作原生（Action-Native）双路径——预训练级三专家融合动作/视频/价值的闭源 π₁（官方披露程序化时程近 7 分钟），以及基于 `Qwen3.5-9B` 单自回归流叠加 NVFP4 与 `DFlash2` 的开源 9B `Ora`。结合 SO-101 实证，小数据微调下的 VLA 仍有无停机出口、定位与开关耦合、流形锁死与单帧健忘等边界。
3. **WAM 思路与世界演化建模**：直接 VLA 建模 `p(a | o, l)` 吃不下海量无动作人类视频，也无法在动手前推演后果。WAM 沿 Dreamer、UniSim、Cosmos 走到 GR00T 2、Fast-WAM、SANA-Robot（像素视频潜空间）与 V-JEPA 2、VLA-JEPA（免像素抽象潜空间），联合预测未来观测与动作 `p(o_{t+1:t+H}, a_{t:t+H} | o_t, l)`。工程上守住两条红线：预测视频好看绝不等于机械臂抓取稳定，且大型编码器（如 UMT5-XXL 约 11.35 GB）会隐形吃掉显存；完整三阶 WAM 实战交棒第二季 XLeRobot 模块 7。
4. **前沿 VLM 跃迁、双时钟 AGI 与三层终局**：2026 年末前沿 VLM 凭原生 3D 空间接地、全双工实时流（~5 Hz）与 RUA 三支柱（外围薄壳、仿真可验证 RL 与离线 ADC 数据飞轮）强势反攻，在 LIBERO-Enhance L3 强规则压测中拿下 20%–36%（Fast-WAM 为 0%），但仍跨不过毫米精插力控墙与 100–300 ms 动态失稳墙。未来 AGI 正沿数字形式化真理时钟与物理具身体验时钟双轨演进，物理时间尺度锁死了 **System 2 通用推理 / System 1（统一 `Skill Contract` 热插拔）/ System 0 确定性安全核** 三层分工。EP23 之后先读过渡专题 **SP03（VLA之死？S2直控）**，再进入模块 5 **EP24（控制问题与强化学习）** 用 50 Hz Sim2Real RL 攻克 5 V 单臂乒乓球拾取与平衡。

### 8.2 分拣数据采集与清洗速查（对应 EP18–EP19）

EP18 与 EP19 的完整步骤已收入第七章，这里留出复现部署时最常回查的三个硬约束。桌面绿垫内规划 5 个采样点位并叠加 `±30°` 偏航角变化，远端固定左、中、右三只白色货盒，所有零食与盒沿距离画面边缘留出至少 **6% 安全边距**，防止 GR00T N1.7 的 `230/256` 中心裁剪切掉目标。V2 公开基线包含 **96 条训练（`28,434` 帧）与 24 条独立分层开发集（`7,464` 帧，每品类 8 条）**，验证集在重新整理桌面后独立录制，绝不与训练集混抽。

训练与部署必须一字不差地复用以下 3 句规范英文原子指令（包含末尾句号），严禁混写中英文或共用笼统提示词，否则模型会忽略语言提示直接触发单任务坍缩：

| 目标货盒 | 对应零食与外观特征 | 锁定的规范英文原子指令（须逐字一致） |
|---|---|---|
| 1 号左仓（Left） | 棕色袋装果仁酥 | `Put the brown macadamia snack into the left box.` |
| 2 号中仓（Middle） | 绿色袋装南瓜仁酥 | `Put the pumpkin seed crisp into the middle box.` |
| 3 号右仓（Right） | 黄色透明袋装小麻花 | `Put the yellow twist snack into the right box.` |

<figure class="vla-figure">
〔配图：dataset-spatial-coverage.zh.png〕
<figcaption>图 8-3　120 条实录示范的绿垫空间覆盖与九宫格定向补录审计；V2 公开基准按 96 训练加 24 分层开发划分。</figcaption>
</figure>

<figure class="vla-figure">
〔配图：dataset-pose-cleaning.zh.png〕
<figcaption>图 8-4　120 条实录抓放腕翻姿态分布与头尾空白帧无损裁剪对比：先裁剪头尾空帧并过 6 关审计，再派生模型专用目录。</figcaption>
</figure>

不同阶段与不同模型依赖的数据集按四目录物理隔离：`original-dataset/`（只读原件）→ `processing/`（裁剪与审计记录）→ `smolvla-and-groot/`（SmolVLA 与 GR00T N1.7 专用）与 `pi05/`（经 `recompute_global_quantiles.py` 重算全局 `q01/q99` 分位后的 π₀.₅ 专用目录，可将超限比例压降至 `2.001%` 且消除 `"-1"` 越界帧）。

### 8.3 跨显存训练与 Colab 模板速查（对应 EP20）

EP20 完整训练流程已收录在第七章。微调体量统一看总样本步（`batch_size × steps`）：显存减半时将步数翻倍并同步锁定学习率衰减步数；同时保留 5 项光度增强并锁死 `affine.weight=0.0`，避免空间仿射制造厘米级手眼错位。

本地没有大显存显卡或需要同台训练三款 V2 模型时，直接使用开源主仓 `Yanshi-Robotics/Lets-Build-Robots-S1-SO101` 的 `notebooks/` 目录下的 4 份云端模板（全部内置 0-CU 门控预检、Watchdog v2 止损、Hub 断线续训、10 档流式开发集选优与自动释放实例停计费）：

| Notebook 文件（位于开源主仓 `notebooks/`） | 定位与 V2 参考配方 |
|---|---|
| `vla_sorting_v2_serial_colab.ipynb` | 单会话三模型串行总控（80 GB+ 单卡）：SmolVLA `bs=128×25k` → π₀.₅ Full-FT `bs=32×30k` → GR00T N1.7 `bs=64×25k` |
| `smolvla_so101_train_template.ipynb` | SmolVLA 单模型模板：`1.28M` 样本步守恒、`--rename_map` 加 `empty_cameras=1`、Hub 续训 |
| `pi05_so101_colab_template.ipynb` | π₀.₅ 单模型模板：PaliGemma 门控预检、全局分位门禁、1A 动作专家与 1B 全参两档切换 |
| `groot_n17_so101_colab_template.ipynb` | GR00T N1.7 单模型模板：双门控仓预检、PyTorch 原生 SDPA、DiskGuard 滚动清理优化器 |

### 8.4 VLA 模型部署、离线选点与 System 0 速查（对应 EP21）

EP21 完整实操、Alice Harness 部署与实机对比已收录在第七章，这里留出复现部署时最常回查的离线三门禁、无头 30 Hz 启动命令与 System 0 硬安全底线。

#### 第一步：24 条开发集三门禁选点与跨机前置防呆

用开源主仓的 `VLA/evaluation/eval_dev_and_probe.py` 在从未参与训练的 24 条 `so101-snack-sorting-v2-dev` 上跑完 3 种子 10 步去噪 ODE，只有同时通过三条硬门禁的检查点才允许进入真机部署：① **反事实语言门**（`[16:40]` 块尾窗口三句英文指令满足 `L > M > R` 严格单调且每对偏航差或 L1 差 `>= 3.0°`）；② **静置基线门**（主视野 `t0_15` 上 6 个关节误差全部小于 Do-Nothing 基准，即比值 `< 1.0`）；③ **分位越界门**（π₀.₅ 状态越界 `"-1"` 帧数为 `0`）。

```bash
python VLA/evaluation/eval_dev_and_probe.py \
  --checkpoints-root outputs/smolvla/checkpoints \
  --dev-root datasets/vla/snack_sorting_v2/sort_dev \
  --out-dir outputs/smolvla/eval
```

选定纯推理权重并拉回真机后，上电前做三项跨机防呆核验：① 用 CPU 跑 `verify_package.py` 清除 `config.json` 与 `policy_preprocessor.json` 中残留的云端绝对路径；② 核对 SmolVLA 的 `--rename_map` 与训练期完全一致；③ 核对本机 16 GB 显存预算（SmolVLA 约 2.5 GB、π₀.₅ 约 8.0 GB、GR00T N1.7 约 8.5 GB）。

#### 第二步：无头 30 Hz 真机部署与动作块衔接

实机测试中，开启 `--display_data=true` 会在控制主线程同步推送双摄到 Rerun，拖慢 30 Hz 节拍导致机械臂卡顿。首次上机统一锁定**无头模式（`--display_data=false`）+ 关闭自动回位（`return_to_initial_position=false`）+ 同步动作块 `n_action_steps=10`**（对比 `k=1` 退化至 `11.64 Hz`，`k=10` 可稳在 `30 Hz`；进阶章节同时拆解 Sync、Async、RTC、TTAC 与 BID 五种动作块拼接策略的权衡）。

```bash
# 1. 纯 CPU 验证 System 2/1/0 安全状态机（不打开串口，不驱动电机）
python -m unittest VLA/rollout/test_safe_episode_runner.py -v
python -m VLA.rollout.safe_episode_runner \
  --mock --contract VLA/rollout/sorting_policy_contract.example.json

# 2. 按冻结配置启动无头真机推理（由操作者现场核验串口、相机与急停后再执行）
lerobot-rollout \
  --config_path="configs/rollout-smolvla.json" \
  --task="Put the yellow twist snack into the right box."
```

三款模型共用同一套硬件台架字段：从臂固定使用 `so101_follower` 与 Linux 永久串口 `/dev/serial/by-id/...`（不带入 Leader）；双摄固定 `top`（0°）与 `wrist`（180°）`640×480 @ 30 fps` 按 `by-path` 绑定防接反；`task` 逐字符匹配 8.2 节三句锁死英文指令。

#### 第三步：System 0 硬安全监督与真机排障

神经网络只负责给出动作提案，绝不允许直接拥有物理安全决策权。System 0 在共享串口的单主控进程内维护 `IDLE`、`VLA_RUN`、`GO_REST`、`ESTOP_HOLD` 四个显式状态，并把五条物理门禁写进确定性代码（禁止自动上电、`/dev/shm` 双摄单主控防抢占、帧新鲜度校验、`_active_op_id` 代际锁与急停锁存），推理透传阶段不做额外隐式限幅。

- **绝不在半空调用 `SOFollower.disconnect()`**：断开串口会立刻卸力砸臂。紧急情况通过 **`<1 ms` `SIGUSR1` 信号原地锁稳力矩**；检测到物理碰撞或堵转时强制进入 **`COLLISION_HARD_LOCK`**，禁止自动张爪或自动回撤，必须由人工排除障碍后解锁。
- **三信号抓取融合与分区撤退**：在途取消或正常收尾时，先融合夹爪角、腕部画面与运动阶段判断夹爪是否持物，再按所在区域分支处理。位于绿垫上方且无人手入侵时执行原位松爪抬臂（`open_and_lift`）；位于料仓或过渡区上方时闭爪抬升带回绿垫再放稳（`carry_to_mat_and_release`），配合 `VLA/rollout/system0_retract.py` 三段式防扫撞回 Rest，全程 `0 ms` 掉力矩窗口。在 2026 年 12 月 5 日真机实测的 `ZONE_BIN_1` 在途拦截中，抢占延迟实测 **`0.04 ms`**，六段带回绿垫放稳耗时 **`8.553 s`**，回 Rest 最大关节误差 **`1.836°`**。

抓空或偏移时先回看双摄录像与 `action`/`observation.state` 曲线，对照四阶段根因定位后再动手修：

| 失败阶段 | 典型现象 | 先查什么 | 对症修法 |
|---|---|---|---|
| 选品与启动 | 伸向错误零食，或在 Rest 原地不动 | 两路相机是否接反；`--task` 是否漏句号或与训练不同 | 按 `by-path` 核对 `cameras.json` 与英文指令原文 |
| 接近与张爪 | 到了包装上方但夹爪不张或微张 | 对比 `action.gripper` 与 `state.gripper` 曲线 | 目标值小查视角与示范分布；目标大但反馈跟不上查校准与 5 V 供电 |
| 捏稳与入盒 | 抓偏 1–2 cm、蹭翻邻包或掉盒边 | 核查训练是否误开 `RandomAffine`；查弱侧覆盖或 π₀.₅ 分位 | 锁死 `affine.weight=0.0`；补 `recompute_global_quantiles.py` 或定向补录 |
| 卡顿或摇摆 | 半路僵住，或在两包之间左右犹豫 | 查终端 Rerun 阻塞或帧率告警；确认绿垫是否同款双包 | 强制 `--display_data=false` 与 `n_action_steps=10`；遵循单包或异品测试边界 |

#### V2 三模型离线三门禁与真机对照表

公开基线权重均已在 Hugging Face `yanshi-robotics` 组织按 Apache-2.0 发布；V1 基线 `so101-smolvla-snack-sorting-v1` 已通过真机定性验收，V2 三款纯推理权重的统一真机盲测对照按真实进度留空待实测回填：

| 模型（`yanshi-robotics/...`） | 选优步数与体积 | 开发集 `h15_arm5` | 反事实 `pan_spread` | 离线三门禁 | 真机盲测对照 |
|---|---|---|---|---|---|
| `so101-smolvla-snack-sorting-v2` | `17,500` · `1.024 GiB` | `4.067°` | `17.002°` | 全过（PASS） | 待实测回填 |
| `so101-pi05-snack-sorting-v2` | `27,000` · `12.983 GiB` | `3.705°` | `2.156°` | 语言门未过（OOD 0） | 待实测回填 |
| `so101-groot-snack-sorting-v2` | `12,500` · `11.713 GiB` | `5.561°` | `11.926°` | 腕翻静置门 `1.530×` 未过 | 待实测回填 |
| `so101-smolvla-snack-sorting-v1` | `15,000` · `864.75 MiB` | `2.413°`（18 条 V1 dev） | `17.650°`（L1） | 历史基线 | 已通过真机定性验收 |

### 8.5 EP22 · 语音数字人 Alice（v3.0.0）与全双工分拣系统

单条 VLA 策略安全跑通之后，EP22 把它封装进独立开源工程仓 `Yanshi-Robotics/alice-sorting-factory`（**`v3.0.0` 原生全双工大版本**），在一台 **16 GB 显存主机**上把语音数字人、视觉推理大脑和 30 Hz 机械臂控制总线彻底解耦并发运行：

<figure class="vla-figure">
〔配图：alice-system-architecture.zh.svg〕
<figcaption>图 8-5　零食分拣工厂全栈三包架构：薄语音前端与后端 System-2 VLM 解耦，纯 Python 契约包单一事实源，本地 16 GB 显存零冲突运行。</figcaption>
</figure>

#### 从半双工级联到原生全双工前后台解耦

传统机器人语音交互之所以听起来笨重，问题出在交互分层混在一起。EP22 用实测耗时拆清三代语音双工架构的真实边界（语音双工只能压缩对话首音与插话停顿，不会缩短机械臂 9–11 秒的物理运动时间）：

- **半双工级联（本地离线档 `/ws/voice`）**：Silero VAD 等静音切句，再串行过 SenseVoice 与 Kokoro 合成，像对讲机一样轮流说话。`v3.0.0` 修复了本地语音并发缺陷：物理任务统一经 `StationAgentBridge` 异步派发，说话打断只停止播报，绝不误杀正在抓取的机械臂。
- **准全双工轮次打断（`gpt-realtime` 等旧协议）**：虽走 WebRTC 双向流，但模型仍是单响应锁，用户随口附和一声“嗯”或“好的”就会触发硬打断截断整句。
- **原生全双工前后台解耦（Alice `v3.0.0`）**：升级适配 OpenAI **`gpt-live-1.1`** 与 Google **`gemini-4-live`**。前者走 WebRTC 媒体流加 sideband 附着通道，支持 `idle_timeout_s` 空闲切入 `$0.02/min` Standby 计费档（比旧实时协议低 4 至 6 倍）。后者全模式默认非阻塞工具声明，并用播放态队列门控回传防止自截断，同时修正嵌套 `interactionStatus` 解析与长空闲静默重连。前端负责自然听、说、附和与打断，机械臂分拣在后台多速率总线上持续推进。

#### 薄语音前端边界、单轮预检提速与 `<100 ms` 语音急停

- **薄语音前端与后端 VLM 防火墙**：无论接入哪一档云端或本地语音模型，实时语音前端只能调用 `voice_front` 范围内的四个轻量桥接与表情工具（`dispatch_station_task`、`cancel_station_task`、`get_station_status`、`set_avatar_expression`），强制使用客户端委派（`delegation.type = "client"`），严禁直接调用任何物理控制工具。双摄视觉盘点、多步推理、`WorldStateEngine` `world_version` 乐观锁（CAS）与六项原子物理工具始终锁定在后端 System-2 VLM。
- **过期自动预检单轮提速（`auto_pre_inspect_on_stale`）**：当 `StationAgentBridge` 收到新的物理指令且台面状态已过期、机械臂又停在 Rest 时，先自动运行一次 `vlm_inspector` 刷新台面库存与最新 `world_version`，再把最新事实送入 VLM 首轮决策，直接省去一轮额外的工具往返，同时零削弱 CAS 安全门禁。
- **纯 CPU `<100 ms` 语音急停侧车（0 显存占用）**：等待完整语音识别出字再触发急停往往超过 350–900 ms。`v3.0.0` 新增纯 CPU 流式关键词急停检测器 `StreamingEStopKws`，全语音挡并行监听麦克风 PCM，命中急停口令直接贯通 System 0 原地锁臂，与键盘 `Esc` 和实体红钮的 `<1 ms` `SIGUSR1` 急停构成双层兜底。
- **本地 4B VLM 选配与 16 GB 显存账本**：本机同时驻留 SmolVLA V2（约 2.5 GB）与微调 4B Ollama VLM（约 4.2 GB，双摄盘点中位 `808.9 ms / 1.24 Hz`，在途监督 `674.2 ms / 1.48 Hz`）合计约 6.7 GB，远低于 16 GB 上限；本地 4B VLM 的 88 题零泄漏评测与 LoRA 微调完整笔记已独立收录为开源技术笔记，供需要完全离线的朋友按需拓展。

#### 3D 数字人 Alice 与离线验证入口

前端单画布 `CyberFactoryStage.tsx` 驱动 VRM 1.0 角色 `alice-wasteland-v1.vrm`（CPU WASM `wlipsync` 嘴型同步加本地 BlazeFace 视线跟踪），搭配三屏实时监控湾与左下角 `SystemLoopMiniHud` 实时回路指示器，支持零 WebGL 朴素模式（`make run-naive`）与 3D 工厂模式（`make run-3d-factory`）零掉力矩原地热切。`v3.0.0` 已通过 161 项离线单测与开源零泄漏自检，真机已完成 `4/4` 闭环冒烟与 `ZONE_BIN_1` 带回实证；全双工实机语音打断实拍与里程碑 2 五组边界压测保留为**待实测回填**。

```bash
git clone https://github.com/Yanshi-Robotics/alice-sorting-factory.git
cd alice-sorting-factory
make test
make run-naive
```

## Legal. 免责声明与使用条款

本章节集中列明《偃师傅 SO-101 落地指南》及关联开源资料、硬件套件、专项提升项目与 AI 辅助插件的版权、安全、服务边界与免责条款。阅读或使用本指南及相关软硬件内容，即视为已充分知晓并同意以下约定。

### 9.1 资料版权与开源许可边界

1. **原创图文与交互资料**：本指南、配套互动学习中心（3D 拆解、端口参数联动与 ACT 实验台）及四维知识底座中的原创图文、排版、交互逻辑与文档版权均归偃师造物所有，仅限购买者或资料群成员本人学习使用。严禁以任何形式打包传播、上传公开网盘或资料群、二次售卖、商业复用或共享账号。
2. **开源代码与硬件文件**：本指南引用的 GitHub 开源仓库、3D 打印 STL 文件与 Hugging Face 公开权重、数据集，均按各自仓库根目录声明的开源许可协议（如 MIT、Apache-2.0 等）使用与署名，与闭源原创图文资料的版权边界相互独立。

### 9.2 硬件套件、自行采购与真机安全声明

1. **DIY 散件属性与分层服务范围**：SO-101 四档套件均为开源 DIY 散件包，需要购买者自行完成结构件装配、电路接线、串口配置与软件校准，不包含电脑、显示器、手柄与云端算力。3D打印结构件（¥188）、电机电控套件（¥1,380）与全BOM标准套件（¥1,980）仅含明示的缺错坏补发与厂家电子件保修协助，不含人工技术答疑、代装、接线校准代做或远程代操作；豪华学习套件（¥3,280）另含 12 个月 3 次非电子件免费补件与 1 次 60 分钟 1v1 硬件装配与调试工程师远程视频支持，不含代写定制项目代码或无限次日常答疑。商品在中国境内发货，标价与库存以平台商品页实时显示为准。
2. **自行采购与第三方链接**：本指南 BOM 表中的参考价与第三方商品链接按实测记录整理，受店铺换货、下架与时间波动影响会有出入，仅供参考；使用任何第三方元器件或云算力服务时，交易与售后均由对应商家或平台承担。
3. **电气与机械安全责任**：本批舵机为 7.4 V 规格，需严格按 5 V / 4 A 电源规范供电，严禁接入 12 V 等高压电源，接错电压烧毁不属质量问题。串口写 ID、上电校准、遥操作与模型推理控制机械臂均涉及真实电气与机械运动，所有接线、上电、防撞空间核查与急停保护必须由操作者本人现场确认并承担安全责任；因违规供电、接线错误、超载堵转或未清空工作区造成的硬件损坏或人身财产损失，偃师造物不承担赔偿责任。

### 9.3 豪华学习套件数字权益与 1v1 远程支持条款

1. **数字权益边界**：豪华学习套件（¥3,280）随单包含第一季（SO-101）视频同款课件（图文正文、3D 拆解、串口参数保存与 ACT 交互实验台）及四维知识底座（200+ 篇中英双语 AI 论文精读、787 条机器人知识笔记、128 张前沿看板、11 类 39 项工具库）。“永久权限”指本站存续期内上述列明范围及第一季后续更新内容均可访问，不含第二季及其他机器人系列，也不含每日 AI 新闻、划词笔记或社区评论服务。
2. **1 小时 1v1 专业支持与指导规则**：确认收货起 90 天内有效，包含 1 次 60 分钟硬件装配与调试工程师远程视频支持。接入前须先完成基础机械组装，并运行 `lerobot-doctor` 与开源辅助插件 `yanshifu` 导出环境及报错日志，将 60 分钟集中在接线、串口识别、舵机校准与首跑排障上；提前 24 小时可免费改期 1 次，未提前告知爽约视为已核销。
3. **开通前提与防退货边界**：数字学习资料权限与 1v1 远程视频支持均须开箱清点硬件无误并点击“确认收货”后联系店长开通或预约；上述任一项一经开通或核销完成，不再支持无理由退货（开箱缺件运损补发与 12 个月 3 次非电子件免费补件保障不受影响）。

### 9.4 专项提升项目、Camp 与猫头鹰俱乐部条款

1. **活动性质与结果边界**：偃师造物开展的全部专项提升项目与闭门 Camp 均为非学历工程技术实践活动，采用线上真人实时分享与项目评议形式运转；不颁发文凭或学历证书，也不对院校录取、求职就业、竞赛获奖或商业收益作任何明示或暗示承诺。
2. **承办签约与开票**：2027 首期专项提升活动由斑迪科技承办，支持对公付款与个人支付，可签订正式协议并开具正规增值税发票；具体对公账户、协议文本与开票抬头以双方确认开营档期时核对为准。
3. **猫头鹰俱乐部边界**：猫头鹰俱乐部以长期技术交流、同行互助与项目共创为初衷，圈内所有信息共享、组队合作与生态展示均基于成员真实作品与自愿参与，同样不作就业、录取、竞赛获奖或商业收益承诺。

### 9.5 AI 助手与 `yanshifu` 插件使用边界

1. **只读辅助与人工复核**：DeepSeek Harness（DSH）等 AI 助手及 `yanshifu v1.0.0` 插件仅提供资料检索、规约对照、代码建议与日志分析辅助，不会代替操作者开启相机、占用串口、写入电机参数、执行校准或驱动机械臂运动。一切写盘、装包、训练计费与真机动作均须由操作者审核后亲手执行；插件内知识库快照版本可能与本 PDF 存在时间差，`/yanshifu update` 不会自动替换本地 PDF 或升级业务代码。
2. **开源服务边界**：`yanshifu v1.0.0` 遵循仓库声明的宿主与模型服务边界，拒绝向 Claude Code 及 Anthropic Claude 系列模型提供服务（退出码 `43`），请改用受支持宿主。

### 9.6 内容更新与排期说明

本指南随《一起手搓机器人》第一季正片同步更新，正片数字与命令以对应期数正文及官方开源仓库为准。节目目录中标为「预习资料」或「计划中」的条目，其最终集号、录制顺序、总期数与发布时间均以实际更新为准，不构成固定排期承诺。
