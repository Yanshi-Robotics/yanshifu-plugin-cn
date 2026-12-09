# 算法规约：现场脚手架搭建与开源仓组合配方（Scaffold Patterns）

> **规约性质**：本文件沉淀具身智能开发高频脚手架的设计蓝本、必备不变量与开源仓组合配方，不含写死参数的模板代码文件。Agent 执行 `/yanshifu build` 时，必须先问清用户的机器人形态、相机键、策略模型、算力卡型与本地目录，再按本规约现场生成最小、可直接运行、零冗余的工程代码，且**落盘前必须先列出文件清单征得用户确认**。

## 一、落盘前通用契约

1. **先问清五个核心参数**：机器人与自由度（如 SO-101 6-DoF / 双臂 12-DoF / 仿真 G1）、相机键与分辨率、目标策略与框架（如 LeRobot `0.6.1` + SmolVLA / π₀.₅ / GR00T / ACT / MuJoCo PPO）、算力环境（本机 16 GB / Colab A100 / AutoDL 4090 / 纯 CPU 仿真）、以及输出目标目录。
2. **先列清单、后落盘**：向用户展示拟新建的目录树与每个文件用途，确认不会覆盖用户现有实验数据与权重后再写入。
3. **零硬编码泄漏**：生成的任何脚手架严禁写死 Token、密码、本机绝对私有路径或 USB 序列号；统一使用环境变量（如 `HF_TOKEN`）或配置文件模板（`config.example.yaml`）配合 `.gitignore`。

## 二、五大核心脚手架蓝本

### 蓝本 1：四目录物理隔离具身实验工作区
为新建项目现场生成清晰目录结构与最小校验脚本：
- `data/original-dataset/`（只读原始数据，配合 README 标明禁止原地修改）；
- `data/processing/`（清洗记录、删回合索引、审计 JSON 报告）；
- `data/train-standard/` 与 `data/train-quantile/`（按模型归一化方式物理分仓）；
- `data/dev-heldout/`（独立重摆验证集）；
- `configs/`（数据增强 JSON、相机模板、训练超参）；
- `outputs/`（检查点与训练日志，纳入 `.gitignore`）；
- `reports/`（离线指标、图表与 LaTeX 实验报告源目录）。

### 蓝本 2：安全 5 项光度增强 JSON（绕开 `RandomAffine` 与 `draccus` 陷阱）
现场为固定相机任务生成图像增强配置文件时，必须满足以下硬约束：
- 完整声明 5 项光度变换（`brightness`、`contrast`、`saturation`、`hue`、`sharpness`），保持合理温和幅度（例如亮度/对比度/饱和度 `[0.8, 1.2]`，色调 `[-0.05, 0.05]`，锐度 `[0.5, 1.5]`）；
- 显式声明 `affine.weight = 0.0`（彻底关闭 `RandomAffine` 空间仿射）；
- 配置同时传给训练命令的方式必须加载完整 `tfs` 配置并开 `--dataset.image_transforms.enable=true`，严禁在 CLI 传单键 `tfs='{"affine":{"weight":0.0}}'` 触发 `draccus` 清空其余 5 项。

### 蓝本 3：样本步守恒 Colab / 云端训练 Notebook 蓝本
现场生成 `.ipynb`（合法 nbformat v4 JSON）或云端启动脚本时，按以下 7 个 Cell 结构组织，避免常见云端翻车：
- **Cell 1**（GPU 与环境核验）：打印 `nvidia-smi`，检测若为缺原生 BF16 的 T4 则立即报错停机（训 3B VLA 时），锁定 `Python 3.12` 与 `lerobot==0.6.1` 及对应策略依赖。
- **Cell 2**（HF 认证与门控预检）：从 Colab Secrets 或环境变量读 `HF_TOKEN`（绝不明文写进 Cell），在开始下载数 GB 权重前先发轻量 API 预检全部门控仓权限（π₀.₅ 查 `paligemma-3b-pt-224`；GR00T 查 `GR00T-N1.7-3B` 与 `Cosmos-Reason2-2B`）。
- **Cell 3**（数据拉取与只读体检）：拉取锁定 Revision/Tag 的训练集，核验 `meta/info.json` 与 `meta/stats.json`（π₀.₅ 校验 `global_quantiles_patch.json` 存在）。
- **Cell 4**（样本步守恒超参计算）：根据目标总样本步 $S_{\text{total}} = B \times T$ 与实测显存自动匹配 `(batch_size, steps)`，强制对齐 `scheduler_decay_steps == steps`（GR00T 对齐 `policy.max_steps == steps`、`use_flash_attention=false`、`use_relative_actions=false`）。
- **Cell 5**（50 步冒烟测试）：先跑 50 步短训练验证数据解码、显存峰值、梯度有限与 checkpoint 写入正常，再进入正式长训。
- **Cell 6**（正式训练与看门狗）：定期清理冗余优化器大文件防止云盘爆满，将关键里程碑检查点异步上传到指定仓库。
- **Cell 7**（归档与释放算力）：保存完整 `train_config.json` 与日志摘要，并在 Colab 末尾提供可选的 `runtime.unassign()` 释放提醒，防止空烧算力额度。

### 蓝本 4：无头离线评测与跨机部署检查脚手架
按用户真实模型与相机键现场生成：
- 批量扫描 `checkpoints/` 下各步检查点的离线 U 型曲线脚本（分离旋转关节与夹爪误差 + Do-Nothing 基线 + 反事实探针）；
- 拉回本机前的三项跨机防呆检查（清绝对路径、核对 `rename_map`、验精度与显存）；
- 面向真机的 `lerobot-rollout` 或单句柄 System 0 安全撤退启动命令模板（强制 `--display_data=false`，只生成命令模板，绝不自动连接串口）。

### 蓝本 5：组合复用偃师造物公开开源生态配方
无需重复造轮子，根据用户场景直接组合 `../ecosystem/yanshi-github-repos.md` 与 `../ecosystem/yanshi-hf-assets.md` 中的成熟开源仓库：

| 用户场景 | 推荐开源组合配方 | Agent 现场搭建内容 |
|---|---|---|
| 电脑弱、想拿笔记本跑 3B VLA 推理 | `lerobot-doctor` + `lerobot-remote-inference` + 公开 VLA 权重 | 现场生成两端启动命令、SSH 隧道配置与延迟自测脚本 |
| 做多物品语言分拣 + 安全急停 + 3D/2D 交互外壳 | `Lets-Build-Robots-S1-SO101`（`VLA/`）+ `alice-sorting-factory v2.0.2` + `alice-sys2-qwen3vl-4b-instruct-v1` | 现场生成本地 `config.yaml` 模板（留空密钥与设备口）、Ollama Modelfile 拉取命令与纯离线 `make test` 验证流 |
| 做高动态 Sim2Real 强化学习（无硬件也可跑仿真） | `Lets-Build-Robots-S1-SO101-PingPong-RL-Sim2Real v0.2.0` + `so101-ppo-cn2-direct-grasp-v2-20261203` | 现场搭建 `uv` 环境配置、Colab L4 训练参数改写与 MuJoCo 仿真测试启动指引 |
| 做多机器人仿真世界与外部 Agent MCP 接入 | `nerv v1.0.0` + `nerv-assets` + `nerv-policies` | 现场生成 `nerv mcp` 客户端连接配置、三文件策略契约校验脚本与场景切换配置 |
| 零散实验目录想直接出规范报告 | `algorithms/latex-report-spec.md` | 转交 `/yanshifu report` 现场构建 LaTeX 工程与矢量出图脚本 |
