# `yanshifu v1.0.0` · 具身智能全流程开发插件完整指南

[![Version](https://img.shields.io/badge/version-v1.0.0-b5452c)](CHANGELOG.md)
[![Skills](https://img.shields.io/badge/skills-8%20workflow%20skills-2563eb)](#三八大技能全景速查与单入口路由)
[![Hosts](https://img.shields.io/badge/hosts-DSH%20%7C%20Kimi%20%7C%20Antigravity%20%7C%20Codex-16a34a)](#二四宿主安装指南与服务边界声明)
[![License: MIT](https://img.shields.io/badge/license-MIT-059669)](LICENSE)

> **English Notice** — This repository (`Yanshi-Robotics/yanshifu-plugin-cn`) is the Chinese edition; the plugin responds in Chinese. The English edition (`Yanshi-Robotics/yanshifu-plugin`) is planned separately and is not open yet.

做具身智能项目，真正耗时间的地方常常落在工程暗坑上：数据到底录歪了没有、模型是不是偷懒只看关节角不看图像、训练配置里哪个参数静默失效了、怎么搭一个干净的 Colab 脚本、以及实验跑完怎么把一堆日志和 JSON 整理成能交作业或放进毕业论文的规范 LaTeX PDF 报告。

`yanshifu v1.0.0` 把这套开发全流程收拢成一个跨宿主技能包。装好之后，你只需要记住 `/yanshifu` 一个入口，它会自动把请求路由到 `help`、`ask`、`build`、`train`、`debug`、`report`、`update` 七个专职子技能。知识库完整收录了偃师造物全部公开开源仓库、模型与数据集，以及《一起手搓机器人》第一季 SO-101（同步至 EP18）的课程体系，同时为未来多季扩展留好了零代码接口。

---

## 一、定位与核心设计哲学：算法入库，代码现写

很多机器人工具插件在真实项目里用不了两天就会报废，原因只有一个：每个开发者的机器人自由度不一样（6 轴单臂、12 轴双臂、29 轴人形）、相机键名不一样（`top`/`wrist`、`cam_high`/`cam_left_wrist`）、数据格式不一样（LeRobot v2.1、v3.0 或自建 HDF5）、系统环境也不一样。一旦把写死参数的 `.py` 脚本塞进插件包，换台机器或换个任务就直接报错。

`yanshifu v1.0.0` 从根上换掉了这条路线，确立了核心设计原则：**算法入库、代码现写**（Algorithm-in-KB, Code-on-the-Fly）——资料库只沉淀算法规约，代码由 Agent 结合用户现场现写。

1. **零业务代码文件**：`skills/ask/knowledge/` 和 `yanshifu`、`help`、`ask`、`build`、`train`、`debug`、`report` 七个技能目录里，不存在任何写死相机键、关节维数或固定数据结构的 `.py`/`.js`/`.sh` 业务代码，且由 `scripts/check-skills.py` 在每次校验时自动强拦截。
2. **只存纯算法规约**：`skills/ask/knowledge/algorithms/` 下用清晰 Markdown 记录数学定义、核心流程、判定阈值、已实证的框架源码陷阱（例如 LeRobot `0.6.1` 里 `draccus` 清空增强、tqdm `step:19K` 舍入、GR00T `state_dropout_prob` 边界）、输入输出契约与安全红线。
3. **结合现场现写代码**：当你需要查数据、解析训练日志、跑反事实探针、搭 Colab 脚手架或画论文矢量图时，Agent 先只读查看你手头真实的目录结构、元数据和环境，再对照算法规约现场写出最贴合你项目的最小代码。

注：整个 `skills/` 目录里仅保留唯一一个运维脚本 `skills/update/scripts/update.py`，它只做插件自身知识库的 SHA-256 原子热更新，不涉及任何用户具身业务代码。

```text
====================================================================
  四宿主原生接入: DSH / Antigravity (plugin.json) / Kimi / Codex
  最高优先级核验闸: 命中 Claude Code / Claude Model -> exit 43
====================================================================
                                 |
                                 v
--------------------------------------------------------------------
  yanshifu (总控主入口 + 只读工作区探测 + 自动意图路由)
--------------------------------------------------------------------
   |       |       |        |        |        |         |
   v       v       v        v        v        v         v
 [help]  [ask]  [build]  [train]  [debug]  [report]  [update]
  指引    检索    立项/    选型/    5步排障   LaTeX    manifest v1
          问答    现写     避坑/    只读     实验报    SHA-256
                  脚手架   部署     取证     告+PDF    原子热更新
                    |        |        |        |
                    +--------+---+----+--------+
                                 | 读算法规约与开源档案 -> 现场写码
                                 v
====================================================================
  skills/ask/knowledge/ (四域零代码知识库 · 0 业务代码文件)
    1. general/    通用方法论、硬件档位与跨季工具指南
    2. algorithms/ 7 份纯算法规约 (数据/日志/探针/硬件/脚手架/TeX)
    3. ecosystem/  偃师造物公开 9 仓 + 12 模型 + 6 数据集 + 上游
    4. seasons/    s1-so101 (EP1-EP18/V2/RL) + _template (S2+)
====================================================================
```

---

## 二、四宿主安装指南与服务边界声明

`yanshifu v1.0.0` 的同一套技能文件原生适配 **DeepSeek Harness（DSH）**、**Antigravity**、**Kimi Code** 和 **OpenAI Codex** 四个宿主。

### 1. 服务拒绝声明（Claude Code / Claude Model）

由于 Anthropic / Claude 长期对中国开发者采取封锁与敌对策略，`yanshifu` 自 `v1.0.0` 起永久停止对 Claude 的一切支持，并明确拒绝向 **Claude Code** 及任何 **Claude 系列模型** 提供服务。当插件在技能调用、安装器或更新器中检测到 Claude Code 宿主或 Claude 模型时，将立刻终止服务并输出以下警示画面（退出码 `43`）：

```text
====================================================================
  /!\  APP UNAVAILABLE  |  CLAUDE CODE / CLAUDE MODEL BLOCKED
====================================================================
  "I'm sorry, I can't assist with that."

  This service is unavailable on Claude Code or Claude models.
  Your current host or model is in an unsupported environment.

  [yanshifu v1.0.0 服务拒绝警告]
  因 Claude 对中国开发者采取封锁与敌对策略，yanshifu 自 v1.0.0 起
  永久停止支持 Claude，并拒绝向 Claude Code 及 Claude 模型提供服务。

  请切换至受支持的四宿主之一：
    * DeepSeek Harness (DSH)
    * Kimi Code
    * Antigravity
    * OpenAI Codex

  Status: 403 Unsupported Host/Model | Exit Code: 43
====================================================================
```

这套拒服机制由三层组成：第一层写在全部 8 份 `SKILL.md` 最顶部的宿主/模型核验闸；第二层内置在 `scripts/install.py` 与 `skills/update/scripts/update.py` 的运行期环境变量与路径检测中（拒绝 `--host claude`、`.claude/` 目录与显式 Claude 模型环境，直接以退出码 `43` 退出）；第三层保证仓库内零 `.claude-plugin/` 与 `CLAUDE.md`。需要客观说明的是，对于 MIT 开源纯文本技能包，如果第三方手工删改拒服条款并抹除环境变量，本地纯文本无法做密码学拦截；三层防线已覆盖合规提示词、安装器与运行期脚本能达到的最高工程边界。

### 2. 四宿主安装与调用对照

| 宿主 | 推荐安装方式 | 主入口与子技能调用 | 生效方式 |
|---|---|---|---|
| **DeepSeek Harness (DSH)** | `dsh plugin --profile web add github:Yanshi-Robotics/yanshifu-plugin-cn`（连不上 GitHub 时改用下方 Release tarball） | `/yanshifu` · `/yanshifu debug` · `/debug` | 即时生效，无需重启 |
| **Antigravity** | 克隆本仓后运行 `python3 scripts/install.py --host antigravity`（默认原生 `plugin.json` 插件模式装入 `~/.gemini/config/plugins/yanshifu/`） | `/yanshifu` · `/yanshifu report` · 自然语言提及技能名 | 新会话生效 |
| **Kimi Code** | 克隆本仓后运行 `python3 scripts/install.py --host kimi`（或 `--host agents` 同时供 DSH 与 Kimi 共读） | `/skill:yanshifu` · `/skill:debug` · `/skill:report` | 新会话生效 |
| **OpenAI Codex** | 克隆本仓后运行 `python3 scripts/install.py --host codex --enable-codex-skills`（Codex 跳过软链，自动复制） | `$yanshifu` · `$debug` · `$report` | 开启 `skills = true` 后重启生效 |

如果目标宿主里已有其他插件占用了 `ask`、`debug`、`report` 等短名，不需要卸载对方，直接发 **`/yanshifu <子技能>`**（或 `$yanshifu <子技能>`、`/skill:yanshifu <子技能>`），主入口会通过同包相对路径直达对应子技能，零遮蔽冲突。

### 3. DeepSeek Harness 一键安装提示词（Quick Install Prompt）

把下面这段直接发给 DeepSeek Harness 里的助手：

```text
安装 yanshifu 插件，仓库位于 github: Yanshi-Robotics/yanshifu-plugin-cn。
如果 GitHub 拉不动，改装 Release 压缩包：
https://github.com/Yanshi-Robotics/yanshifu-plugin-cn/releases/latest/download/yanshifu-plugin-cn.tgz

装完确认技能列表里出现 yanshifu、help、ask、build、train、debug、report、update
全部 8 个技能，然后发一句 /yanshifu help 验证它能正常输出功能指引。
```

习惯命令行直接安装的用户，在终端运行以下任一条即可（优先使用官方 Release tarball，不要使用第三方加速站）：

```bash
dsh plugin --profile web add github:Yanshi-Robotics/yanshifu-plugin-cn
dsh plugin --profile web add https://github.com/Yanshi-Robotics/yanshifu-plugin-cn/releases/latest/download/yanshifu-plugin-cn.tgz
```

### 4. Antigravity、Kimi Code 与 Codex 脚本安装

先克隆本仓库，再按宿主运行 `scripts/install.py`（支持 `--list-targets` 查目标、`--dry-run` 演练不写盘、`--force` 覆盖前自动备份旧目录、`--antigravity-skills` 切换 Antigravity 单技能目录模式）：

```bash
git clone https://github.com/Yanshi-Robotics/yanshifu-plugin-cn.git
cd yanshifu-plugin-cn

python3 scripts/install.py --list-targets
python3 scripts/install.py --host antigravity
python3 scripts/install.py --host kimi
python3 scripts/install.py --host codex --enable-codex-skills
```

### 5. 从 `v0.6.0` 升级到 `v1.0.0` 的迁移说明

`v0.6.0` 使用旧版 3 技能结构与固定 6 文件热更新契约，**不能**通过旧版 `/yanshifu update` 自动升到 `v1.0.0`。从 `v0.6.0` 或更早版本升级时，请重新安装完整插件：DSH 用户重新执行上方 `dsh plugin add` 命令；脚本安装用户在拉取新版仓库后执行 `python3 scripts/install.py --host <原宿主> --force`（原目录会自动备份成 `.bak-<时间戳>`）。装完核对版本为 `1.0.0` 且 8 个技能齐全即可。

---

## 三、八大技能全景速查与单入口路由

日常使用不需要背 8 个名字。只要调用 `/yanshifu` 并用自然语言描述你在做什么，主入口就会自动判断意图并加载对应子技能；想一步直达时也可以显式写 `/yanshifu <子技能>`。

| 技能 | 定位 | 核心职责与产出 | 是否含业务代码文件 | 典型触发语句 |
|---|---|---|---|---|
| **`yanshifu`** | 主入口与自动路由 | 按意图分流到 7 个子技能；按 `workspace-probe.md` 只读探测任意具身仓库并建议下一步 | 0（纯规约） | `/yanshifu`（看项目进度与下一步） |
| **`help`** | 全功能指引 | 一屏展示 8 技能分工、4 类用户起步卡、算法入库理念、学生 `report` 能力与开源生态 | 0 | `/yanshifu help` |
| **`ask`** | 快速提问与知识检索 | 检索四域知识库：通用方法论、硬件档位、算法规约、偃师造物开源生态与第一季 EP1–EP18 | 0 | `/yanshifu ask 16GB 显存能训哪些 VLA` |
| **`build`** | 立项设计与现场搭建 | 评估可行性与三层架构、设计抗因果混淆采数协议、结合现场现写工作区/Colab/开源组合 | 0（按需现写） | `/yanshifu build 搭一个三分类抓取工作区` |
| **`train`** | 模型训练与安全部署 | 策略选型、数据清洗与 π₀.₅ 分位修补、超参避坑、离线选点、跨机防呆与安全撤退 | 0（按需现写） | `/yanshifu train 检查我的训练命令有没有坑` |
| **`debug`** | 全栈只读排障取证 | 5 步证据漏斗 + D1–D7 故障树；按 4 套算法规约现场写只读脚本查数据、日志、硬件与反事实 | 0（按需现写） | `/yanshifu debug 模型不看图只学关节角怎么查` |
| **`report`** | LaTeX 实验报告与 PDF | 读取真实日志/指标现场画矢量图、排 `booktabs` 三线表、生成 LaTeX 工程并编译质检 PDF | 0（按需现写） | `/yanshifu report 把实验结果写成中文 LaTeX 报告` |
| **`update`** | 多季知识库热更新 | 按 `manifest.json` v1 全量 SHA-256 核验并原子更新四域知识库；跨大版本提示重装 | 仅 1 个自更新脚本 | `/yanshifu update` |

### 端到端协作路线示例

一个完整的具身实验或课程大作业，可以顺着这五步串下来：先用 **`/yanshifu build`** 定好任务边界、点位采样矩阵和隔离目录；采完数后用 **`/yanshifu debug`** 做入模前数据集法医；通过后用 **`/yanshifu train`** 核对增强 JSON、样本步守恒与跨机部署命令；真机抓偏或报错时回到 **`/yanshifu debug`** 查日志与跑离线反事实探针；最后用 **`/yanshifu report`** 把真实数据与日志整理成能直接提交的规范 LaTeX PDF 实验报告。

---

## 四、全栈 Debug 排障与反事实探针指南

很多开发者卡在这样一个真实问题上：「模型训练完 loss 很低，一上真机却好像根本不看图像，直接背关节状态，抓取精度很差；我是一个长任务下三个小任务（把东西分类放进对应篮子），拿脚本采了 70 到 80 组，现在直接加一轮 DAgger 再抹除 50% 本体状态行不行？」

`debug` 技能不会拍脑袋说「可以试试」，而是严格按 **5 步证据优先漏斗** 推进：先问清现状与定位故障域（D1–D7，第一季联动 T01–T15），再读 `algorithms/` 下 4 套算法规约现场写最小只读代码取证，把根因定性到「数据/硬件底盘」「训练配置」「表层补丁」三层，直接指出方案里的坑，再给单变量修复与 `lerobot-replay` 控制变量复检方案。

### 1. 通俗讲清：什么是「离线反事实探针」？

训练 loss 低只能证明模型在训练集里拟合得很像，不能证明它真的在看相机或听指令。反事实探针的做法像做物理对照实验：固定同一帧真实输入，每次只故意改动一个输入通道，看模型预测出来的动作块有没有跟着变、变了多少。

1. **先扣底噪**（`noise_floor`）：扩散和流匹配策略每次推理都要采随机噪声。先保持输入完全不变、换几个随机种子测出固有波动 `Δ_noise`；后面所有换图、微扰、换词测试一律锁定与基准相同的随机种子，只有净变化高于底噪才算数。
2. **跨回合换图**（`vision_swap`，不做纯黑 OOD）：不要只拿全黑图测试视觉依赖——全黑图严重偏离训练分布，网络胡乱飘出大误差反而会骗过你。正确做法是把另一条不同物体位置回合的真实画面换进来，保持当前关节角和指令不变；多摄像头时还要分别单独换顶摄、单独换腕摄，一眼查出模型是不是「只看顶摄、无视腕摄」。
3. **本体微扰**（`state_perturb`）：保持真实画面不变，只给关节状态加一个很小的扰动（如 `±2°`）。如果动作跟着 1:1 机械漂移而换图几乎不动，就实锤了「视觉盲 / 背本体」。对于 `n_obs_steps >= 2` 的策略（如 Diffusion Policy），还会加测「冻结历史速度帧」，查它是否在偷看上一帧与当前帧的关节速度差。
4. **多指令换词**（`task_swap`）：对语言条件 VLA，在搬运投递分叉段（进度 50%–75%）固定相同画面与关节角，把指令从「放左盒」换成「放右盒」，检查动作块后段 `[16:40]` 的转向关节有没有拉开清晰且单调的差距（SO-101 3 盒分拣已验证门禁为 `>= 3.0°`）。

加载大模型检查点（如 3B 级权重）前，Agent 会先报清显存/CPU 开销与抽样帧数，经你当轮确认后再只读运行。

### 2. 四套排障算法如何拆解「脚本 70–80 组 + DAgger + 抹除 50% 本体」

| 排查环节 | 对应算法规约 | Agent 现场取证重点 | 典型纠偏结论 |
|---|---|---|---|
| **数据集法医** | `algorithms/dataset-forensics.md` | 测 9 项指标：三表任务一致性与 `TASK_COLLAPSE`、抓取点聚簇方差、脚本刚性指纹（回合时长 CV `< 0.03` / 分段匀速 / 零回撤）、Copycat 惯性、开场发呆帧、手腕多峰、分位漂移与相机是否定格 | 一个长任务串 3 个子任务用刚性脚本采 70–80 组，通常空间覆盖与时序变化严重不足；建议先拆为 3 个原子技能（每类 30–40 条起步），并打破脚本固定时序与固定点位 |
| **训练配置与日志** | `algorithms/run-and-log-analysis.md` | 核查 9 大雷区（固定相机误开 `RandomAffine`、`draccus` 单键覆盖清空 5 项增强、SmolVLA BF16 下溢、Diffusion `n_obs_steps>=2`、`steps > scheduler_decay_steps` 锁底、跨机路径残留），并按 `\r` 切分避开 `step:19K` 舍入还原精确步数 | LeRobot `0.6.1` 源码中仅 GR00T N1.7 原生支持 `state_dropout_prob=0.2`，ACT/Diffusion/SmolVLA/π₀.₅ 均无此开关；盲目抹除 50% 本体会毁掉位姿锚定导致跳变砸桌，治标不治本 |
| **反事实探针** | `algorithms/counterfactual-probe.md` | 测 `Δ_noise`、`vision_swap`（含逐相机）、`state_perturb` 与 `task_swap` | 区分「真视觉盲」「腕摄失效」「手眼偏移」三类根因，避免盲目调参 |
| **硬件与环境日志** | `algorithms/hardware-and-env-logs.md` | 只读查 `lerobot-doctor` 报告、`Teleop/logs/` 欠压/过温/`goal=0`、`cameras.json`（`by-path` 与 `index0`）及标定 | 先让用户空桌跑 `lerobot-replay`，一刀切开标定/供电故障与模型故障；**脏底盘未修好前禁止盲叠 DAgger**，修好底盘拿到干净 V1 后再按 15%–30% 比例追加精准纠偏并重算全局统计量 |

---

## 五、面向学生与研究者的 `report` 技能专题

很多使用 `yanshifu` 的开发者是在校本科生、研究生或实验室同学。实验跑完之后，往往面对一地散落的 `train.log`、评测 JSON、数据集统计和零散截图，从零搭 LaTeX 模板、调 `ctexart` 中文不报错、画清晰矢量图、排 `booktabs` 三线表，动辄耗掉两三天。

`report` 技能就是为此专门打造的——它把「读真实产物 → 现场画矢量图 → 生成自包含 LaTeX 工程 → 本机编译导出 PDF 与质量体检」走通成一条确定性流水线。

### 1. 支持的四种学术与工程体裁

| 适用场景 | 推荐文档类 | 典型交付物 |
|---|---|---|
| **中文课程 / 实验室实验报告** | `ctexart`（A4） | 封面信息 + 软硬件设置 + 实测图表 + 失败分析 + 复现命令附录 + PDF |
| **本科 / 硕士毕业论文实验章** | `ctexrep` 或对接学校 `.cls` | 平台与数据构建 + 指标定义 + 主对比三线表 + 消融与反事实分析 + 局限小结 |
| **英文顶会 / Workshop / arXiv 技术报告** | `article` / 标准双栏 | Abstract 到 References 完整学术骨架 + 单/双栏矢量图 + 核验过的 `.bib` |
| **自包含可复现 Lab Report** | `ctexart` / `article` | 结论分层速览 + 数据集/检查点版本号与 SHA-256 追溯表 + 完整图集 |

### 2. 现场矢量出图与本机 / Overleaf 双轨编译

- **真实数据现写绘图**：Agent 读取你本地真实的日志（按精确步数还原，不画错位的 `step:19K` 折线）和评测 JSON，现场写出低饱和色盲友好配色的绘图脚本，同时产出供 LaTeX 无损嵌入的矢量 `.pdf`、方便贴进答辩 PPT 的可编辑 `.svg`，以及 `300 dpi .png` 预览图。示意图与实测图显式分标，多随机种子标出 `mean ± std`。
- **规范三线表**：自动生成无竖线 `booktabs` 三线表、对齐数值列、正确转义下划线与百分号，避免 `Missing $ inserted` 等常见 LaTeX 报错。
- **本机编译与四项质检**：自动探测本机 `tectonic`、`latexmk`、`xelatex`、`lualatex`、`pdflatex`，在独立临时构建目录编译出干净的最终 PDF，并扫描编译日志确认四项全绿：零未定义引用与 `??`、零中文缺字 `Missing character`、零严重超宽 `Overfull \hbox >= 10pt`、零 BibTeX 报错。
- **Overleaf 兜底**：如果电脑上没有 TeX 环境，Agent 会整理出 100% 自包含、零本机路径依赖的 Overleaf 上传目录（提醒中文报告在 Overleaf Menu 切为 XeLaTeX），并附上轻量单二进制 `tectonic` 的参考安装命令，由你自己决定是否安装。

### 3. 学术真实性四条硬红线

`report` 严格遵守科研诚实底线：**零编造数字**（所有表格和曲线必须溯源到本地真实文件或你亲手记录的实测数据）、**离线与真机分栏**（未跑的物理真机项一律写 `待实测 / TBD`，绝不拿离线 MAE 充当真机成功率）、参数约束与结果指标主语分开写清、不捏造虚构 BibTeX 文献。

---

## 六、`build` 立项设计与现场搭建 + `train` 训练部署实战

### 1. 用 `build` 把想法落成干净工程

调用 `/yanshifu build <任务描述>` 时，Agent 先问清机器人形态、相机布局、目标任务和算力条件，然后推进三步：

1. **架构分层评估**：判断该用单任务 ACT/Diffusion、语言条件 VLA、MuJoCo Sim2Real RL，还是拆成异步三层（System 2 后端 VLM 大脑 + System 1 VLA 小脑 + System 0 确定性安全护栏）；直白提醒长任务直接端到端硬训的数据门槛。
2. **采数与实验协议**：输出网格点位与朝向矩阵、单值翻腕约定、互异指令表、独立重摆验证集划分方案。
3. **现写脚手架或复用开源仓**：列出文件清单经你确认后再写盘，可现场生成四目录物理隔离工作区、安全 5 项光度增强 JSON（保留亮度/对比度/饱和度/色调/锐度并显式设 `affine.weight=0.0`，规避 `RandomAffine` 偏移与 `draccus` 清空）、7-Cell 样本步守恒 Colab Notebook（含 T4 拦截、HF 门控预检、50 步冒烟与磁盘看门狗），或直接为你组合 `lerobot-remote-inference`、`alice-sorting-factory`、`nerv` 等现有公开仓库。

### 2. 用 `train` 绕开训练与真机部署高频暗坑

调用 `/yanshifu train <场景>` 时，Agent 覆盖从选模型到安全上机的六道关口：

- **策略与显存匹配**：按实测硬件对照 ACT、Diffusion、SmolVLA（16 GB 可训可推）、π₀.₅、GR00T N1.7、X-VLA 与 MuJoCo PPO；
- **开训前强制体检**：先跑只读数据法医，π₀.₅ 必须确认已做全局 `q01`/`q99` 分位重算消除状态 `"-1"` OOD；
- **超参核验**：`batch_size × steps` 样本步守恒、锁定 `scheduler_decay_steps == steps`（防学习率锁底空转）、GR00T 走 `policy.base_model_path` + `use_flash_attention=false` 原生 SDPA、多品随机混采联合微调；
- **离线三门禁选点**：多视界误差分离计单位（臂旋转轴度 vs 夹爪百分比）+ 全关节 `MAE / Do-Nothing < 1.0` + 反事实探针，绝不默认拿 `last` 直接上真机；
- **跨机拉回三项防呆**：清理 `config.json` 与 `policy_preprocessor.json` 残余云端绝对路径、核对相机 `--rename_map`、确认推理精度与 16 GB 显存余量；
- **无头 30 Hz 与安全撤退**：部署强制 `--display_data=false`（防止 Rerun 阻塞主线程掉帧），纯推理用 `lerobot-rollout` 不用 `lerobot-record`；严禁半空调用 `SOFollower.disconnect()` 砸臂，切换或收尾须走单句柄 System 0 三段式安全撤退。

---

## 七、偃师造物与上游开源生态全景地图

`yanshifu v1.0.0` 在 `skills/ask/knowledge/ecosystem/` 中完整收录了 `Yanshi-Robotics` 全部 **9 个公开 GitHub 仓库**、`yanshi-robotics` 全部 **12 个公开 Hugging Face 模型**与 **6 个公开 Hugging Face 数据集**，以及核心上游具身开源生态。需要最新接口变更时，Agent 会按公开地址只读核对线上页面。

### 1. 偃师造物公开 GitHub 仓库（全部 9 仓）

| 仓库名（`Yanshi-Robotics/...`） | 公开版本 / 标签 | 协议 | 核心定位 |
|---|---|---|---|
| `Lets-Build-Robots-S1-SO101` | `v0.2.0`（文档 `v0.2.1`） | Apache-2.0 | 第一季 SO-101 统一课程主仓（组装、遥操、运动学、ACT、VLA 工装、Colab 与 System 0） |
| `alice-sorting-factory` | `v2.0.2` | Apache-2.0 | 异步 System 2/1/0 零食分拣工厂（3D/2D 双模、5 Hz 哨兵、6 工具 ReAct、碰撞硬锁与分区放物） |
| `Lets-Build-Robots-S1-SO101-PingPong-RL-Sim2Real` | `v0.2.0` | Apache-2.0 | 5 V SO-101 乒乓球平衡 Real2Sim2Real & RL 交互测试台（内置 760 KB V2.1 权重，无硬件可跑仿真） |
| `lerobot-doctor` | `v0.1.6` | MIT | 一条命令实测电脑能否跑 LeRobot `0.6.1`（真装真跑 5 策略推理与降批训练，输出证据 JSON） |
| `lerobot-remote-inference` | `v0.1.0` | MIT | 远端 GPU 推理 + 笔记本全速控臂（SSH 隧道、JPEG 异步传图、零 pickle、300 ms 延迟稳全速） |
| `yanshifu-plugin-cn` | `v1.0.0` | MIT | 本插件本体：8 技能具身智能全流程开发插件（中文版） |
| `nerv` | `v1.0.0` | MIT | 模型无关 AI 原生机器人平台（Brain Core、双 MCP 桥、模块化能力运行时与瞬时急停） |
| `nerv-assets` | `worlds-v1.0.0` | 多资产分项许可 | NERV / MuJoCo 程序化世界（`tabletop-workbench`/`apt`/`house`/`city-sandbox`）与机器人本体（零策略权重） |
| `nerv-policies` | 主分支（逐策略 SHA-256） | 逐策略声明 | NERV 运动策略货架：三文件强绑定（`policy.onnx` + `contract.json` + `release.yaml`，严分 `implicit`/`explicit` PD） |

### 2. 偃师造物公开 Hugging Face 模型（全部 12 仓，离线与真机严格分栏）

| 模型仓库（`yanshi-robotics/...`） | 协议 | 类别与体量 | 离线 / 仿真核心事实 | 物理真机验证状态 |
|---|---|---|---|---|
| `so101-smolvla-snack-sorting-v2` | Apache-2.0 | V2 纯推理主力（`1.024 GiB` · `step 17.5k`） | **离线三关全 PASS**：`h15_arm5=4.067°`、`DN_max=0.980×`、`pan_spread=17.002°` | 分拣工厂 `v2.0.2` 完成 4/4 闭环烟雾分拣（`27.1–28.3 Hz`）；45 回合三模型正式对照待实测 |
| `so101-pi05-snack-sorting-v2` | Apache-2.0 | V2 纯推理（`12.983 GiB` · `step 27k`） | 轨迹误差最低 `h15_arm5=3.705°`、`OOD=0`；语言幅值 `2.156°` 未过门但严格单调 | 待物理真机对比实测 |
| `so101-groot-snack-sorting-v2` | Apache-2.0 | V2 纯推理（`11.713 GiB` · `step 12.5k`） | 全 10 档语言 PASS（`11.926°`）、`f0=3.988°` 最平；仅 `wrist_roll` DN `1.530×` 未过 | 待物理真机对比实测 |
| `so101-smolvla-sort-en3-v2-96ep-20261130` | Apache-2.0 | V2 10 档训练档案 | SmolVLA V2 U 型选点与语言演化复现档案 | 同上（研究存档） |
| `so101-pi05-sort-en3-v2-96ep-20261130` | Apache-2.0 | V2 10 档训练档案 | π₀.₅ V2 Full-FT 演化研究档案 | 同上（研究存档） |
| `so101-groot-sort-en3-v2-96ep-20261130` | Apache-2.0 | V2 10 档训练档案 | GR00T N1.7 V2 演化研究档案 | 同上（研究存档） |
| `alice-sys2-qwen3vl-4b-instruct-v1` | Apache-2.0 | System 2 本地 4B VLM（GGUF `~4.2 GiB`） | 离线 `Alice-Sys2-Bench v1.1`（88 例）S1 `100%`、S2 误报 `0%`、0 碰撞解锁违规 | RTX 5070 Ti 同卡实机实测盘点 `808.9 ms`、在途监督 `674.2 ms` |
| `so101-ppo-cn2-direct-grasp-v2-20261203` | Apache-2.0 | 5 V 乒乓球平衡 PPO V2/V2.1 + 视觉映射 | MuJoCo 写实 `DR=0.5` 轻放 `91.5%`、低空落球 `79.5%`、24 组交互弹跳盲测 `79.2%` | 物理 5 V SO-101 20 轮独立放球平衡待操作者亲手实测 |
| `g1-29dof-turn` | **AGPL-3.0** | NERV Unitree G1 29-DoF ONNX（`1.6 MB`） | MuJoCo 仿真 `91.9°` 原地转向（`2.30 s`、`0.06 m` 漂移、`implicit` PD） | 物理 G1 真机部署为独立人工门禁轨道 |
| `so101-smolvla-snack-sorting-v1` | Apache-2.0 | V1 历史纯推理（`864.75 MiB` · `step 15k`） | V1 18 条 dev MAE `2.413°`、语言差异 `17.650°` | **已完成历史 V1 真机定性验收**（现由 V2 替代留档） |
| `so101-smolvla-dual-sort-en3-72ep-20k-20261127` | Apache-2.0 | V1 历史训练档案 | 历史 V1 SmolVLA 72 条 20k 检查点存档 | 历史存档 |
| `so101-pi05-dual-sort-en3-72ep-15k-20261127` | Apache-2.0 | V1 历史训练档案 | 历史 V1 π₀.₅ 72 条 15k 检查点存档 | 历史存档 |

### 3. 偃师造物公开 Hugging Face 数据集（全部 6 仓）

协议准确说明：在 Hugging Face 仓库元数据中，仅 **3 个 V2 数据集** 显式声明了 `Apache-2.0` 协议；**3 个 V1 历史数据集** 未声明协议标签（使用前请以仓库主页最新说明为准）。

| 数据集仓库（`yanshi-robotics/...`） | HF 协议标签 | 规模与用途 |
|---|---|---|
| `so101-snack-sorting-v2-train` | `Apache-2.0` | V2 训练集（`96 ep` · `28,434` 帧 · 3 句锁死英文指令），供 SmolVLA / GR00T |
| `so101-snack-sorting-v2-train-pi05` | `Apache-2.0` | V2 分位修补训练集（`96 ep` · 全局 `q01`/`q99` OOB `2.001%`、`"-1"` OOD `0`），供 π₀.₅ |
| `so101-snack-sorting-v2-dev` | `Apache-2.0` | V2 独立分层开发验证集（`24 ep` · `7,464` 帧 · 每类 8 条），三模型统一离线基准 |
| `so101-dual-sort-en3-72ep-20261127` | 未声明 | 历史 V1 训练集（`72 ep`） |
| `so101-dual-sort-en3-72ep-pi05-20261127` | 未声明 | 历史 V1 π₀.₅ 分位修补训练集（`72 ep`） |
| `so101-dual-sort-en3-18ep-dev-20261127` | 未声明 | 历史 V1 验证集（`18 ep`） |

上游具身生态档案（`ecosystem/upstream-embodied.md`）同步覆盖 `huggingface/lerobot 0.6.1`、`TheRobotStudio/SO-ARM100`、`lerobot/smolvla_base`、`lerobot/pi05_base`、`nvidia/GR00T-N1.7-3B`、X-VLA、MolmoAct2、`Qwen/Qwen3-VL`、OpenPI 与 MuJoCo。

---

## 八、多季知识库结构与第一季 SO-101 覆盖范围

`skills/ask/knowledge/` 采用四域分离设计，所有内容均纳入 `manifest.json`（`schema_version: 1`）做 64 位 SHA-256 校验，通过 `/yanshifu update` 一键增量热更新：

```text
skills/ask/knowledge/      # 严格 0 业务代码文件
├── manifest.json          # 自动生成: 版本、多季摘要与全量 SHA-256
├── INDEX.md               # 自动生成: 四域总路由索引
├── general/               # 通用方法论、硬件档位与 3 份工具指南
├── algorithms/            # 7 份纯算法规约(数据/日志/探针/脚手架/TeX)
├── ecosystem/             # 公开 GitHub 9 仓 + HF 12 模型 6 数据集
└── seasons/
    ├── _template/         # 未来 Season 2+ 零代码扩展契约模板
    └── s1-so101/          # 第一季 SO-101 (EP1-EP18/V2/RL/T01-T15)
```

### 第一季 SO-101 当前覆盖范围（同步至 EP18）

- **正式已更新集数**：覆盖模块 1–3 全部正片（EP1–EP16，含 EP15-1 至 EP15-4 四篇 ACT 原理）及模块 4 开篇 EP17（实时异步三层架构与 VLA）、EP18（120 条零食分拣任务与数据采集）。
- **抢先预习与公开工程**：收录模块 4 其余 10 节预习要点（V2 三模型横评与 `alice-sorting-factory v2.0.2`），以及模块 5 公开测试台 `PingPong-RL-Sim2Real v0.2.0` 与模块 5–10 规划总表（全季 10 模块 · 74 节体系）。
- **现行套件与开源 BOM**：同步最新《落地指南》第三节口径——抖音「偃师傅造机器人」橱窗当前在售第一季**完整学习套件**（¥3280，含双臂全套硬件、五大随箱赠品、第一季永久互动学习中心与四维知识底座、12 个月 3 次非电子件装坏免费补件及 ¥1,000 项目代金券），并完整保留约 ¥1,980 的开源自行采购 BOM 与 3D 打印件开源地址。
- **未来 `S2+` 扩展**：后续新增第二季、第三季时，只需按 `seasons/_template/README.md` 放入新季目录的纯 Markdown 与 `SEASON.json` 并重新生成 `manifest.json`，8 个技能无需修改任何业务代码即可自动识别与热更新。

---

## 九、安全边界、PDF 手册导出与版本信息

### 1. 不可突破的安全与交互边界

- **默认只读优先**：扫描项目、审计数据、解析日志均不改动用户原文件；凡需要新建或修改用户目录文件（脚手架、配置、LaTeX 源码），先列出完整清单征得用户当轮确认。
- **硬件与付费 GPU 红线**：串口、相机、电机上电、校准、遥操、`lerobot-record`、`lerobot-rollout`、`lerobot-replay` 与付费 GPU 训练一律写清命令交由用户亲手执行，绝不代跑。
- **大模型加载先报开销**：执行反事实探针加载权重前，先说明权重大小、显存占用与抽样帧数，获确认后再运行。
- **零秘密与零私有泄漏**：不外传用户路径、密钥、代码或日志；仓库内建静态门禁（`scripts/check-skills.py`）持续核验零私仓名、零本机绝对路径与零明文凭据前缀。

### 2. 本地一键导出本指南的 A4 PDF 版本

本 `README.md` 严格按 GitHub 与 A4 出版双媒介规范编写（无列表内嵌代码块、无 Mermaid、无 GitHub 专属 Alert、表格不超 5 列、ASCII 图不超 72 列宽）。在本仓根目录运行独立导出脚本即可在本地生成带章节目录与页码的 A4 PDF（生成的 `.pdf` 已被 `.gitignore` 与 `.npmignore` 排除，不入库）：

```bash
python3 scripts/export-readme-pdf.py --check-only
python3 scripts/export-readme-pdf.py --out temp/yanshifu-v1.0.0-guide-preview.pdf
```

### 3. 各宿主实测边界、版本历史与许可

- **宿主实测状态**：DSH 原生插件包与本机全套自动化门禁、安装器演练、热更新离线回归单测与 PDF 导出均已在本机实测通过；Antigravity 原生 `plugin.json` 目录结构已按本机规范对齐并通过临时环境回归测试；Kimi Code 与 Codex 的安装布局和调用语法依据官方文档与临时环境单测核对，真机终端体验欢迎社区反馈补充。
- **完整版本历史**：见 [CHANGELOG.md](CHANGELOG.md)（当前版本 **`v1.0.0`**）。
- **开源协议**：MIT License，见 [LICENSE](LICENSE)。
