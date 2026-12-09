# 通用具身开发硬件档位与三系统只读探测

判断是否能跑某一具身策略、要不要上云训练，先读本机真实硬件再对照档位，不凭型号猜测，也不把要求表干念一遍。本文件面向通用具身开发（涵盖 LeRobot 模仿学习、VLA 微调与 MuJoCo Sim2Real RL）；涉及第一季 SO-101 课程原表口径时，可对照 `../seasons/s1-so101/so101-guide.md`。

## 一、先问清使用目标

同样一台机器，只跑真机推理、在本机微调模型，还是同时运行「System 2 本地 VLM + System 1 VLA」全栈系统，算力门槛差好几倍。没问清前默认按「本机推理 + 后续可能需要训练」评估，并说明 3B 级 VLA 与大规模并行 RL 训练都可以放到云端完成。

## 二、三系统只读探测命令

以下全部为只读探测命令：不装驱动、不改系统设置、不下载权重、不触碰机械臂硬件。测不到的项目写明「未测到」和原因，不按机型名称推断。

**Linux**

| 检查项 | 只读命令 |
|---|---|
| 系统版本 | `cat /etc/os-release \| head -3` |
| CPU 型号 | `lscpu \| grep -m1 'Model name'` |
| CPU 物理核数 | `lscpu -p=CORE,SOCKET \| grep -v '^#' \| sort -u \| wc -l` |
| 内存 | `free -h \| awk '/^Mem:/{print $2}'` |
| 硬盘空余 | `df -h "$HOME" \| tail -1` |
| NVIDIA 显卡与显存 | `nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader` |
| 无 NVIDIA 驱动时 | `lspci \| grep -Ei 'vga\|3d'` |

注意：CPU 一律按**物理核数**核算，不要用 `nproc`（超线程会把 8 核报成 16）。

**macOS**

| 检查项 | 只读命令 |
|---|---|
| 系统版本 | `sw_vers -productVersion` |
| 芯片型号 | `sysctl -n machdep.cpu.brand_string` |
| CPU 物理核数 | `sysctl -n hw.physicalcpu` |
| 统一内存 | `sysctl -n hw.memsize`（字节除以 `1073741824` 得 GB） |
| 硬盘空余 | `df -h "$HOME" \| tail -1` |
| 图形设备 | `system_profiler SPDisplaysDataType \| grep -E 'Chipset\|VRAM\|Metal'` |

注意：不要用 `hw.ncpu` 冒充物理核；Apple Silicon 走 MPS 且看统一内存，不单独分独立显存。

**Windows（PowerShell）**

| 检查项 | 只读命令 |
|---|---|
| 系统版本 | `(Get-CimInstance Win32_OperatingSystem).Caption` |
| CPU 与物理核 | `Get-CimInstance Win32_Processor \| Select-Object Name,NumberOfCores` |
| 内存 | `[math]::Round((Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory/1GB,1)` |
| C 盘空余 | `Get-PSDrive C \| Select-Object @{n='FreeGB';e={[math]::Round($_.Free/1GB,1)}}` |
| 显卡与显存 | 优先 `nvidia-smi --query-gpu=name,memory.total --format=csv,noheader`；无驱动时用 `Get-CimInstance Win32_VideoController \| Select-Object Name`（`AdapterRAM` 超过 4 GB 会溢出报错值，不能当显存依据） |

## 三、通用开发硬件四档参考

| 维度 | 入门档 | 标准档 | 进阶档 | 工作站 / 云端档 |
|---|---|---|---|---|
| 实时推理 | ACT、轻量 ONNX/PPO | ACT、Diffusion、SmolVLA | 上述全部 + π₀ / π₀.₅ / GR00T N1.7 | 全系列含 3B–7B VLA 与本地 VLM 同驻 |
| 本地训练 | 仅 CPU 仿真调试 | ACT（耗时较长） | ACT、Diffusion、SmolVLA、单机 MuJoCo PPO | π₀.₅ / GR00T N1.7 / X-VLA / 并行 RL |
| 独立显卡 | 无独显或核显 | NVIDIA 8 GB（或 Apple Silicon 16 GB） | NVIDIA 16 GB | NVIDIA 24–80 GB+ |
| CPU 物理核 | 4 核 | 8 核 | 8 核及以上 | 12 核及以上 |
| 内存 / 空余盘 | 8 GB / 30 GB | 16 GB / 40 GB | 32 GB / 100 GB | 64 GB / 150 GB+ |

