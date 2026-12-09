# 算法规约：具身数据集法医与因果混淆诊断（Dataset Forensics）

> **规约性质**：本文件只提供纯算法定义、数学公式、判定阈值与输出契约，不含固定 `.py` 脚本。Agent 在执行 `/yanshifu debug` 或训练前体检时，应先读取用户数据集的真实元数据结构（任意自由度、任意相机键名、任意 LeRobot v2.1 / v3.0 或自定义 HDF5/Parquet 格式），再依据本规约现场撰写最小只读诊断代码并运行取证。

## 一、输入与格式自适应

现场代码必须先自动探测数据格式，严禁写死 6 维关节名或固定相机键：

1. **LeRobot v3.0**：`meta/info.json` 中 `codebase_version == "v3.0"`，数据分片在 `data/**/*.parquet`，任务表在 `meta/tasks.parquet`，回合表在 `meta/episodes/**/*.parquet`，统计量在 `meta/stats.json`。
2. **LeRobot v2.1 / v2.0**：任务表在 `meta/tasks.jsonl`，回合表在 `meta/episodes.jsonl`，统计量在 `meta/episodes_stats.jsonl` 或 `meta/stats.json`。
3. **非 LeRobot（HDF5 / RLDS / Zarr）**：由 Agent 先打印顶层 key、shape、dtype 与采样频率，再映射出 `state (T, D_s)`、`action (T, D_a)`、`episode_id`、`task_text` 与图像/视频路径。

读取数据时默认仅加载状态/动作列（毫秒级完成），视频抽帧按固定步长采样，避免全量解码撑爆内存。

## 二、九项核心法医算法

### 1. 元数据三表一致性与任务坍缩（`TASK_COLLAPSE`）

- **检查对象**：`info.json.total_tasks`、`meta/tasks` 映射表、`data/*.parquet` 实测出现的 `task_index` 集合、以及 `meta/episodes` 中的 `tasks` 列表。
- **失败判据**：
  - 三表任务集合或索引不连续 / 相互矛盾 → `FAIL`；
  - 声明是多任务或分类任务（如 3 个篮子归类），但实测去重任务数 `< expected_min_tasks`（例如全部回合写成同一句笼统提示词）→ `FAIL (TASK_COLLAPSE)`；
  - 任意任务的帧数占比相对均值的偏差 `max(|n_k / mean(n) - 1|)`：`> 0.25` → `FAIL`，`> 0.15` → `WARN`；
  - 存在任何 `NaN` / `Inf` 状态或动作值 → `FAIL`。

### 2. 空间多样性与聚簇方差检测（防「定死位置背轨」）

对于单条回合 $i$，提取关键时刻的关节状态：起点 $s_{i,0}$、首次运动激活后中段状态 $s_{i,\text{mid}}$、以及首次抓取闭合点 $s_{i,\text{grasp}}$（见算法 6）。计算跨回合分布：

$$\sigma_{\text{start}} = \text{std}_i(s_{i,0}), \qquad R_{90,\text{grasp}} = P_{95}(s_{i,\text{grasp}}) - P_{5}(s_{i,\text{grasp}})$$

并统计在给定半径（如旋转轴 `3.0°`）内能否被极少数（`<= 2` 个）离散簇覆盖掉 `>= 85%` 的回合。

- **判据**：
  - 起点完全锁死（全臂 `std < 0.5°`）且抓取点 `R_90 < 6°` 或 `>= 85%` 回合挤在 `<= 2` 个离散点位 → `FAIL (LOW_SPATIAL_DIVERSITY)`，极易诱发模型不看图像直接背关节轨迹。
  - 若任务包含多个目标位姿但抓取主自由度（如肩部回转/俯仰）跨度过窄 → `WARN`。

### 3. 脚本刚性轨迹指纹（Scripted vs Human Teleop）

用于快速识别高度刚性的脚本采数（典型诱发视觉捷径）：

1. **回合时长变异系数**：$\text{CV}_L = \frac{\text{std}(L_i)}{\text{mean}(L_i)}$。人类遥操通常 $\text{CV}_L \in [0.08, 0.30]$；固定步数脚本常出现 $\text{CV}_L < 0.03$（甚至所有回合帧数完全相等）。
2. **速度平滑度与加加速度（Jerk）**：计算一阶差分 $v_t = s_t - s_{t-1}$ 与三阶差分 $j_t = \Delta^3 s_t$。梯形/多项式插值脚本常呈现分段常数速度（相邻帧 `|v_t - v_{t-1}| < 1e-4` 占比高）或极低高频抖动。
3. **回撤与微调率（Retraction / Hesitation Rate）**：人类对准抓取前常有微小减速或方向反转；纯开环脚本在接近阶段方向反转率接近 `0%`。

- **判据**：当 `CV_L < 0.03` 且（分段匀速占比异常高 或 抓取点聚簇过窄）→ 标记 `RIGID_SCRIPT_SIGNATURE`，提醒用户脚本采数必须先打破固定时序与固定点位，再用反事实探针核实模型到底有没有看图。

### 4. 动作-状态滞后与 Copycat 惯性指数

计算当前动作与当前状态、以及未来一步状态的平均绝对差：

$$d_0 = \text{mean}(|a_t - s_t|), \qquad d_1 = \text{mean}(|a_t - s_{t+1}|), \qquad \text{CopycatRatio} = \frac{\text{mean}(|s_{t+1} - s_t|)}{d_0 + \varepsilon}$$

