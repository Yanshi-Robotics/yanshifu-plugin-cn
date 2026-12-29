# 更新日志（Changelog）

本文件记录 `yanshifu-plugin-cn` 的公开版本变更，遵循 [Keep a Changelog 1.1.0](https://keepachangelog.com/zh-CN/1.1.0/) 与 [Semantic Versioning 2.0.0](https://semver.org/lang/zh-CN/)。

## v1.1.4 · SO-101 全双工与分拣路线

第一季知识库同步到 EP23。新增对话打断、任务取消和执行状态的排查方法，以及更换分拣目标后的验证步骤。当前版本使用 MITNC-1.0 许可。

## [1.1.3] - 2026-12-18

`v1.1.3` 为第一季 **EP21** 同步小版本（零技能文件漂移，老用户直接运行 `/yanshifu update` 即可增量同步知识库，无需重装）。

### 知识库同步（第一季同步至 EP21 + VLA 实机部署与 System 0 安全监督）

- **新增 `EP21 · VLA模型部署与安全监督` 完整实操指南**：同步 `seasons/s1-so101/so101-guide.md`、更新后的 `general/dsh-install.md` 与最新行号索引，收录三步实机部署闭环：24 条独立开发集三门禁选点（MAE 优于 `7.88°` 静止基线、语言转向 `>= 3°`、π₀.₅ 零越界）、Alice Harness（`alice-sorting-factory v3.0.0`）按 `MANIFEST.json` 拉纯推理权重与入场安检零自动上电、滚动窗口 `n_action_steps`（`n=1` 掉至 `11.6 Hz` 卡顿 vs `n=20/30` 稳 `27–30 Hz`）与待机位零掉线热切三模型，以及 System 0 四道硬保护（`<1 ms` `SIGUSR1` 持位急停、碰撞硬锁、分区安全释放与 12 月 5 日 `0.04 ms` 拦截 / `8.55 s` 带回绿垫实拍、三段防扫撞回位）和四项真机快查排障表。
- **同步第一季 11 模块目录与公开生态台账**：更新 `seasons/s1-so101/SEASON.json`（`latest_episode: "21"`）、`curriculum-catalog.md`（对齐现行 11 模块 · 72 节体系，模块 04 变为 EP17–EP21 已更新 + EP22–EP23 预习）、`vla-and-rl-guide.md` 与 `ecosystem/yanshi-github-repos.md`（同步 `alice-sorting-factory v3.0.0` 与 `yanshifu-plugin-cn v1.1.3`），并刷新顶层 `INDEX.md` 与 `manifest.json` 全量文件 SHA-256。

---

## [1.1.2] - 2026-12-14

`v1.1.2` 为第一季 **EP20** 同步小版本（零技能文件漂移，老用户直接运行 `/yanshifu update` 即可增量同步知识库，无需重装）。

### 知识库同步（第一季同步至 EP20 + VLA 训练调参与默认参数速配）

- **新增 `EP20 · VLA模型训练` 完整指南**：同步 `seasons/s1-so101/so101-guide.md` 与行号索引，收录 SmolVLA、π₀.₅ 与 GR00T N1.7 的三步微调闭环：GPU 显存选卡与 CPU 四项前置核对、50 步冒烟四条过关标准、本机 Linux CUDA 环境与准备/训练/断点恢复命令，以及 4 份开源 Colab 模板（含三模型过夜串行总控与可选 `colab-mcp` 协同）。
- **全面补齐 VLA 调参联动、默认参数推荐与避坑规约**：同步更新通用策略库 `general/policy-selection.md`、训练配置与日志审计规约 `algorithms/run-and-log-analysis.md` 与第一季速查 `seasons/s1-so101/vla-and-rl-guide.md`：
  - 收录三款 VLA 跨显存 **6 档默认参数速配表**（SmolVLA 16 GB `32×40k / 1.0e-4` 与 80 GB `128×25k / 1.4e-4`、π₀.₅ 24–48 GB 专家估算 `8×60k / 16×30k` 与 80 GB 全参 `32×30k / 2.5e-5` 冻 3 闲置词表头省 `19.6 GiB`、GR00T N1.7 24–40 GB 估算与 80 GB `64×25k / 1.4e-4`）；
  - 沉淀改 `--batch_size` 时的**四项联动规则**（LeRobot `0.6.1` 无梯度累积、按总样本步反比调 `--steps`、按 `sqrt(新批量/旧批量)` 缩放学习率且写 `--policy.optimizer_lr` 避顶层 `--optimizer.lr` 静默覆盖、锁 `scheduler_decay_steps == steps`、`--save_freq` 等距留 8–10 档）；
  - 补充 FP32 主权重 + BF16 混精（SmolVLA 切回 FP32 首步误差直降 `56.6%`）、`--dataset.return_uint8=true`（SmolVLA 解码耗时占比 `57.3% → 3.5%`）、在线 5 项光度增强 + `affine.weight=0.0`、π₀.₅ 四处避坑与 OpenPI 5 项防照搬差异，以及 `--resume=true` 与 GitHub/Colab/HF/Google Drive 四方长训防爆盘与 `runtime.unassign()` 自动停计费规范。
- **同步季别元数据与生态清单**：更新 `seasons/s1-so101/SEASON.json`（`latest_episode: "20"`）、`curriculum-catalog.md`（模块 04 变为 EP17–EP20 已更新 + 8 项预习）、`ecosystem/yanshi-github-repos.md`（登记 `VLA/training/` 核心准备与安全训练入口），并刷新顶层 `INDEX.md` 与 `manifest.json` 全部知识文件 SHA-256。

---

## [1.1.1] - 2026-12-11

`v1.1.1` 为第一季 **EP19** 同步小版本（后续每期剧集更新统一采用 Patch 小版本 `1.1.x` 递增，老用户直接运行 `/yanshifu update` 即可增量同步知识库）。

### 知识库同步（第一季同步至 EP19）

- **新增 `EP19 · 数据清洗与整理` 完整离线指南**：同步 `seasons/s1-so101/so101-guide.md` 及行号索引，收录机械臂断电纯 CPU 的 4+2 清洗与整理流程，包含 `audit_dataset.py`（`--protocol snack-sorting-v1` / `--protocol generic`）与 `make_contact_sheet.py` 坏条筛查、`trim_idle_frames.py`（`--keep-lead 5 --keep-tail 10` 无损净剪 `4,338` 帧、开场发呆中位数压到 `5` 帧）、分布图定向补录与保留 `1–3 cm` 自然纠偏、`relabel_dual_tasks.py` 与 `handover_v3.py` 整条切分 `96` 条训练与 `24` 条开发集、`recompute_global_quantiles.py` 重算 π₀.₅ 真全局分位数（越界率从 `36.39%` / `34.81%` 压回 `2.001%`），以及公开 V2 样本 `ep=5 frame=152` 的 6 轴尺子与 0–255 提示词拆解。
- **同步第一季索引、速查与通用指南**：更新 `seasons/s1-so101/SEASON.json`（`latest_episode: "19"`）、`curriculum-catalog.md`（模块 04 变为 EP17–EP19 已更新 + 9 项预习）、`vla-and-rl-guide.md`、`algorithms/workspace-probe.md` 与 `ecosystem/yanshi-github-repos.md`；同步 2026-12-11 更新版 `general/pc-checkup.md`（新增 `yanshifu` 插件快速体检入口）与 `general/dsh-install.md`，并刷新 `manifest.json` 全部 27 份知识文件的 SHA-256。

### 热更新器改进与测试

- **支持自定义 `--target` 扁平目录布局热更新**：`skills/update/scripts/update.py` 新增 `resolve_layout()`，同时兼容标准 `<root>/skills/{ask,update}/` 布局与 `install.py --target <自定义目录>` 扁平布局，并在比对技能差异时按实际技能目录定位文件。
- **技能与脚本去补丁版本号硬编码**：移除 8 份 `SKILL.md`、`tier-and-baseline.md` 与 `update.py` 中写死的补丁版本号和静态集号，使后续每次 `1.1.x` 剧集更新运行 `/yanshifu update` 时不再产生无关技能差异提醒；同步补充两项离线回归测试。

---

## [1.1.0] - 2026-12-11

`v1.1.0` 保持 `compat_major: 1` 向后兼容，将插件从固定四宿主扩展为 **Windows / macOS / Linux 三平台与 Agent / Model 三级分层架构**，引入 Model Baseline 硬拦截机制、CodeBuddy / WorkBuddy 原生插件市场清单、独立可关闭的 `ads/` 透明推广目录与《讨贼檄文》。

### 新增内容

- **Agent 与 Model 三级支持矩阵及 Baseline 门禁**：
  - 新增单真源规范 [skills/yanshifu/references/tier-and-baseline.md](skills/yanshifu/references/tier-and-baseline.md)，按 `Effective Tier = min(Agent Tier, Model Tier)` 划分三档：
    - **Agent Tier 1（全量支持）**：DeepSeek Harness (DSH)、Antigravity、OpenAI Codex、Kimi Code、Cursor、OpenCode、Gemini CLI、CodeBuddy (CLI / IDE)；
    - **Agent Tier 2（部分支持）**：Qwen Code、TRAE、Qoder、OpenClaw；
    - **Agent Tier 3（有限度支持）**：WorkBuddy 桌面工作台及其他轻量/受限端；
  - 全部 8 份 `SKILL.md` 新增第二道「Baseline 能力核验闸」：识别到低于 Baseline 的模型或 Tier 3 宿主时，首回合只输出切换提示、不强行回答问题；`debug` / `build` / `train` / `report` 在 Tier 3 下永久锁死，轻量问答（`ask` / `help` / `update`）需用户次轮明确确认后有限回答。
- **WorkBuddy 与 CodeBuddy 原生插件市场支持**：
  - 新增 `.codebuddy-plugin/plugin.json` 与 `.codebuddy-plugin/marketplace.json`，支持通过 `/plugin marketplace add Yanshi-Robotics/yanshifu-plugin-cn` 与 `/plugin install yanshifu@yanshifu-marketplace` 整包安装完整插件（含全部 8 技能、四域知识库、`update.py` 与 `ads/`），同时提供 `scripts/install.py --host workbuddy|codebuddy` 脚本整包复制通道。
- **Windows / macOS / Linux 三平台原生兼容**：
  - `scripts/install.py` 新增 `--host auto`（自动探测本机已装非 Claude 宿主）、`--scope global|project`、`--project-dir`、`--target <dir>` 与 `--no-ads`；
  - `scripts/install.py` 与 `skills/update/scripts/update.py` 新增 Windows UTF-8 控制台编码防乱码保护、Windows 无软链权限自动回退复制，以及 `curl.exe` 兼容回退。
- **《讨贼檄文》入库与只读零破坏 Claude 双态守卫**：
  - 新增 [skills/yanshifu/references/tao-zei-xi-wen.md](skills/yanshifu/references/tao-zei-xi-wen.md)（完整《讨贼檄文》与公开史实索引）；
  - 明确区分直接运行在 Claude Code / Claude 模型（硬拒绝 Exit Code 43 + 发送《讨贼檄文》）与本机仅存在 `.claude/` 残留但使用非 Claude 宿主/模型（绝不删改项目外文件、仅作友好劝退后继续正常服务）。
- **独立可关闭推广目录 `ads/`**：
  - 根目录新增独立纯文本目录 `ads/`（`README.md`、`catalog.md`、`policy.json`），零业务代码；仅在连续高活跃且主题强相关、非排障收尾时附不超过 2 行明牌 `[广告]`；支持删除目录、`--no-ads`、`YANSHIFU_NO_ADS=1`、`preferences.json` 或对话中说「关闭广告」一键永久屏蔽。

### 质量门禁与测试升级

- `scripts/check-skills.py` 扩展校验 `.codebuddy-plugin/{plugin,marketplace}.json`、`ads/policy.json`、零代码约束及全部 8 份 `SKILL.md` 的双闸门标记；
- `tests/test_plugin_gates.py` 扩充全 Tier 安装、Windows 软链权限回退、`--host auto` / `--scope project` / `--target` / `--no-ads` 与 Claude 只读零破坏双态测试。

---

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
