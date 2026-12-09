# 算法规约：规范 LaTeX 实验报告撰写与 PDF 编译质检（LaTeX Report Spec）

> **规约性质**：本文件面向高校学生（课程实验报告、本科/硕士毕业论文实验章）与具身智能科研/工程开发者，定义从真实实验产物到可编译 LaTeX 工程与出版级 PDF 的完整规约。本目录不存固定 `.tex` 模板或固定画图 `.py` 代码；Agent 执行 `/yanshifu report` 时，应先读取用户真实数据与日志，再按本规约现场生成自包含 LaTeX 源码与绘图脚本。

## 一、学术真实性与证据底线（最高红线）

1. **零编造数字**：报告中出现的每一条曲线、每一个表格数值、每一项超参数都必须直接追溯到用户工作区里的真实日志、配置文件、JSON 评测输出或用户明确提供的实测记录。
2. **离线与真机严格分栏**：仿真结果、离线验证集 MAE、反事实探针幅值与物理真机闭环成功率分属不同证据层级，必须在表头、图注与正文中明确分开标注。尚未执行的真机测试一律如实写为 `待实测（TBD）`，严禁拿离线指标或单次视频推算成功率。
3. **示意图与实测图分标**：架构图、数据流图属于「示意图（Schematic）」，必须标注清晰边界；训练曲线、误差对比、反事实响应属于「实测图（Empirical）」，必须由真实数据脚本绘制，禁止手画假曲线或伪造注意力热图。
4. **参数约束与结果指标主语分开写清**：写实验设置与结果时，明确区分「输入条件/约束参数」（如批大小、步数、域随机化幅度、抽样帧数）与「输出实测指标」（如 MAE、P90、成功率、延迟）。

## 二、四种支持体裁与 LaTeX 工程规范

Agent 先问清报告用途、语言（中文/英文）与目标模板要求，再对应搭建工程：

| 体裁 | 推荐文档类与引擎 | 典型章节骨架 |
|---|---|---|
| **1. 中文课程 / 实验室实验报告** | `ctexart`（A4，10.5pt/11pt，XeLaTeX / Tectonic） | 实验目的与环境 → 硬件/数据与协议 → 方法与关键参数 → 实测结果与图表 → 失败分析与改进 → 复现命令与附录 |
| **2. 本科 / 硕士毕业论文实验章** | `ctexrep` / 学校自定义 `.cls`（XeLaTeX） | 本章引言 → 实验平台与数据集构建 → 评价指标与基线设计 → 主实验对比 → 消融与反事实诊断 → 真机边界与本章小结 |
| **3. 英文顶会 / arXiv 技术报告** | `article` 或标准双栏会议模板（PDFLaTeX / Tectonic / XeLaTeX） | Abstract → Introduction → Method & System Architecture → Experimental Setup → Results & Ablations → Limitations & Safety → References |
| **4. 自包含可复现 Lab Report** | `ctexart` 或 `article` + 附录完整配置与资产哈希表 | 结论速览表 → 实验协议与数据审计 → 训练监控与选点 → 反事实与消融 → 部署安全与局限 → 资产版本/SHA-256 追溯表 |

### 自包含工程目录结构（落盘前先向用户确认目录）

```text
report-project/
├── main.tex              # 主入口文档（零硬编码绝对路径）
├── sections/             # 较长报告按章节拆分（短报告可单文件）
├── figures/              # 现场脚本生成的矢量图 (.pdf / .svg) 与 300 dpi .png
├── tables/               # 数据自动导出的 booktabs 三线表片段（可选）
├── references.bib        # 真实核验过的 BibTeX 文献条目（不编造虚构论文）
└── build_figures.py      # 仅在用户明确要求保留复现脚本时写入其报告目录
```

## 三、出版级图表与三线表现场绘制规约

