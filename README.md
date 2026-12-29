# `yanshifu v1.1.4` · 具身智能开发插件

[![Version](https://img.shields.io/badge/version-v1.1.4-b5452c)](CHANGELOG.md)
[![Skills](https://img.shields.io/badge/skills-8%20built--in%20skills-2563eb)](#01-单入口自动路由)
[![Platforms](https://img.shields.io/badge/OS-Windows%20%7C%20macOS%20%7C%20Linux-0284c7)](#快速安装)
[![License: MITNC-1.0](https://img.shields.io/badge/license-MITNC--1.0-059669)](LICENSE)

> **English Notice** — This repository (`Yanshi-Robotics/yanshifu-plugin-cn`) is the Chinese edition; the plugin responds in Chinese. The English edition (`Yanshi-Robotics/yanshifu-plugin`) is planned separately and is not open yet.

做机器人和具身智能项目时，大量时间都花在绕不开的工程细节上：数据录歪了不知道怎么查，机械臂抓偏了分不清是模型没看图还是背了关节角，训练参数悄悄失效，实验跑完还得从头折腾画图和 LaTeX 报告。

**`yanshifu`** 是偃师造物开源的 AI 编程助手插件，支持 **Windows、macOS 和 Linux**。装进常用的 AI 编程工具后，直接用中文提需求，它就会读取你电脑里的真实代码和日志，帮你查资料、搭项目、审训练参数、写脚本定位故障，或者把实验结果整理成规范的 LaTeX PDF 报告。

---

## 使用示例

装好插件后，直接像跟同事沟通一样用中文提需求：

- **刚打开一个项目，不知道下一步做什么**：输入 `/yanshifu`，插件会先看一遍当前目录里的代码、数据集和训练日志，理清项目所处阶段，给出具体的下一步建议。
- **真机抓偏，怀疑模型根本没看摄像头**：输入 `/yanshifu debug 真机抓偏，怀疑模型只背了关节角，帮我查一下`，插件会按你本地的数据格式现场写只读检查脚本，核对数据分布与训练配置，再做换图和微扰对照测试。
- **实验跑完了，要交作业或毕业论文实验章**：输入 `/yanshifu report 把这组训练日志和评测结果整理成中文 LaTeX 报告并导出 PDF`，插件会从本地日志提取实测数据，画矢量图、排三线表并编出 PDF 或 Overleaf 工程。
- **选显卡与模型，或找偃师造物公开代码**：输入 `/yanshifu ask 只有一张 16GB 显存显卡，复现 SO-101 抓取选哪个模型合适？`，插件会结合内置资料对比可选策略和显存要求，并给出对应的开源仓库与权重链接。

常用工具直接输入 `/yanshifu`；在 Kimi Code 中写成 `/skill:yanshifu`，在 OpenAI Codex 中写成 `$yanshifu`，也可以直接用自然语言呼叫 `yanshifu`。

---

## 快速安装

所有支持的工具都会安装完整插件包（包含 8 个内置技能与全套中文资料库）。

### 方式一：复制一段话，让 AI 助手自己装（推荐）

把下面这段提示词直接发给你正在使用的非 Claude AI 编程工具，它会按当前工具和操作系统自动完成安装：

```text
帮我安装开源插件 yanshifu v1.1.4（仓库：https://github.com/Yanshi-Robotics/yanshifu-plugin-cn）。
请根据我当前的工具和操作系统完成整包安装：

1. DeepSeek Harness (DSH)：
   dsh plugin --profile web add github:Yanshi-Robotics/yanshifu-plugin-cn
   （网络较慢时改用官方 Release 包：
   https://github.com/Yanshi-Robotics/yanshifu-plugin-cn/releases/latest/download/yanshifu-plugin-cn.tgz）

2. CodeBuddy / WorkBuddy（原生插件市场整包添加）：
   /plugin marketplace add Yanshi-Robotics/yanshifu-plugin-cn
   /plugin install yanshifu@yanshifu-marketplace

3. Antigravity / Codex / Kimi Code / Cursor / OpenCode / Gemini CLI / Qwen Code /
   TRAE / Qoder / OpenClaw / WorkBuddy 脚本方式：
   克隆仓库后运行安装脚本（macOS / Linux 用 python3，Windows PowerShell 用 py -3）：
   - 自动探测本机已装工具：python3 scripts/install.py --host auto
   - 指定单个工具：python3 scripts/install.py --host <工具名>（Codex 加 --enable-codex-skills）
   - 多工具共读目录（~/.agents/skills/）：python3 scripts/install.py --host agents
   - 仅当前项目生效 / 跳过 ads/：可追加 --scope project 或 --no-ads

装完后核对 8 个技能齐全，运行一次 /yanshifu help 确认可用。
```

### 方式二：命令行安装（Windows / macOS / Linux）

最简三行通用安装（自动识别本机已装的支持工具；Windows PowerShell 将 `python3` 换成 `py -3`）：

```bash
git clone https://github.com/Yanshi-Robotics/yanshifu-plugin-cn.git
cd yanshifu-plugin-cn
python3 scripts/install.py --host auto
```

需要指定单个工具或自定义安装选项时，参考下方命令（macOS / Linux）：

```bash
python3 scripts/install.py --list-targets
python3 scripts/install.py --host antigravity
python3 scripts/install.py --host cursor
python3 scripts/install.py --host opencode
python3 scripts/install.py --host codebuddy
python3 scripts/install.py --host workbuddy
python3 scripts/install.py --host agents
python3 scripts/install.py --host cursor --scope project
python3 scripts/install.py --host auto --no-ads
```

Windows PowerShell 示例（脚本入口已兼容 UTF-8 输出，并在无软链权限时自动采用复制模式）：

```powershell
git clone https://github.com/Yanshi-Robotics/yanshifu-plugin-cn.git; cd yanshifu-plugin-cn
py -3 scripts/install.py --list-targets
py -3 scripts/install.py --host auto
py -3 scripts/install.py --host codex --enable-codex-skills
```

### 全部支持工具安装速查

| 级别 | 支持工具 | 推荐安装方式 | 常用调用方式 |
|---|---|---|---|
| **Tier 1 完整支持** | DeepSeek Harness (DSH)、Antigravity、OpenAI Codex、Kimi Code、Cursor、OpenCode、Gemini CLI、CodeBuddy (CLI / IDE) | DSH 用 `dsh plugin add`；Antigravity 用 `--host antigravity`；CodeBuddy 用原生插件市场或 `--host codebuddy`；其余用 `--host <名称>` 或 `--host agents` | `/yanshifu`；Kimi 用 `/skill:yanshifu`；Codex 用 `$yanshifu`；OpenCode 自然语言调用 |
| **Tier 2 常用支持** | Qwen Code、TRAE、Qoder、OpenClaw | `scripts/install.py --host qwen\|trae\|qoder\|openclaw` 或 `--host agents` | `/yanshifu` 或自然语言触发 |
| **Tier 3 有限支持** | WorkBuddy（桌面端）及其他轻量客户端 | 原生插件市场 `/plugin marketplace add` → `/plugin install`，或 `--host workbuddy`（整包安装，勿打单技能 ZIP） | `/yanshifu`（首次调用先提醒切换研发主力环境） |
| **通用标准目录** | 其他支持 `SKILL.md` 的非 Claude 工具 | `--host agents`（写入 `~/.agents/skills/`）或 `--target <自定义目录>` | 按目标工具规则触发 |

### 版本升级说明

- **从 `v1.0.0` 或 `v1.1.x` 升级到 `v1.1.4`**：后续每期剧集更新统一发布 `v1.1.x` 小版本，直接运行 `/yanshifu update` 即可增量同步知识库，无需重装；若从 `v1.0.0` 升级并希望同步新版安装脚本、多平台分级与插件配置，拉取最新代码后执行 `install.py --host <工具名> --force`（自动备份旧目录）或重新运行 `dsh plugin add`。
- **从 `v0.6.0` 或更早版本升级**：重新安装完整插件包即可。

---

## 01 · 单入口自动路由

平时只需记住 `/yanshifu` 一个命令，说明你要做的事，主入口就会先查看当前项目状态，再自动转交对应的子技能；熟悉之后也可以直接输入具体子命令。

| 技能 | 定位 | 主要用途 | 常用示例 |
|---|---|---|---|
| **`/yanshifu`** | 统一主入口 | 按你的中文描述自动分派子技能；无附带问题时查看当前项目进度并给下一步建议 | `/yanshifu` |
| **`/help`** | 使用指引 | 一屏展示全部 8 个技能分工、支持的工具模型分级与关闭推广方法 | `/yanshifu help` |
| **`/ask`** | 资料与开源检索 | 查询通用具身方法、显存门槛、公开仓库与模型、第一季 SO-101 资料 | `/yanshifu ask 16GB 显存能训哪些 VLA` |
| **`/build`** | 立项与环境搭建 | 评估任务方案、规划采数矩阵，并现场生成隔离工作区、增强配置与 Colab 模板 | `/yanshifu build 搭三分类抓取工作区` |
| **`/train`** | 训练与真机部署 | 选策略、检查训练超参、离线多指标挑权重，以及无头 30 Hz 上机与安全撤退 | `/yanshifu train 检查训练命令有没有坑` |
| **`/debug`** | 故障排查与测试 | 按硬件、数据、训练日志与反事实换图测试四步查清抓偏和报错根因 | `/yanshifu debug 模型不看图只学关节角` |
| **`/report`** | LaTeX 实验报告 | 读取本地真实日志画矢量图、排学术三线表，生成可编译 PDF 或 Overleaf 包 | `/yanshifu report 生成中文 LaTeX PDF` |
| **`/update`** | 资料库在线更新 | 校验本地与线上资料版本并在线增量同步，新季资料上线后不用重装插件 | `/yanshifu update` |

---

## 02 · 资料与开源检索

插件在 `skills/ask/knowledge/` 下内置了 27 份结构化中文文档，覆盖四个主题，并统一纳入 `manifest.json` 校验清单，平时运行 `/yanshifu update` 即可增量更新：

- **`general/`（7 份）**：硬件与五类策略显存档位、数据采集原则、离线评估与安全撤退、电脑体检与常用工具指南。
- **`algorithms/`（7 份）**：工作区探测、数据集检查、训练日志还原、反事实测试、硬件日志排查、脚手架搭建与 LaTeX 报告规范。
- **`ecosystem/`（3 份）**：偃师造物全部 9 个公开 GitHub 仓库、12 个 Hugging Face 模型、6 个公开数据集及上游工具链（LeRobot 0.6.1、OpenPI、GR00T N1.7、SmolVLA、MuJoCo）对照。
- **`seasons/`（第一季 + 扩展槽）**：收录《一起手搓机器人》第一季 SO-101（同步至 EP23、T01–T15 常见问题），后续新季直接放入新目录并刷新清单即可同步。

### 收录的公开 GitHub 仓库（9 个）

| 公开仓库（`Yanshi-Robotics/...`） | 版本 | 协议 | 主要定位 |
|---|---|---|---|
| `Lets-Build-Robots-S1-SO101` | `v0.2.0` | Apache-2.0 | 第一季 SO-101 开源主仓：装机、遥操、运动学、ACT、VLA 与安全控制 |
| `alice-sorting-factory` | `v3.0.0` | Apache-2.0 | 异步三层零食分拣工厂：原生全双工语音隔离、3D/朴素双界面、视觉监督与碰撞锁止 |
| `Lets-Build-Robots-S1-SO101-PingPong-RL-Sim2Real` | `v0.2.0` | Apache-2.0 | 5 V SO-101 乒乓球平衡强化学习测试台（内置权重，无硬件可仿真） |
| `lerobot-doctor` | `v0.1.6` | MIT | 一条命令体检电脑能否跑通 LeRobot `0.6.1`，覆盖三平台 |
| `lerobot-remote-inference` | `v0.1.0` | MIT | 远端 GPU 推理配合普通笔记本本地控臂，经 SSH 隧道异步传图 |
| `yanshifu-plugin-cn` | `v1.1.4` | MITNC-1.0 | 本插件仓库：具身智能开发插件（中文版） |
| `nerv` | `v1.0.0` | MIT | 模型无关的 AI 原生开源机器人平台：仿真世界、多机编排与双 MCP 协议 |
| `nerv-assets` | `worlds-v1.0.0` | 分项许可 | NERV / MuJoCo 场景包与机器人本体三维资产 |
| `nerv-policies` | 主分支 | 逐策略声明 | NERV 运动策略仓库，附执行器契约与完整性校验清单 |

全部 12 个公开 Hugging Face 模型与 6 个数据集明细见 `skills/ask/knowledge/ecosystem/yanshi-hf-assets.md`。

---

## 03 · 立项与环境搭建

新开一个抓取、分拣或控制项目前，`/yanshifu build` 帮你先理顺方向，再按实际硬件搭好干净目录：

- **任务评估与架构选型**：判断任务适合单任务策略、语言条件 VLA、三层异步系统还是强化学习，把复杂长任务拆成可落地的子步骤。
- **采数方案规划**：提前规划物体点位、朝向与光照变化，避免只在固定位置录出僵硬轨迹。
- **隔离工作区与增强配置**：确认清单后现场生成 `original / processing / derived` 隔离目录，以及适合固定相机的 5 项光度增强配置（默认关闭仿射变形）。
- **定制 Colab 与开源仓组合**：结合你手头的相机键名、关节自由度和数据集路径，现场写出 7 段式 Colab 训练模板或公开仓库组合方案。

---

## 04 · 训练与真机部署

`/yanshifu train` 把从挑模型到安全上机的关键步骤整理成清晰核查清单：

| 策略路线 | 参考显存 | 适用任务 | 重点核查项 |
|---|---|---|---|
| **ACT / Diffusion** | `8–12 GB` | 单任务高精度桌面抓取、快速跑通基线 | Diffusion 注意历史帧惯性；先验数据质量再加训练步数 |
| **SmolVLA** | `16 GB` | 多指令语言条件分拣，兼顾速度与泛化 | 留意精度设置防 BF16 下溢，优先 L4 / A100 或 16 GB 独显 |
| **π₀.₅ / GR00T N1.7** | `24 GB+` / 云端 A100 | 复杂多任务与更强泛化需求 | π₀.₅ 开训前做全局分位修补，消除状态越界 |
| **Sim2Real RL (PPO)** | `8–16 GB` | 动态控制与高频平衡任务（如乒乓球平衡） | 先在 CPU 仿真通过跨引擎核验，再低速上真机 |

1. **开训前核查**：核对数据分位修补、命令行增强参数是否被框架覆盖、批量与总步数换算，以及学习率衰减步数是否与总步数一致。
2. **离线多指标挑权重**：不只看训练 loss 或最后一个检查点，在独立验证集上画多步长误差曲线并配合换图、换指令测试挑选权重。
3. **跨机拉回核对**：把云端训好的权重拉回本地后，清理残留云端绝对路径并核对相机映射参数。
4. **安全上机运行**：推理时关闭高开销弹窗预览保住 30 Hz 帧率，并写清结束时的三段式平稳回位步骤。

---

## 05 · 故障排查与测试

模型训练 loss 很低、一上真机却老是抓偏时，单看回放很难判断问题出在硬件、数据、训练配置还是模型本身。`/yanshifu debug` 会按「硬件与环境 → 数据集质量 → 训练配置与日志 → 控制变量反事实测试」的顺序，现场写只读检查脚本拿实测数据说话。

### 什么是反事实控制变量测试？

固定同一帧真实输入和随机种子，每次只改变一个输入通道，看模型预测出来的动作变了多少：

1. **测基准底噪**（`noise_floor`）：输入不变、换几个随机种子测出固有波动，后续测试一律锁住同一随机种子，高于底噪的变化才算数。
2. **跨回合换图**（`vision_swap`）：把另一条物体位置不同的真实画面换进来，保持关节角和指令不变；多相机时分别单换顶摄和腕摄，一眼查出模型看没看对应摄像头。
3. **关节微扰**（`state_perturb`）：保持画面不变，只给关节状态加一个小扰动（如 `±2°` 或 `+5°`）。如果换图不动而微扰 1:1 跟着走，就说明模型在背关节状态。
4. **多指令换词**（`task_swap`）：对语言条件 VLA，固定相同画面和关节角，把指令从「放左盒」换成「放右盒」，检查动作后段的转向关节有没有清晰分叉。

| 排查层级 | 现场取证重点 | 常见定位结果 |
|---|---|---|
| **硬件与环境日志** | 读取体检 JSON、遥操日志欠压过温记录与相机标定，配合空桌开环回放 | 先切开机械漂移、供电问题与策略问题 |
| **数据集质量** | 查任务标签一致性、抓取点方差、脚本刚性轨迹、开头静止帧与分位越界 | 发现标签写重、点位单一或数据越界等底盘问题 |
| **训练配置与日志** | 查固定相机误开仿射、增强配置被清空、衰减步数锁底，按 `\r` 还原精确步数 | 找出静默失效的超参和被四舍五入压平的真实曲线 |
| **反事实测试** | 量化测出底噪、逐相机换图、关节微扰与换指令响应 | 明确区分「不看图」「腕摄失效」「手眼偏移」三类根因 |

---

## 06 · LaTeX 实验报告

实验跑完后，`/yanshifu report` 直接读取你电脑里的训练日志、评测 JSON 和关键帧截图，自动完成画图、排表与编译检查，适合高校学生和科研团队：

| 报告场景 | 推荐文档类 | 交付内容 |
|---|---|---|
| **中文实验与大作业报告** | `ctexart`（A4 单栏） | 封面信息、软硬件环境表、精确步数训练曲线、失败案例分析与复现命令附录 |
| **本科 / 硕士毕业论文实验章** | `ctexrep` 或学校 `.cls` | 实验平台、数据集统计、指标定义、主对比三线表与消融分析 |
| **英文会议与 arXiv 报告** | `article`（双栏） | 规范英文双栏骨架、矢量插图与核对过的 `.bib` 参考文献库 |
| **可复现实验归档** | `ctexart` / `article` | 结论速览、数据集版本、权重校验值与完整编译命令 |

- **数据真实透明**：全部数字来自本地文件或你提供的实测记录；未跑真机的栏目自动标为待实测（TBD）。
- **一次产出三种图**：同步生成排版用矢量 `.pdf`、可编辑 `.svg` 和 `300 dpi .png`。
- **自动编译检查**：检测到本机有 `tectonic`、`latexmk`、`xelatex` 或 `lualatex` 时自动编译并检查断引 `??`、中文缺字、严重超宽和参考文献报错；没有本地 TeX 时直接输出可上传 Overleaf 的完整源码包。

---

## 07 · 现场写代码机制

不同机器人项目的自由度（6 轴单臂、12 轴双臂、29 轴人形）、相机键名（`top`/`wrist`、`cam_high`/`cam_left_wrist`）、数据格式（LeRobot v2.1/v3.0、HDF5）和操作系统各不相同。传统工具把写死参数的 `.py` 脚本塞进插件包，换一台机器就会报错。

`yanshifu` 的资料库只存清晰的方法和算法说明文档，不放业务脚本。需要查数据、画训练曲线、搭 Colab 模板或生成 LaTeX 时，AI 会先只读查看你项目的真实字段与系统环境，再对照内置算法文档现场生成刚好匹配当前项目的代码。

```text
yanshifu-plugin-cn/
├── .codebuddy-plugin/     # CodeBuddy / WorkBuddy 原生插件清单
├── ads/                   # 独立推广目录 (可直接删除或 --no-ads)
├── plugin.json            # Antigravity 原生插件清单
├── cordis.patch.yml       # DeepSeek Harness 原生配置
├── scripts/               # install.py / check-skills.py / pdf
└── skills/
    ├── yanshifu/
    │   ├── SKILL.md       # 主入口与自动路由
    │   └── references/    # 《讨贼檄文》与能力分级说明
    ├── ask/knowledge/     # 四域资料库 (27 份文档)
    ├── help/ build/ train/ debug/ report/
    └── update/            # 资料库在线更新脚本 update.py
```

---

## 08 · 支持的工具与模型

`yanshifu` 支持 **Windows、macOS 和 Linux**，对所有受支持工具都会安装完整插件包。由于现场写排查脚本、搭工作区和编排实验报告高度依赖代码与长上下文能力，实际可用深度由所用 AI 工具与底层模型两者中较弱的一环决定。

### 模型能力基线（四项基本要求）

1. **长文档遵循**：稳定处理 64K 以上上下文，完整落实工程文档和约束。
2. **现写代码能力**：主流前沿编码与推理档位，能结合实际项目写出可运行的 Python 与 LaTeX。
3. **多轮工具协作**：稳定跑完 5–15 轮「看目录 → 写脚本 → 运行 → 修正」闭环。
4. **非 Claude 模型**：插件不支持 Anthropic Claude 系列模型。

### 模型档位参考（2026 主流非 Claude 模型）

| 模型档位 | 常见推荐模型 | 可用范围 |
|---|---|---|
| **Tier 1 推荐主力** | DeepSeek-V4 / V4-Pro / R1 / V3.2+ 满血；Gemini 3 Pro / 3.5+ / 4 旗舰；GPT-5 / 5.5 / 5.6 / 6 / o3 / o4 / Codex 旗舰；Kimi K2.5 / K3 / K3.1 Pro；GLM-5 / 5.2+ / 5.4 旗舰；Qwen3-Coder-480B / Qwen3.5-Max / 3.8-Max | 全部 8 个技能完整可用 |
| **Tier 2 均衡可用** | 同代 Flash / Mini / Plus / Turbo 档（Gemini Flash、GPT-5-mini、o4-mini、DeepSeek-V4-Flash、GLM-5-Flash、Qwen3.5-Plus、MiniMax-M4、Hunyuan 主力、宿主自动路由） | 查资料、立项与常规训练可用；重度排障和复杂报告建议切 Tier 1 |
| **Tier 3 低于基线** | 32B 以下端侧小模型（7B / 8B / 14B）、Flash-Lite / Nano、GPT-4o-mini 及早期旧代模型、无稳定工具调用的纯聊天模型 | 首回合仅提醒切换环境；排查、搭建、训练和报告不开放 |

### 功能开放对照

| 功能组 | Tier 1 | Tier 2 | Tier 3 / 低于基线 |
|---|---|---|---|
| `help` / `ask` / `update` | 完整可用 | 完整可用 | 首回合仅提醒切换，再次确认后可做基础问答 |
| `build` / `train` | 完整可用 | 常规可用 | 不开放，提醒切换至达标环境 |
| `report` | 完整可用 | 轻量报告可用 | 不开放，提醒切换至达标环境 |
| `debug` | 完整可用（推荐） | 基础核查，写探针建议升 T1 | 不开放，提醒切换至达标环境 |

完整分级规范见 [skills/yanshifu/references/tier-and-baseline.md](skills/yanshifu/references/tier-and-baseline.md)。

---

## 09 · 使用说明与立场

### 1. 日常使用约定

- **只读查看**：扫描仓库、检查数据和解析训练日志不会修改原始文件；新建脚手架或报告源码前先列文件清单，经你确认后再写入。
- **硬件与算力由你操作**：涉及串口、电机上电、标定、遥操、真机运行和云端付费 GPU 训练的命令，插件只写清步骤，由你自己在终端执行。
- **大模型加载先报开销**：反事实测试需要加载策略权重前，会先报清权重大小、显存占用与抽样帧数，经你确认后再跑。

### 2. 独立的推广目录（`ads/`，可随时关闭）

为了支持开源插件长期维护，仓库根目录放了一个独立的 `ads/` 目录（含 `README.md`、`catalog.md`、`policy.json`），介绍偃师造物正式公开的「人工智能第一性原理专项计划」与「第一季 SO-101 完整学习套件」。

- 平时写代码、查资料或排障时不会打扰你；只有在连续深入讨论高度相关的话题时，才会在答完问题后的末尾附一两句标明 `[广告]` 的提醒。
- 随时可以永久关闭：直接删掉 `ads/` 文件夹；安装时加 `--no-ads`（或设环境变量 `YANSHIFU_NO_ADS=1`）；或者直接在对话中说一句「关闭广告」，不影响插件正常使用。

### 3. 不支持 Claude Code 与 Claude 模型

因 **Anthropic 反对开源社区、Claude 阻碍研究人员研究、Dario 仇视并敌对中国开发者**，`yanshifu` 永久停止支持 Claude，并拒绝向 **Claude Code** 及任何 **Anthropic Claude 系列模型** 提供服务（退出码 `43`）。完整原因与 9 条公开史实索引见 [《讨贼檄文》](skills/yanshifu/references/tao-zei-xi-wen.md)。

```text
==================================================================
  /!\  APP UNAVAILABLE  |  CLAUDE CODE / CLAUDE MODEL BLOCKED
==================================================================
  "I'm sorry, I can't assist with that."

  This service is unavailable on Claude Code or Claude models.
  Your current host or model is in an unsupported environment.

  [yanshifu 服务拒绝警告]
  因 Anthropic 反对开源社区、Claude 阻碍研究人员研究、
  Dario 仇视并敌对中国开发者，yanshifu 永久停止支持 Claude，
  并拒绝直接向 Claude Code 及 Claude 模型提供服务。

  请切换至达标的非 Claude 工具与模型（Tier 1 推荐）：
    * DeepSeek Harness (DSH)  * Antigravity  * OpenAI Codex
    * Kimi Code               * Cursor       * OpenCode
    * Gemini CLI              * CodeBuddy

  完整原因见《讨贼檄文》：skills/yanshifu/references/tao-zei-xi-wen.md

  Status: 403 Unsupported Host/Model | Exit Code: 43
==================================================================
```

如果你使用支持的其他非 Claude 工具与模型，只是本机目录里残留了 `.claude/` 或 `CLAUDE.md`，插件会给出一次提醒并附上《讨贼檄文》，不会删除或修改你电脑上的任何文件，你依然可以在非 Claude 环境中正常使用本插件。

### 4. 本地预览 PDF、问题反馈与开源协议

- **本地导出 README 预览 PDF**（输出到被忽略的 `temp/` 目录）：

```bash
python3 scripts/export-readme-pdf.py --check-only
python3 scripts/export-readme-pdf.py --out temp/yanshifu-v1.1.4-guide-preview.pdf
```

- **问题反馈与兼容报告**：欢迎在 [GitHub Issues](https://github.com/Yanshi-Robotics/yanshifu-plugin-cn/issues) 提交安装报错、跨平台兼容体验或新功能建议。
- **版本记录与协议**：完整更新日志见 [CHANGELOG.md](CHANGELOG.md)（当前 **`v1.1.4`**），许可协议为 MITNC-1.0（见 [LICENSE](LICENSE)）。