## 四、主流具身策略显存与算力对照

| 策略族 | 参数 / 权重体量 | 实时推理需求 | 训练算力建议 | 关键工程约束 |
|---|---|---|---|---|
| **ACT** | ~80M（`0.2 GiB`） | CPU 可跑；NVIDIA GTX 1650+ 更稳 | Apple Silicon 6–14 h；NVIDIA 6–8 GB | 单任务极轻量，不支持自然语言切换 |
| **Diffusion Policy** | ~100M–250M | NVIDIA 6–8 GB | NVIDIA 8–16 GB | 默认 `n_obs_steps=2`，多峰拟合好但易受历史状态惯性影响 |
| **SmolVLA** | ~450M（`0.86–1.02 GiB`） | NVIDIA 8 GB（BF16 约 `2.4–2.5 GB`）；AS 16 GB 可跑但偏慢 | NVIDIA 16 GB（`bs=32` 约 `8.06 GiB`）或云端 A100/G4 | 冻结视觉骨干保语言能力；FP32 动作专家稳于纯 BF16 |
| **π₀ / π₀.₅** | ~2.8B–3.3B（`~13 GiB`） | NVIDIA 16 GB（选择性 BF16 约 `7–10 GB`） | 云端 24 / 40 / 80 GB（Full-FT 80 GB 峰值 `~53.8 GiB`） | 依赖 `q01`/`q99` 全局分位；需同意 `paligemma-3b-pt-224` 门控 |
| **GR00T N1.7** | ~3B（`~11.7 GiB`） | NVIDIA 16 GB（BF16 + SDPA 约 `7.5–8.5 GB`） | 云端 24 / 40 / 80 GB（80 GB 峰值 `~42.1 GiB`） | 开 `use_flash_attention=false` 走原生 SDPA；需双仓 HF 门控 |
| **X-VLA / WALL-OSS 等前沿 VLA** | 1B–7B | 16–24 GB（视视觉编码器与精度） | 云端 40–80 GB | 接入前先核对 LeRobot 主线或官方仓库版本兼容 |
| **Sim2Real RL（MuJoCo PPO / ONNX）** | 数百 KB 级策略网络 | CPU 毫秒级（30–50 Hz 无压力） | 16–24 GB（如 Colab L4 训 `30M` 步） | 瓶颈在物理建模精度与多线程仿真吞吐，不在推理显存 |

## 五、常见硬件与平台坑位

- **NVIDIA 架构下限**：现代 PyTorch CUDA 轮子通常要求 Turing（GTX 16 / RTX 20）及更新架构，GTX 10 系及更老显卡常装不上新 CUDA。
- **云端选卡**：Colab T4（Turing）缺少原生 `bf16` 且无法多卡互联，训 3B 级 VLA 应选单张大显存卡（A100 40/80 GB、H100 80 GB、G4 96 GB，或 L4 24 GB 缩批）。
- **单卡 16 GB 全栈同驻**：以实测 RTX 5070 Ti（16 GB）为例，SmolVLA V2（`~2.5 GB`）可与量化 4B 本地 System 2 VLM（Ollama `Q4_K_M ~4.2 GB`）同卡并发运行，同时留出上下文预算；换用 8 GB 级 π₀.₅ 或 GR00T 时需收紧本地 VLM 上下文或切云端 VLM。
- **Windows 平台限制**：`pip` 默认拉取 CPU 版 PyTorch，需按 PyTorch 官方 CUDA 索引重装；部分运动学求解器（如 `placo`）无 Windows 预编译轮子，需要 WSL 2 或 Linux。
- **远端推理替代**：笔记本只有核显或弱独显时，可用 `lerobot-remote-inference` 把策略推理放到局域网或云端 GPU，本机专注读相机与驱动舵机。
- **实测体检**：纸面评估之后要确认真实驱动、安装与吞吐，优先运行 `lerobot-doctor`（操作见 `pc-checkup.md`）。

## 六、输出结论模板

硬件诊断回答必须包含四块：本机实测配置表（标明未测项）、所处档位一句话判断、各策略能本地跑还是需上云、以及下一步具体动作。不替用户选购整机，不编造未测指标。