并检测「滞后 1 帧复制」相关系数 $\text{corr}(a_t, s_t)$ 与 $\text{corr}(a_t - s_t, s_t - s_{t-1})$（一阶速度自相关 $\rho_v$）。

- **判据**：
  - 若 $d_0$ 极小且 $\rho_v > 0.92$（尤其配合 `n_obs_steps >= 2` 时），下一帧动作几乎可由历史关节速度线性外推预测，Copycat 风险极高 → `WARN / HIGH_COPYCAT_RISK`；
  - 若 $d_0 \approx 0$ 且 $d_1 \gg d_0$，排查是否把 `observation.state` 误写成了 `action`（标签自复制 Bug）→ `FAIL`。

### 5. 开场发呆帧与静止帧占比（Rest & Lead-in Idle）

对每条回合取首帧臂部关节作为静止参考 $s_{\text{ref}} = s_0$，定义帧 $t$ 为静止帧当且仅当：

$$\max_j |s_{t,j} - s_{\text{ref},j}| \le r_{\text{pose}} \quad \land \quad \max_j |s_{t,j} - s_{t-1,j}| \le v_{\text{rest}}$$

（角度制默认参考：$r_{\text{pose}} = 4.0^\circ$，$v_{\text{rest}} = 0.6^\circ/\text{frame}$；弧度制按 $\times \pi / 180$ 换算）。统计全集静止帧占比及每条回合首个非静止帧下标 `lead_in_idle`。

- **判据**：
  - 全集静止帧占比 `> 20%` → `FAIL`；
  - 中位开场发呆帧 `> 15` 帧 → `FAIL`，`> 8` 帧 → `WARN`（真机起步容易卡在原地不动）。

### 6. 夹爪活跃度与手腕姿态多峰检测（Bimodality）

若存在夹爪维（自动按特征名匹配 `gripper` 或让用户指定）与腕部旋转维（`wrist_roll`）：

1. 检查每条回合夹爪开合幅度 $\Delta g_i = \max(g_i) - \min(g_i)$，排查「死夹爪 / 漏录夹爪」回合；
2. 定位首次抓取最陡闭合点：在首次运动激活后的前 `55%` 区间找夹爪最大张开帧 `peak_idx`，在其后 `30%` 区间找 `argmin(diff(g))` 作为闭合点 `close_idx`，取 `close_idx` 后 5 帧的 `wrist_roll` 中位数；
3. 按任务分组计算 `span_90 = P95 - P05` 与距中位数超 `60°` 的离群回合。

- **判据**：单任务 `span_90 > 155°` → `FAIL (BIMODAL_WRIST_ROLL)`，`> 120°` → `WARN`（典型原因：同一摆位正拧 `+85°` 与反拧 `-85°` 混录，导致模型取平均卡死）。

### 7. 统计量漂移与 π₀.₅ 全局分位 OOB（Quantile Drift）

从全量 `data/*.parquet` 实算真实 `count`、`mean`、`std`、`q01`、`q99`、`min`、`max` 与 `IQR = max(q75 - q25, 1.0)`，与 `meta/stats.json` 逐项比对：

- `stored_count != actual_count` 或 `mean/std` 漂移 `> 1.0°` → `FAIL (STALE_STATS)`（常见于删回合或追加 DAgger 后未重算统计量）；
- 对分位归一化模型（如 π₀.₅），用存储的 `stored_q01` / `stored_q99` 统计全量数据越界率 `((x < lo) | (x > hi)).mean()`：全局真实分位应接近 `2.0%`，若因 LeRobot 逐回合平均分位导致 OOB `> 12%` → `FAIL`（需做全局分位重算），`> 5%` → `WARN`；
- 极值尖刺比 `max((max - q99)/IQR, (q01 - min)/IQR) > 2.5` → `WARN`（检查异常传感器毛刺）。

### 8. 视频画质、分辨率与黑屏/定格抽检

对 `info.json` 声明的每一路视频相机（优先 PyAV 解码兼容 AV1，回退 OpenCV），按固定步长（如每 15–30 帧）抽检：

- **分辨率与存在性**：实测 `(W, H)` 与 `info.json` 一致，无缺失 `.mp4`；
- **过曝与黑屏**：灰度 `>= 245` 像素占比均值 `>= 3.0%`（或 `P95 >= 6.0%`）→ `FAIL`；灰度均值 `< 8` 判黑屏；
- **定格卡帧检测**：抽样相邻帧均值差 `mean(|I_k - I_{k-1}|) < 0.3` 连续出现 → `FAIL (FROZEN_CAMERA)`（最致命的隐性原因：相机其实卡死成静态图，模型被迫只能看关节状态！）；
- **剧烈闪烁跳变**：相邻抽样帧平均亮度跳变 `> 35` → `WARN`。

### 9. 独立验证集泄漏检查（Train vs Dev）

若用户同时提供了 `train` 和 `dev`：比对两者的首帧图像哈希（或状态起点指纹）与时间分布，防止把训练集切片重复塞进验证集造成虚假低误差。

## 三、现场输出报告契约

Agent 现场运行完只读脚本后，必须按「总表（9 项 `PASS / WARN / FAIL / SKIP`）→ 实测数值证据 → 最可能的根因排序 → 下一步动作（修数据 vs 查训练配置 vs 跑反事实探针）」输出，严禁只给笼统定性评语。
