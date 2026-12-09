# 通用具身智能故障树（D1–D7）与算法路由矩阵

排障时先定症状落在哪个故障域，再调对应 `../../ask/knowledge/algorithms/` 规约现场编写最小只读脚本取证；若用户使用的是第一季 SO-101，同步联动 `../../ask/knowledge/seasons/s1-so101/troubleshooting-s1.md`（T01–T15）。

| 编号 | 故障域 | 典型现象 | 第一优先只读核验算法 | 联动第一季速查 |
|---|---|---|---|---|
| **D1** | **硬件与总线连接** | 找不到串口、`Motor not found`、舵机抖动发烫、掉电砸臂、相机黑屏或 5–10 fps、两路画面互换 | `algorithms/hardware-and-env-logs.md`（扫 `Teleop/logs/`、`cameras.json`、`calibration/`） | T01–T06、T08–T10 |
| **D2** | **环境、依赖与算力** | `torch` 无 CUDA、`placo`/编译轮子失败、OOM、Colab T4 报错、`403 GatedRepoError` | `algorithms/hardware-and-env-logs.md` + `general/hardware-tiers.md`（核对 `lerobot-doctor` 报告） | T07、T15 |
| **D3** | **数据集与因果混淆** | **模型不看图像直接背关节角**、抓偏或只朝固定点空抓、开场不动、无视指令、手腕乱拧卡死 | `algorithms/dataset-forensics.md`（9 项法医：空间多样性、脚本刚性指纹、Copycat 惯性、相机定格、`TASK_COLLAPSE`、分位 OOD） | T13、T15 |
| **D4** | **训练配置与优化异常** | loss NaN/尖峰、梯度震荡、增强失效、学习率锁底空转、训练极慢（I/O 瓶颈）、过拟合选错 `last` | `algorithms/run-and-log-analysis.md`（9 大配置雷区 + `\r` tqdm 精确步数还原） | T14、T15 |
| **D5** | **视觉/本体/语言依赖失衡（离线实锤）** | 怀疑模型偷懒看本体不看图、只看顶摄忽略腕摄、多指令不生效或语言幅值坍缩 | `algorithms/counterfactual-probe.md`（经用户确认后加载权重跑同种子底噪扣除 + 跨回合换图 + 本体微扰 + 换词探针） | T13 |
| **D6** | **跨机部署与真机闭环异常** | 云端模型拉回本机报错、30 Hz 掉帧卡顿、起步漂移、退出半空砸臂、仿真好真机散 | `algorithms/run-and-log-analysis.md`（跨机三项防呆）+ `general/eval-and-safety.md`（先用空桌 `lerobot-replay` 隔离硬件与模型） | T11、T12、T14 |
| **D7** | **多步系统编排与安全联调** | System 2 盘点盲区、挡镜重拍死循环、语音抢占操臂、异常释放撞料仓、NERV `pd_mode` 震荡 | `general/policy-selection.md` + `ecosystem/yanshi-github-repos.md`（按 System 2/1/0 或 NERV 契约分层定位） | — |

## 排障顺序铁律

1. **禁止跳过证据直奔调参**：遇到「抓取精度不行」「模型偷懒不看图像」，先做 D3（数据集法医）+ D4（训练配置与日志审计），再用 D5（离线反事实探针）实锤，最后才谈改模型或追加数据。
2. **用 `lerobot-replay` 一刀切开硬件与模型**：凡是真机动作发抖、偏移或抓不紧，若用训练数据里原本成功的一条回合做空桌回放都复现不了原轨迹，根因在硬件（标定、供电、减速比或线材），重训一百次模型也救不回来。
3. **一次只改一个变量**：严禁同时改数据、改增强、改网络还叠 DAgger，否则成功或失败都无法归因。