### 1. 矢量图现场绘制规则
读取用户真实日志或评测 JSON 后，现场编写轻量 `matplotlib` 绘图代码生成图表：
- **输出三联格式**：矢量 `.pdf`（直接供 LaTeX `\includegraphics` 无损嵌入）、可编辑 `.svg`（方便答辩 PPT 二次编辑）、`300 dpi .png`（方便快速目检）；
- **统一克制配色**：推荐色盲友好的科研低饱和配色（例如深蓝 `#1F4E79`、砖红 `#B5452C`、青绿 `#2A7F62`、赭黄 `#C48A2B`、中性灰 `#666666`），禁用高饱和刺眼荧光色与无意义 3D 饼图；
- **版面清晰度**：单栏图宽约 `3.4–4.5 in`，双栏通栏图宽约 `6.5–7.0 in`；坐标轴标全物理单位（如 `Step`、`MAE (°)`、`Latency (ms)`），中文字体自动检测本机已装无衬线/宋体 CJK 字体（避免 `Glyph missing` 方框）；
- **误差条与参考线**：多随机种子结果标 `mean ± std`，离线选点图画上 Do-Nothing 基线虚线与最佳检查点竖线。

### 2. LaTeX 表格规范（`booktabs` 三线表）
- 统一使用 `\usepackage{booktabs}` 的 `\toprule`、`\midrule`、`\bottomrule`，**禁止画满格竖线**；
- 数值列右对齐或小数点对齐（`siunitx`），最佳值可用 `\textbf{}` 标出但必须在表注写清排序方向（`↓` 越低越好 / `↑` 越高越好）；
- 宽表控制列数（单栏建议 `<= 5–6` 列）或用 `tabularx` / `\resizebox{\linewidth}{!}` 避免文字冲出页边距。

### 3. 中文与排版防坑配置
- 中文报告使用 `ctexart` 并显式配置存在的系统 CJK 字体或使用默认安全字体集，加载 `amsmath`、`amssymb`、`graphicx`、`booktabs`、`hyperref`、`geometry`、`microtype`（XeLaTeX/Tectonic 下慎用不兼容的 `microtype` 扩展特性）；
- 严禁在 `.tex` 正文中遗留未转义的 `_`、`%`、`&`、`#`（尤其从代码路径、模型名、百分比数字粘贴进表格时）；
- 严禁编造 BibTeX 引用：只引用用户提供的文献或明确验证存在的真实公开论文/仓库。

## 四、本机 PDF 编译导出与四项质量门禁

### 步骤 1：只读检测本机 TeX 工具链
依次探测可用编译器：
1. `tectonic`（推荐，单二进制自动按需拉取宏包，一次运行自动处理交叉引用与 BibTeX）；
2. `latexmk -xelatex` 或 `xelatex` + `bibtex`；
3. `lualatex` / `pdflatex`（仅英文纯 ASCII 文档）。

### 步骤 2：独立临时目录编译与单一成品输出
- 在独立临时构建目录执行编译（例如 `-outdir=build_tmp` 或临时目录），保持报告源码目录整洁，编译通过后仅将最终 `main.pdf`（或用户指定命名如 `experiment-report.pdf`）复制到交付目录。
- **若本机未安装任何 TeX 编译器**：不要报错放弃！① 输出 100% 自包含、零本机路径依赖的 Overleaf 上传包（含 `main.tex`、`figures/*.pdf`、`references.bib`）并写清 Overleaf 须在 Menu 将 Compiler 切换为 **XeLaTeX**（中文报告）；② 给出单命令安装轻量 `tectonic` 的参考指引，交用户自行决定是否安装。

### 步骤 3：四项编译日志硬质检（全绿才交付）
解析编译日志与输出 PDF，逐项核验：
1. **零未定义引用与文献**：日志无 `LaTeX Warning: Reference .* undefined`、无 `Citation .* undefined`、无 `??` 残留在 PDF 正文；
2. **零中文缺字**：日志无 `Missing character: There is no ... in font`；
3. **零严重超宽溢出**：统计 `Overfull \hbox`（容忍 `< 6pt` 微小边界，任何 `>= 10pt` 的表格或公式冲边必须修复换行或列宽后重编）；
4. **目检确认**：若本机具备 `pdfinfo` / `pdftoppm`，汇报最终页数并抽检首页、核心图表页与表格页确认无断页错乱。
