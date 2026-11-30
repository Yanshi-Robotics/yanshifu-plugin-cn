# yanshifu

[![DeepSeek Harness 插件包](https://img.shields.io/badge/dsh-plugin-bundle-blue)](#快速开始)
[![Node](https://img.shields.io/badge/node-%5E22.19%20%7C%7C%20%3E%3D24-lightgrey)](package.json)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

> **English** — This repository is the Chinese edition, written for Chinese-speaking users; the plugin answers in Chinese. The English edition is `Yanshi-Robotics/yanshifu-plugin`. It is coming soon and is not open yet.

一个 DeepSeek Harness 技能包，装上**三个技能**：`/yanshifu` 是陪你把《一起手搓机器人》第一季 SO-101（覆盖 EP1–EP16 与模块 4 VLA 预习）做出来的开发搭子，`/yanshifu ask`（或 `/ask`）速查资料、第三代套件、全季 10 模块目录与排障表，`/yanshifu update`（或 `/update`）把资料快照更新到最新一集。

## 这是什么

跟着《一起手搓机器人》第一季做 SO-101，卡点很少是「不知道那句话怎么念」，多半是「我这台机器现在这一步过不去」。所以这个插件分三块：

**`yanshifu` · 机器人开发增强**。加载后先做三件事：问清你的课程仓 clone 在哪个目录（确认过的路径记在 `~/.yanshifu/project.json`，下次直接拿出来问你是不是还在那儿）；用只读探针扫一遍你的项目，看环境、校准、遥操日志、相机配置、ACT/VLA 数据集、训练产物、Colab 模板和同级 `alice-sorting-factory`，判断你做到哪一步；然后报一句「你现在大概在某阶段，下一步是这个，要不要现在做」。之后它按你实际卡住的地方干活：读日志、跑不碰硬件的离线自检/审计/选点程序（`tests/`、`ACT-1-Pick/offline_eval.py`、`VLA/collection/audit_dataset.py`、`VLA/evaluation/eval_dev_and_probe.py`、`VLA/rollout/safe_episode_runner.py --mock`）、把要跑的命令写清楚交给你。碰真实硬件的命令（开相机、占串口、给电机上电、真机推理）它只写不跑，那是你的手。

**`ask` · 资料速查**。覆盖四份资料正本快照与四份结构化速查参考：第三代三档套件（808 / 2180 / 3280 元）与开源自行采购 BOM、三种舵机后缀怎么分、电脑够不够跑五个模型（ACT / SmolVLA / π₀ / π₀.₅ / GR00T N1.7）、10 模块 · 74 节全季目录、EP1–EP16 操作与 ACT 原理、模块 4 VLA 抢先预习（SmolVLA / π₀.₅ / GR00T N1.7 + 数据清洗 + 跨显存训练 + 无头部署与 System 0 安全撤退 + 零食分拣工厂）、以及 T01–T15 硬件与 VLA 排障速查。

**`update` · 资料更新**。比较资料版本号与完整集号，支持 EP15-4 这样的分集，也能识别同一集的资料修订；落后就原子替换 `skills/ask/knowledge/` 中的 6 份知识文件，查不到或版本冲突时会说明原因。

```text
/yanshifu                             看你做到哪一步，下一步做什么
/yanshifu ask 第三代三档套件怎么选      查四份资料与速查参考（等价于 /ask ...）
/yanshifu update                      把资料更新到最新一集（等价于 /update）
```

它手边有三个来源：**你的项目**、**偃师傅公开仓与权重**（`Lets-Build-Robots-S1-SO101`、`alice-sorting-factory`、`lerobot-doctor`、`lerobot-remote-inference` 以及 Hugging Face 公开推理权重 `yanshi-robotics/so101-smolvla-snack-sorting-v1`）、以及**四份速查资料 + 四份结构化参考**。

答案用中文，因为资料和读者都是中文的。插件本身不含宿主代码，只挂技能目录。

## v0.6.0：更新至 EP16、10 模块新目录、第三代三档套件与模块 4 VLA 预习全集

- **正文快照同步至 EP16 + 模块 4 VLA 预习**：补齐 EP15-3（ACT 网络结构）、EP15-4（ACT 机器人控制）、EP16（ACT 预训练与新机位微调）及第八章完整 VLA 预习资料；`SOURCES.md` 记录 `latest_episode: 16`、`bundle_version: 0.6.0`（兼容旧版 `/yanshifu update` 的 6 文件契约）。
- **第三代小店全面同步**：升级为 808 元基础套件 / 2180 元标准套件 / 3280 元完整学习套件 + 五大随箱赠品 + 开源自行采购 BOM，同步第三代数字权益（787 条知识笔记、190 篇中英双语论文精读、128 张前沿研究看板、知识库与工具库 11 类 39 个条目）与 12 个月 3 次非电子件免费补件边界。
- **新增 3 份高密度参考速查**（`skills/ask/references/`）：
  - `curriculum-catalog.md`：全季 10 模块 · 74 节体系（含全季压轴 SO-101 智能下棋机器人），严格区分已更新 / 预习资料 / 计划中。
  - `vla-preview-cheatsheet.md`：SmolVLA / π₀.₅ / GR00T N1.7 全景对比、3 句锁死英文指令、四目录物理隔离、6 关审计与 π₀.₅ 全局分位修复、跨显存样本步守恒表、4 份 Colab 模板、离线 10 步 ODE + `[16:40]` 反事实语言探针、System 0 零掉力矩安全撤退与 `alice-sorting-factory` 架构速查。
  - `troubleshooting.md`：五步排障顺序 + T01–T10 硬件环境排障 + T11–T15 VLA 高频排障。
- **硬件诊断与项目探针升级**：`hardware-check.md` 新增 GR00T N1.7 与单卡 16 GB 全栈显存预算；`project-scan.py` 支持 3 层嵌套 VLA 数据集、`VLA/` 工装与 `notebooks/` 模板、本地 VLA 策略包及同级 `alice-sorting-factory/` 只读识别。

从 v0.5.0 或更早版本升级，**请重新安装一次完整插件**。`/yanshifu update` 只替换 `skills/ask/knowledge/` 中的 6 份资料文件，不会自动新增 `references/` 速查文件、更新技能规则或升级 `project-scan.py`。

按下方安装提示词重新安装后，核对包版本为 `0.6.0`，技能列表有 `yanshifu`、`ask`、`update`，正片资料进度为 `EP16`（另含模块 4 VLA 预习资料）。使用本仓安装脚本的用户，可在新版仓库中运行 `python3 scripts/install.py --host <原宿主> --force`；原技能目录会先备份。

## Quick Install Prompt · 安装用的提示词

把下面这段发给 DeepSeek Harness 里的助手，剩下的它做：

```text
安装 yanshifu 插件，插件位于 github: Yanshi-Robotics/yanshifu-plugin-cn 中，参照要求直接安装。

如果 github 拉不动，改装 release tarball：
https://github.com/Yanshi-Robotics/yanshifu-plugin-cn/releases/latest/download/yanshifu-plugin-cn.tgz

装完确认技能列表里出现 yanshifu、ask、update 三个技能，然后发一句 /yanshifu：
它应该先问你课程仓在哪个目录，报出你做到第几步，再问下一步要不要现在做。
```

最后那句别删。这套流程真正会翻车的地方，是插件报「装好了」但技能列表里根本没有它；最后那句就是让助手先证明技能答得出来，再说装完了。

它背后就一条命令 `dsh plugin --profile web add <来源>`：装包、同时把这个包选成 bundle，不用手工改任何配置文件，这个插件也不需要重启。想自己动手就看下面的「快速开始」。

## 在别的宿主上用

同一套技能文件（`skills/` 下那三个目录）在三个宿主上都能装，不需要改内容：

| 宿主 | 装法 | 叫起来 |
|---|---|---|
| **DSH** | `dsh plugin --profile web add github:Yanshi-Robotics/yanshifu-plugin-cn`，或本节的提示词 | `/yanshifu`、`/ask`、`/update` |
| **Codex** | 让它用自带的 skill-installer 从这个仓装：`scripts/install-skill-from-github.py --repo Yanshi-Robotics/yanshifu-plugin-cn --path skills/yanshifu skills/ask skills/update`；或克隆本仓后跑 `python3 scripts/install.py --host codex` | `$yanshifu`、`$ask`、`$update` |
| **Kimi** | 克隆本仓后跑 `python3 scripts/install.py --host kimi`（或 `--host agents`，那个根 DSH 与 Kimi 都读） | `/skill:yanshifu`、`/skill:ask`、`/skill:update` |

两个宿主的额外条件，装之前先知道：

- **Codex 的 skills 是实验特性，默认关着**。要在 `~/.codex/config.toml` 的 `[features]` 下加 `skills = true` 再重启；`install.py --host codex --enable-codex-skills` 可以替你改（改前备份 `config.toml`）。它还**跳过符号链接**，所以给它装的时候一律是复制，不是软链。
- Codex 只读 `~/.codex/skills/`，不读 `~/.agents/skills/`；Kimi 与 DSH 两个根都读，所以 `--host agents` 一次能顶两个。

`install.py` 的别开关：`--list-targets` 看准备装到哪、`--dry-run` 演练、`--force` 覆盖已存在的（旧的先备份成 `.bak-<时间戳>`）、`--link` 用软链（Codex 会退回复制）。

> 验证范围：这里只有 DSH 这条路是作者实测过的（本机 DSH 跑通）；Codex 与 Kimi 的装法与叫法照各自的官方文档写，作者还没在真机上验过。谁先验了谁改这一行。

## 快速开始

自己装：Web 侧栏 **Plugins** 页里 **Add plugin**，把仓库填进去，装完启用；或者命令行：

```bash
dsh plugin --profile web add github:Yanshi-Robotics/yanshifu-plugin-cn
```

机器上要有 `git`，包是直接从仓库拉的。**GitHub 慢或者连不上的话**，改装 release 里的 tarball：

```bash
dsh plugin --profile web add https://github.com/Yanshi-Robotics/yanshifu-plugin-cn/releases/latest/download/yanshifu-plugin-cn.tgz
```

优先用这条，别用第三方的 GitHub 加速站。这个仓以 `-cn` 结尾，专门给中文用户。

然后直接用，带不带斜杠都行：

```text
/yanshifu                                  看项目、报进度、给下一步
/yanshifu ask 第三代三档套件有什么区别        查第三代套件与 BOM
/ask 我这台电脑够不够跑 GR00T N1.7           只读探测本机硬件并对照五模型
/ask 模块 4 VLA 怎么采集清洗和训练           查 VLA 抢先预习全流程
```

## 它能干什么

**`yanshifu`（开发增强）**

- **你现在该做什么**：只读扫描项目产物（含 EP1–EP16、VLA 工装/数据集/策略包与同级 `alice-sorting-factory`），报阶段与下一步。
- **报错怎么查**：先读最新日志与报错原文，再结合 T01–T15 硬件/VLA 排障表给出定位，不靠猜。
- **ACT 与 VLA 离线体检**：检查 `meta/info.json`、运行 `ACT-1-Pick/offline_eval.py`、`VLA/collection/audit_dataset.py`（6 关硬熔断）、`VLA/evaluation/eval_dev_and_probe.py`（10 步 ODE + `[16:40]` 反事实语言探针）以及 `VLA/rollout/safe_episode_runner.py --mock`（System 0 零掉力矩撤退自检）。
- **云端训练与环境**：指 `lerobot-doctor` 一键体检、统一主仓 `notebooks/` 下 4 份 Colab 模板与 `lerobot-remote-inference`。

**`ask`（资料速查）**

- **第三代套件与 BOM**：808 / 2180 / 3280 元三档对比、五大随箱赠品、开源自行采购 BOM 与三种舵机后缀区分。
- **电脑够不够**：只读探测本机硬件，对照四档与五模型（ACT / SmolVLA / π₀ / π₀.₅ / GR00T N1.7）显存与云端算力要求。
- **10 模块 · 74 节全季目录**：清晰区分已更新（EP1–EP16）、抢先预习（模块 4）与后续计划（模块 5–10，压轴 SO-101 智能下棋机器人）。
- **模块 4 VLA 预习全集**：三模型架构与基座 ID、3 句锁死英文指令、四目录隔离、π₀.₅ 全局分位修复、禁用 `RandomAffine`、跨显存样本步守恒表、无头部署与四段排障、以及 `alice-sorting-factory` 架构概览。
- **自助排障速查**：五步标准顺序 + T01–T15 硬件、环境与 VLA 排障对照表。
- **把资料更新到最新**（`update`）：比对本地与最新已发布版本，落后就原子替换 6 份知识文件。

**两半都守的规矩**：碰真实硬件的命令只写清楚交给你亲自执行，自己不代跑；未实测的三模型 36 回合对比与工厂压测如实标明「待实测回填」，绝不编造数据；范围之外（成本利润、供应商采购、橱窗运营、Season 2 及以后、其他机器人）直说不在范围内。

## 项目进度怎么读的

`skills/yanshifu/scripts/project-scan.py` 只看文件状态——不开设备、不碰串口与相机、不执行你仓里的程序：

| 产物 | 说明你做到了 |
|---|---|
| `.venv/` | EP3：环境装好了 |
| `calibration/follower` 与 `calibration/leader` | EP6：两条臂校准过 |
| `Teleop/logs/` 里有日志 | EP7：跑过遥操与诊断 |
| `models/so101/` | EP8：笛卡尔控制要用的臂模型下好了 |
| `Cartesian/gamepad_map.json` | EP9：手柄配过 |
| `cameras.json` | EP11：双摄配好、方向定过 |
| `datasets/`（按 `meta/info.json` 认） | EP12：录过数据 |
| `outputs/train/*/checkpoints/` | EP13–EP16：ACT 训练、验收或新机位微调 |
| `VLA/`、`notebooks/*.ipynb`、`datasets/vla/` | 模块 4 预习：VLA 数据采集、6 关审计与训练准备 |
| `policies/` / VLA 训练输出 / 同级 `alice-sorting-factory/` | 模块 4 预习：VLA 离线选点、安全部署与分拣工厂联调 |

数据集只按 `meta/info.json` 认（支持 3 层嵌套兼容 `datasets/vla/snack_sorting/sort_train`），绝不把 LeRobot 缓存里的 `calibration`、`videos` 误判成已录数据。

## 里面是什么

```text
skills/
├── yanshifu/                       机器人开发增强（/yanshifu）
│   ├── SKILL.md                    开工三步、能做什么、来源与边界、进度判据
│   └── scripts/
│       └── project-scan.py         找项目目录 / 扫 EP1–EP16 与 VLA 进度 / 记住路径（只读不碰硬件）
├── ask/                            资料速查（/yanshifu ask、/ask）
│   ├── SKILL.md                    人设、知识边界、路由、第三代套件与口吻
│   ├── knowledge/                  四份资料正文快照 + 自动生成的索引与出处（6 文件契约）
│   │   ├── INDEX.md
│   │   ├── SOURCES.md              随包版本 / 同步时间 / 最新正片集号
│   │   └── so101-guide.md · pc-checkup.md · github-signup.md · dsh-install.md
│   └── references/
│       ├── hardware-check.md       三系统只读硬件探测 + 五模型（含 GR00T N1.7）显存判据
│       ├── curriculum-catalog.md   全季 10 模块 · 74 节目录（已更新 / 预习 / 计划中）
│       ├── vla-preview-cheatsheet.md 模块 4 VLA 预习全集速查
│       └── troubleshooting.md      五步顺序 + T01–T15 硬件/环境/VLA 排障表
└── update/                         资料更新（/yanshifu update、/update）
    ├── SKILL.md                    查最新一集 → 比对本地 → 落后就装
    └── scripts/
        └── update.py               三源探测 + 逐文件原子替换（只动本技能自己的目录）
```

`cordis.patch.yml` 挂的是 `@deepseek-ai/dsh-skill-filesystem`，把 `bundledSkillDir` 指向包内的 `skills/`，三个技能一起注册，整个插件没有宿主逻辑。

## 资料怎么更新

包里的四份正文是**快照**，`SOURCES.md` 头部记着随包版本、同步时间与最新正片集号。学员侧运行 `/yanshifu update` 即可比对并原子替换 `knowledge/` 中的 6 份文件；新增 `references/` 或技能规则升级需要按上方说明重新安装新版插件。

## 已知限制

- 知识是快照，出新一集需要发布新版；助手会明确报出当前收录到的正片集数与同步时间。
- 不打包图片和 PDF，需要看图时会指出资料对应章节。
- 只答中文。
- 后两个技能叫 `ask` 与 `update`，若与别的插件同名，用 `/yanshifu ask`、`/yanshifu update` 可精确指定。
- **默认只读**：不改仓里文件，不代跑任何碰真实硬件的命令。
- 进度探针 `project-scan.py` 需要 `python3`（3.10+），只读文件状态并把推断交回给你确认；确认路径保存在 `~/.yanshifu/project.json`，可随时 `project-scan.py forget`。

## 许可证

MIT，见 [LICENSE](LICENSE)。
