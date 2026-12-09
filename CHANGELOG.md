# 更新日志（Changelog）

本文件记录 `yanshifu-plugin-cn` 的公开版本变更，遵循 [Keep a Changelog 1.1.0](https://keepachangelog.com/zh-CN/1.1.0/) 与 [Semantic Versioning 2.0.0](https://semver.org/lang/zh-CN/)。

## [1.0.0] - 2026-12-10

`v1.0.0` 是一次面向具身智能全流程开发的架构大版本升级。插件从旧版「第一季 SO-101 单季伴学（3 技能）」扩展为「立项设计、现场搭建、训练部署、全栈排障、LaTeX 实验报告与多季知识库（8 技能）」通用开发插件。

### 核心理念与架构变更

- **算法入库、代码现写**：
  - 知识库（`skills/ask/knowledge/`）与 7 个任务技能（`yanshifu`、`help`、`ask`、`build`、`train`、`debug`、`report`）内零业务代码文件，所有算法以纯 Markdown 规约沉淀于 `skills/ask/knowledge/algorithms/`；
  - 退役旧版强绑定第一季课程仓的 `skills/yanshifu/scripts/project-scan.py`，升级为通用只读工作区探测规约 `algorithms/workspace-probe.md`；
  - `skills/` 下仅保留插件自身热更新运维脚本 `skills/update/scripts/update.py`，并由 `scripts/check-skills.py` 自动强门禁守护。
- **四域可扩展知识库**：重构旧版扁平 `knowledge/` 与 `references/` 为 `general/`、`algorithms/`、`ecosystem/`、`seasons/` 四域结构；引入 `skills/ask/knowledge/manifest.json`（`schema_version: 1`、`compat_major: 1`）与 `scripts/build-manifest.py`；新增 `seasons/_template/` 供未来 `S2+` 零代码扩展。

### 新增内容

- **8 技能闭环与路由**：
  - 保留并升级 `yanshifu`（总控入口与自动路由）、`ask`（四域知识库检索）、`update`（`manifest.json` v1 原子热更新）；
  - 新增 `help`（全功能指引与四类用户起步卡）；
  - 新增 `build`（立项拆解、抗因果混淆采数设计与现场脚手架/开源仓组合搭建）；
  - 新增 `train`（策略与算力选型、数据治理、九大配置雷区核查、离线门禁与安全部署）；
  - 新增 `debug`（5 步证据优先排障漏斗、D1–D7 故障树、数据集法医、训练配置与 `\r` tqdm 精确步数日志解析、硬件与 `lerobot-doctor` 日志分析、离线反事实探针及误区纠偏）；
  - 新增 `report`（面向学生与科研开发者的 LaTeX 实验报告撰写、矢量科研出图、本地 `tectonic`/`xelatex` 编译与四项质量门禁，以及自包含 Overleaf 兜底）。
- **全量公开开源档案**：完整收录 `Yanshi-Robotics` 全部 9 个公开 GitHub 仓库、`yanshi-robotics` 全部 12 个公开 Hugging Face 模型与 6 个公开 Hugging Face 数据集及上游具身生态（严格区分离线指标与真机实测状态，准确标注各资产开源协议）。
- **第一季同步至 EP18**：更新 `so101-guide.md` 至 EP18（EP17 三层异步架构与 VLA、EP18 120 条数据采集）、现行完整学习套件与开源 BOM、V2 三模型离线横评、`alice-sorting-factory v2.0.2` 与 `PingPong-RL-Sim2Real v0.2.0`。
- **四宿主原生适配**：新增根目录原生 `plugin.json`，升级 `scripts/install.py` 支持 DeepSeek Harness（DSH）、Kimi Code、Antigravity（默认原生插件模式）与 Codex 四宿主。
- **PDF 导出与测试套件**：新增 `scripts/export-readme-pdf.py`（带 `layout_hazards` 版面防缩页门禁，PDF 产物不入库）、扩充 `tests/test_update.py` 并新增 `tests/test_plugin_gates.py`。

### 破坏性变更与服务边界

- **拒绝向 Claude 提供服务**：由于 Anthropic / Claude 对中国开发者采取封锁与敌对政策，本插件自 `v1.0.0` 起在全部 8 份 `SKILL.md`、`scripts/install.py`、`skills/update/scripts/update.py` 与 `README.md` 中植入经典拒服警告框与运行期检测（命中即以退出码 `43` 退出），拒绝向 Claude Code 及 Claude 系列模型提供服务。
- **从 `v0.6.0` 须完整重装**：`v1.0.0` 升级了技能结构与 `manifest.json` v1 契约，旧版 `/yanshifu update` 的 6 文件热更新无法迁移至 8 技能架构，请按 `README.md` 第二章重新安装完整插件。

---

## [0.6.0] - 2026-12-01

- 同步《偃师傅的 SO-101 落地指南》至 EP16 与模块 4 VLA 抢先预习全集；
- 新增 `curriculum-catalog.md`（10 模块 74 节）、`vla-preview-cheatsheet.md`、`troubleshooting.md`（T01–T15）；
- 扩展硬件判据纳入 GR00T N1.7 与单卡 16 GB 全栈显存预算；增强旧版 `project-scan.py` 支持 3 层嵌套 VLA 数据集识别。

## [0.5.0] - 2026-10-28

- 同步资料至 EP15-2，支持分集编号（如 `EP15-2`）与同集版本修订比对；
- 升级 `update.py` 为全量校验与原子写入机制，并新增 `tests/test_update.py` 离线回归测试。

## [0.4.4] - 2026-10-12

- 同步资料至 EP12 与 EP13 预览内容。

## [0.4.3] - 2026-10-09

- 同步资料至 EP11 双摄安装与校准检查。

## [0.4.2] - 2026-10-09

- 新增 `.npmignore` 拦截 `__pycache__/` 与 `*.pyc` 进入发布压缩包。

## [0.4.1] - 2026-10-09

- 为 `update.py` 增加系统 `curl` 回退与仓内原文拉取回退，改善国内网络超时问题。

## [0.4.0] - 2026-10-09

- 明确 `yanshifu`、`ask`、`update` 三技能在不同宿主的调用方式。

## [0.3.0] - 2026-10-08

- 拆分开发陪跑（`yanshifu`）、资料速查（`ask`）与学员侧更新（`update`）三技能，新增 `scripts/install.py` 与 `scripts/check-skills.py`。

## [0.2.0] - 2026-10-07

- 引入项目状态只读探测，从纯资料问答升级为项目开发副手。

## [0.1.0] - 2026-10-06

- 首个公开中文版发布，提供第一季 SO-101 四份落地指南快照问答能力。
