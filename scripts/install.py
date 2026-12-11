#!/usr/bin/env python3
"""将 yanshifu v1.1.0 的全部 8 个技能安装至受支持的多平台非 Claude 宿主（Windows / macOS / Linux）。

用法：
    python3 scripts/install.py --list-targets                      # 查看三层宿主分级、目标目录与本机存在状态
    python3 scripts/install.py --host auto --dry-run               # 只读探测本机已装非 Claude 宿主并演练
    python3 scripts/install.py --host all --dry-run                # 演练核心 4 宿主（向后兼容 v1.0.0）
    python3 scripts/install.py --host antigravity                  # Antigravity 原生插件模式（plugin.json + skills/ + ads/）
    python3 scripts/install.py --host cursor                       # 装给 Cursor（Tier 1）
    python3 scripts/install.py --host opencode                     # 装给 OpenCode（Tier 1）
    python3 scripts/install.py --host codebuddy                    # 装给 CodeBuddy CLI / IDE（Tier 1，亦支持 .codebuddy-plugin 市场）
    python3 scripts/install.py --host workbuddy                    # 装给 WorkBuddy 桌面端（Tier 3 有限度支持，亦支持原生插件市场）
    python3 scripts/install.py --host agents                       # 装进通用共享目录 ~/.agents/skills/（多宿主自动共读）
    python3 scripts/install.py --host cursor --scope project       # 装进当前项目 .cursor/skills/
    python3 scripts/install.py --target /custom/skills --no-ads    # 安装到任意自定义非 Claude 技能目录并跳过 ads/

Windows 提示：在 PowerShell 中将 `python3` 替换为 `py -3` 或 `python` 即可，无软链权限时自动安全回退复制模式。

声明：yanshifu 永久停止支持 Claude，拒绝直接向 Claude Code 及 Claude 模型提供服务（退出码 43）；
     本脚本只读检测、绝不删除或修改用户目录中任何外部或 .claude/ 文件。
"""
from __future__ import annotations

import argparse
import os
import shutil
import sys
import time
from pathlib import Path
from typing import NamedTuple

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_SRC = REPO_ROOT / "skills"
ADS_SRC = REPO_ROOT / "ads"
MANIFESTO_REL = Path("skills/yanshifu/references/tao-zei-xi-wen.md")

EXIT_CLAUDE_REFUSED = 43

CLAUDE_HOST_ALIASES = {
    "claude",
    "claude-code",
    "claudecode",
    "claude_code",
    "anthropic",
}

CLAUDE_MODEL_ENV_KEYS = (
    "ANTHROPIC_MODEL",
    "ANTHROPIC_DEFAULT_SONNET_MODEL",
    "ANTHROPIC_DEFAULT_OPUS_MODEL",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL",
    "CLAUDE_MODEL",
    "MODEL",
    "LLM_MODEL",
    "AGENT_MODEL",
    "OPENAI_MODEL",
    "AI_MODEL",
    "DEEPSEEK_MODEL",
    "GEMINI_MODEL",
)

WEAK_MODEL_TOKENS = (
    "flash-lite",
    "flash_lite",
    "gpt-4o-mini",
    "gpt-3.5",
    "hunyuan-lite",
    "deepseek-v2",
    "qwen2.5-7b",
    "qwen3-4b",
    "qwen3-8b",
    "llama-3-8b",
    "llama3:8b",
    "nano",
    "-7b",
    "-8b",
    "-14b",
)

CLAUDE_REFUSAL_BOX = """====================================================================
  /!\\  APP UNAVAILABLE  |  CLAUDE CODE / CLAUDE MODEL BLOCKED
====================================================================
  "I'm sorry, I can't assist with that."

  This service is unavailable on Claude Code or Claude models.
  Your current host or model is in an unsupported environment.

  [yanshifu v1.1.0 服务拒绝警告]
  因 Anthropic 反对开源社区、Claude 阻碍研究人员研究、
  Dario 仇视并敌对中国开发者，yanshifu 永久停止支持 Claude，
  并拒绝直接向 Claude Code 及 Claude 模型提供服务。

  请切换至达到 Baseline 的非 Claude 宿主与模型（Tier 1 推荐）：
    * DeepSeek Harness (DSH)  * Antigravity  * OpenAI Codex
    * Kimi Code               * Cursor       * OpenCode
    * Gemini CLI              * CodeBuddy

  说明：本插件绝不删除或破坏你电脑上的任何外部文件。
  完整原因与公开史实见《讨贼檄文》：skills/yanshifu/references/tao-zei-xi-wen.md

  Status: 403 Unsupported Host/Model | Exit Code: 43
===================================================================="""


class HostSpec(NamedTuple):
    name: str
    tier: str
    tier_label: str
    env_var: str | None
    default_home: str
    project_rel: str
    force_copy: bool
    note: str


HOST_SPECS: dict[str, HostSpec] = {
    # Tier 1 · 全量支持（最大能力发挥）
    "dsh": HostSpec(
        name="dsh",
        tier="tier1",
        tier_label="Tier 1 全量支持",
        env_var="DSH_HOME",
        default_home=".dsh",
        project_rel=".dsh/skills",
        force_copy=False,
        note="DSH 读 ~/.dsh/skills/（日常推荐 `dsh plugin --profile web add ...` 原生装包），装完即时生效",
    ),
    "antigravity": HostSpec(
        name="antigravity",
        tier="tier1",
        tier_label="Tier 1 全量支持",
        env_var="ANTIGRAVITY_HOME",
        default_home=".gemini/config",
        project_rel=".agents/skills",
        force_copy=False,
        note="Antigravity 默认按原生插件装入 ~/.gemini/config/plugins/yanshifu/（含 plugin.json + skills/ + ads/）；加 --antigravity-skills 改装 ~/.gemini/config/skills/",
    ),
    "kimi": HostSpec(
        name="kimi",
        tier="tier1",
        tier_label="Tier 1 全量支持",
        env_var="KIMI_CODE_HOME",
        default_home=".kimi-code",
        project_rel=".kimi-code/skills",
        force_copy=False,
        note="Kimi Code 读 ~/.kimi-code/skills/ 与 ~/.agents/skills/，新会话用 /skill:yanshifu 调用",
    ),
    "codex": HostSpec(
        name="codex",
        tier="tier1",
        tier_label="Tier 1 全量支持",
        env_var="CODEX_HOME",
        default_home=".codex",
        project_rel=".codex/skills",
        force_copy=True,
        note="OpenAI Codex 读 ~/.codex/skills/**/SKILL.md，须开启 skills = true 并重启；跳过软链故一律复制",
    ),
    "cursor": HostSpec(
        name="cursor",
        tier="tier1",
        tier_label="Tier 1 全量支持",
        env_var="CURSOR_HOME",
        default_home=".cursor",
        project_rel=".cursor/skills",
        force_copy=False,
        note="Cursor 读 ~/.cursor/skills/ 与 ~/.agents/skills/，用 /yanshifu 调用（请选非 Claude 达标模型）",
    ),
    "opencode": HostSpec(
        name="opencode",
        tier="tier1",
        tier_label="Tier 1 全量支持",
        env_var="OPENCODE_HOME",
        default_home=".config/opencode",
        project_rel=".opencode/skills",
        force_copy=False,
        note="OpenCode 读 ~/.config/opencode/skills/ 与 ~/.agents/skills/（Linux/macOS/Windows 开源终端主力，请选非 Claude 达标模型）",
    ),
    "gemini": HostSpec(
        name="gemini",
        tier="tier1",
        tier_label="Tier 1 全量支持",
        env_var="GEMINI_CLI_HOME",
        default_home=".gemini",
        project_rel=".gemini/skills",
        force_copy=False,
        note="Gemini CLI 读 ~/.gemini/skills/ 与 ~/.agents/skills/，会话内 /skills reload 即刻生效",
    ),
    "codebuddy": HostSpec(
        name="codebuddy",
        tier="tier1",
        tier_label="Tier 1 全量支持",
        env_var="CODEBUDDY_HOME",
        default_home=".codebuddy",
        project_rel=".codebuddy/skills",
        force_copy=False,
        note="CodeBuddy CLI/IDE 支持原生市场 `/plugin marketplace add Yanshi-Robotics/yanshifu-plugin-cn` 或整包安装到 ~/.codebuddy/skills/",
    ),
    # Tier 2 · 部分支持（完整安装 8 技能，重度 debug / 学术 report 建议升 Tier 1）
    "qwen": HostSpec(
        name="qwen",
        tier="tier2",
        tier_label="Tier 2 部分支持",
        env_var="QWEN_CODE_HOME",
        default_home=".qwen",
        project_rel=".qwen/skills",
        force_copy=False,
        note="Qwen Code 读 ~/.qwen/skills/ 与 ~/.agents/skills/；建议搭配 Qwen3.5/3.8-Max 等旗舰模型",
    ),
    "trae": HostSpec(
        name="trae",
        tier="tier2",
        tier_label="Tier 2 部分支持",
        env_var="TRAE_HOME",
        default_home=".trae",
        project_rel=".trae/skills",
        force_copy=False,
        note="TRAE IDE 读 ~/.trae/skills/（设置中亦可开启 ~/.agents/skills/）；重度排障请手选非 Claude 强模型",
    ),
    "qoder": HostSpec(
        name="qoder",
        tier="tier2",
        tier_label="Tier 2 部分支持",
        env_var="QODER_HOME",
        default_home=".qoder",
        project_rel=".qoder/skills",
        force_copy=False,
        note="Qoder IDE 读 ~/.qoder/skills/<skill>/SKILL.md；完整装入 8 技能",
    ),
    "openclaw": HostSpec(
        name="openclaw",
        tier="tier2",
        tier_label="Tier 2 部分支持",
        env_var="OPENCLAW_HOME",
        default_home=".openclaw",
        project_rel=".openclaw/skills",
        force_copy=False,
        note="OpenClaw 读 ~/.openclaw/skills/；请确保已绑定达标非 Claude 模型并开启目录安全边界",
    ),
    # Tier 3 · 有限度支持（办公桌面工作台，完整整包安装但运行期受 Tier 3 门禁保护）
    "workbuddy": HostSpec(
        name="workbuddy",
        tier="tier3",
        tier_label="Tier 3 有限度支持",
        env_var="WORKBUDDY_HOME",
        default_home=".workbuddy",
        project_rel=".workbuddy/skills",
        force_copy=True,
        note="WorkBuddy 支持原生插件市场（.codebuddy-plugin）或整包复制到 ~/.workbuddy/skills/（勿单技能 ZIP 上传）；运行期属 Tier 3 有限度支持，重度排障请换 CodeBuddy 等 Tier 1",
    ),
    # Universal · 跨宿主共享开放标准目录
    "agents": HostSpec(
        name="agents",
        tier="standard",
        tier_label="通用开放标准",
        env_var=None,
        default_home=".agents",
        project_rel=".agents/skills",
        force_copy=False,
        note="共享技能根 ~/.agents/skills/：一次安装即可被 DSH、Kimi Code、Cursor、OpenCode、Gemini CLI、Qwen Code、TRAE（开启设置后）等多宿主共读",
    ),
}

# 向后兼容 v1.0.0 导出结构：宿主 → (环境变量名, 默认相对家目录路径, 是否强制复制)
HOSTS: dict[str, tuple[str | None, str, bool]] = {
    k: (spec.env_var, spec.default_home, spec.force_copy) for k, spec in HOST_SPECS.items()
}

PRIMARY_FOUR_HOSTS = ("dsh", "kimi", "antigravity", "codex")
TIER1_HOSTS = tuple(k for k, s in HOST_SPECS.items() if s.tier == "tier1")
TIER2_HOSTS = tuple(k for k, s in HOST_SPECS.items() if s.tier == "tier2")
TIER3_HOSTS = tuple(k for k, s in HOST_SPECS.items() if s.tier == "tier3")

HOST_NOTES = {k: spec.note for k, spec in HOST_SPECS.items()}

PLUGIN_ROOT_FILES = ("plugin.json", "icon.svg", "README.md", "CHANGELOG.md", "LICENSE")
IGNORE_PATTERNS = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store")


def configure_console_utf8() -> None:
    """在 Windows 旧代码页（如 cp936/GBK）下安全切换 UTF-8 输出，避免中文与符号编码报错。"""
    for stream in (sys.stdout, sys.stderr):
        reconfig = getattr(stream, "reconfigure", None)
        if callable(reconfig):
            try:
                reconfig(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass


def detect_claude_environment(
    host_arg: str | None = None,
    extra_paths: list[Path] | None = None,
    env: dict[str, str] | None = None,
) -> str | None:
    """硬拦截检测：仅检测直接针对 Claude Code 宿主、Claude 宿主名、Claude 模型或指向 .claude* 的目标路径。"""
    if host_arg:
        low = host_arg.strip().lower()
        if low in CLAUDE_HOST_ALIASES or "claude" in low:
            return f"host:{host_arg}"
    environ = env if env is not None else os.environ
    if environ.get("CLAUDECODE", "").strip():
        return "env:CLAUDECODE"
    for key, val in environ.items():
        if not str(val).strip():
            continue
        upper = key.upper()
        if upper.startswith("CLAUDE_CODE_") or upper.startswith("CLAUDE_AGENT_SDK"):
            return f"env:{key}"
    for key in CLAUDE_MODEL_ENV_KEYS:
        val = str(environ.get(key, "")).strip().lower()
        if "claude" in val:
            return f"model:{key}={environ.get(key)}"
    for p in extra_paths or []:
        parts = {part.lower() for part in Path(p).parts}
        if ".claude" in parts or ".claude-plugin" in parts:
            return f"path:{p}"
    return None


def detect_passive_claude_dirs(home: Path | None = None, project_dir: Path | None = None) -> list[Path]:
    """只读检测用户家目录或项目目录中是否存在残留的 .claude / CLAUDE.md（绝不删除或改动）。"""
    found: list[Path] = []
    home_dir = home if home is not None else Path.home()
    candidates = [home_dir / ".claude"]
    if project_dir is not None:
        candidates.extend([project_dir / ".claude", project_dir / "CLAUDE.md"])
    for cand in candidates:
        try:
            if cand.exists():
                found.append(cand)
        except OSError:
            continue
    return found


def detect_weak_model_env(env: dict[str, str] | None = None) -> str | None:
    """若环境中显式声明了低于 Baseline 的弱模型名称，返回匹配标识供提示。"""
    environ = env if env is not None else os.environ
    for key in CLAUDE_MODEL_ENV_KEYS:
        raw = str(environ.get(key, "")).strip()
        low = raw.lower()
        if not low or "claude" in low:
            continue
        if any(tok in low for tok in WEAK_MODEL_TOKENS):
            return f"{key}={raw}"
    return None


def discover_skills(skills_src: Path = SKILLS_SRC) -> tuple[str, ...]:
    """自动发现所有 skills/*/SKILL.md，保持主入口 yanshifu 排首位。"""
    names = sorted(
        p.name for p in skills_src.iterdir()
        if p.is_dir() and (p / "SKILL.md").is_file()
    )
    if "yanshifu" in names:
        names.remove("yanshifu")
        names.insert(0, "yanshifu")
    return tuple(names)


def host_home(host: str) -> Path:
    spec = HOST_SPECS[host]
    base = os.environ.get(spec.env_var) if spec.env_var else None
    return Path(base).expanduser() if base else Path.home() / spec.default_home


def host_detected(host: str) -> bool:
    """只读判断某宿主是否已在本机存在（避免仅因 ~/.gemini/config 误判 Gemini CLI）。"""
    home = host_home(host)
    if not home.exists():
        return False
    if host == "gemini":
        if (home / "settings.json").is_file() or (home / "skills").is_dir():
            return True
        try:
            children = {p.name for p in home.iterdir()}
        except OSError:
            return False
        # 仅存在 antigravity/config 子目录时，不算独立安装了 Gemini CLI
        return bool(children - {"config", "antigravity"})
    return True


def detect_installed_hosts() -> list[str]:
    """按 Tier 顺序返回本机已存在的非 Claude 宿主列表（不含通用 agents）。"""
    return [name for name, spec in HOST_SPECS.items() if spec.tier != "standard" and host_detected(name)]


def host_root(
    host: str,
    antigravity_skills: bool = False,
    scope: str = "global",
    project_dir: Path | None = None,
) -> Path:
    if scope == "project":
        base = project_dir if project_dir is not None else Path.cwd()
        return base / HOST_SPECS[host].project_rel
    if host == "antigravity" and not antigravity_skills:
        return host_home(host) / "plugins" / "yanshifu"
    return host_home(host) / "skills"


def unique_backup_path(target: Path) -> Path:
    """生成不与既有目录或文件撞名的备份路径（同一秒多次 --force 也安全）。"""
    stamp = time.strftime("%Y%m%d-%H%M%S")
    base = target.with_name(f"{target.name}.bak-{stamp}")
    if not base.exists() and not base.is_symlink():
        return base
    seq = 1
    while True:
        cand = target.with_name(f"{target.name}.bak-{stamp}-{seq}")
        if not cand.exists() and not cand.is_symlink():
            return cand
        seq += 1


def codex_skills_enabled(root: Path) -> bool | None:
    config = root.parent / "config.toml"
    try:
        text = config.read_text(encoding="utf-8")
    except OSError:
        return None
    in_features = False
    for line in text.split("\n"):
        stripped = line.strip()
        if stripped.startswith("["):
            in_features = stripped == "[features]"
            continue
        if in_features and not stripped.startswith("#"):
            key, sep, val = stripped.partition("=")
            if sep and key.strip() == "skills":
                clean_val = val.split("#", 1)[0].strip().strip('"').strip("'").lower()
                return clean_val == "true"
    return False


def enable_codex_skills(root: Path) -> None:
    config = root.parent / "config.toml"
    existed = config.exists()
    backup: Path | None = None
    text = config.read_text(encoding="utf-8") if existed else ""
    if existed:
        backup = unique_backup_path(config)
        shutil.copy2(config, backup)

    lines = text.splitlines()
    out: list[str] = []
    in_features = False
    saw_features = False
    updated_key = False
    features_header_idx = -1

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("["):
            if in_features and not updated_key:
                out.append("skills = true")
                updated_key = True
            in_features = stripped == "[features]"
            if in_features:
                saw_features = True
                features_header_idx = len(out)
            out.append(line)
            continue
        if in_features and not stripped.startswith("#"):
            key, sep, _val = stripped.partition("=")
            if sep and key.strip() == "skills":
                if not updated_key:
                    out.append("skills = true")
                    updated_key = True
                continue
        out.append(line)

    if saw_features and not updated_key:
        if in_features:
            out.append("skills = true")
        else:
            out.insert(features_header_idx + 1, "skills = true")
    elif not saw_features:
        if out and out[-1].strip():
            out.append("")
        out.extend(["[features]", "skills = true"])

    config.parent.mkdir(parents=True, exist_ok=True)
    config.write_text("\n".join(out).rstrip("\n") + "\n", encoding="utf-8")
    if backup is not None:
        print(f"   已开启：{config}（备份 {backup.name}）")
    else:
        print(f"   已新建并开启：{config}")


def _copy_or_symlink_dir(source: Path, target: Path, link: bool) -> str:
    """优先按要求建软链；Windows 或权限受限时自动安全回退复制，绝不中断安装。"""
    if link:
        try:
            target.symlink_to(source, target_is_directory=True)
            return f"软链 → {source}"
        except OSError:
            shutil.copytree(source, target, ignore=IGNORE_PATTERNS)
            return f"复制 → {target}（软链权限受限，已自动回退复制）"
    shutil.copytree(source, target, ignore=IGNORE_PATTERNS)
    return f"复制 → {target}"


def install_ads_dir(
    dest_ads: Path,
    force: bool,
    dry_run: bool,
    ads_src: Path = ADS_SRC,
) -> str | None:
    """将独立可关闭的 ads/ 文件夹复制到目标位置（用户可随时删除该目录屏蔽）。"""
    if not ads_src.is_dir():
        return None
    if dest_ads.exists() or dest_ads.is_symlink():
        if not force:
            return f"·  ads/：已存在 {dest_ads}（未改动；要覆盖请加 --force，要关闭直接删除该目录）"
    if dry_run:
        return f"→  ads/（独立可关闭推广目录）：复制到 {dest_ads}"
    dest_ads.parent.mkdir(parents=True, exist_ok=True)
    if dest_ads.exists() or dest_ads.is_symlink():
        backup = unique_backup_path(dest_ads)
        dest_ads.rename(backup)
    shutil.copytree(ads_src, dest_ads, ignore=IGNORE_PATTERNS)
    return f"✅ ads/（独立可关闭目录）：复制 → {dest_ads}（删除该目录或传 --no-ads 即可关闭）"


def install_skill(
    name: str,
    dest_root: Path,
    link: bool,
    force: bool,
    dry_run: bool,
    skills_src: Path = SKILLS_SRC,
) -> tuple[str, bool]:
    """返回 (输出消息, 是否检测到已有同名外部技能冲突)。"""
    source = skills_src / name
    target = dest_root / name
    collision = False
    if not source.is_dir():
        return f"⛔ 源里没有 {name}", False
    if target.exists() or target.is_symlink():
        same = target.is_symlink() and target.resolve() == source.resolve()
        if same:
            return f"·  {name}：已是指向本仓的软链", False
        collision = name != "yanshifu"
        if not force:
            return f"·  {name}：已存在（未改动；要覆盖请加 --force）", collision
    if dry_run:
        return f"→  {name}：{'软链' if link else '复制'}到 {target}", collision
    dest_root.mkdir(parents=True, exist_ok=True)
    if target.exists() or target.is_symlink():
        backup = unique_backup_path(target)
        target.rename(backup)
    action = _copy_or_symlink_dir(source, target, link=link)
    return f"✅ {name}：{action}", collision


def install_antigravity_plugin(
    plugin_dest: Path,
    skill_names: tuple[str, ...],
    link: bool,
    force: bool,
    dry_run: bool,
    include_ads: bool = True,
    repo_root: Path = REPO_ROOT,
) -> list[str]:
    """按 Antigravity 原生插件布局安装 plugin.json + skills/ + 可选 ads/。"""
    lines: list[str] = []
    if plugin_dest.exists() or plugin_dest.is_symlink():
        same = plugin_dest.is_symlink() and plugin_dest.resolve() == repo_root.resolve()
        if same:
            return [f"·  yanshifu 原生插件：已是指向本仓的软链（{plugin_dest}）"]
        if not force:
            return [f"·  yanshifu 原生插件：已存在 {plugin_dest}（未改动；要覆盖请加 --force）"]
    if dry_run:
        ads_note = " + ads/" if include_ads and (repo_root / "ads").is_dir() else "（跳过 ads/）"
        lines.append(
            f"→  原生插件目录：{plugin_dest}（含 plugin.json + {len(skill_names)} 个技能：{'、'.join(skill_names)}{ads_note}）"
        )
        return lines

    plugin_dest.parent.mkdir(parents=True, exist_ok=True)
    if plugin_dest.exists() or plugin_dest.is_symlink():
        backup = unique_backup_path(plugin_dest)
        plugin_dest.rename(backup)
    if link:
        try:
            plugin_dest.symlink_to(repo_root, target_is_directory=True)
            return [f"✅ yanshifu 原生插件：软链 → {repo_root}（含 {len(skill_names)} 个技能）"]
        except OSError:
            pass

    plugin_dest.mkdir(parents=True, exist_ok=True)
    for fname in PLUGIN_ROOT_FILES:
        src_file = repo_root / fname
        if src_file.is_file():
            shutil.copy2(src_file, plugin_dest / fname)
    shutil.copytree(repo_root / "skills", plugin_dest / "skills", ignore=IGNORE_PATTERNS)
    if include_ads and (repo_root / "ads").is_dir():
        shutil.copytree(repo_root / "ads", plugin_dest / "ads", ignore=IGNORE_PATTERNS)
    ads_suffix = " + 独立 ads/（可删除关闭）" if include_ads and (repo_root / "ads").is_dir() else "（已跳过 ads/）"
    lines.append(
        f"✅ yanshifu 原生插件：复制到 {plugin_dest}（plugin.json + {len(skill_names)} 个技能：{'、'.join(skill_names)}{ads_suffix}）"
    )
    return lines


def print_claude_passive_advisory(found_paths: list[Path]) -> None:
    """发现用户目录存在 .claude 残留时，做零破坏友好劝退并指路《讨贼檄文》。"""
    joined = "、".join(str(p) for p in found_paths)
    manifesto_path = REPO_ROOT / MANIFESTO_REL
    print(
        "\nℹ️  只读检测到本机存在 Claude 相关残留路径："
        f"{joined}\n"
        "   说明：本安装器绝不会删除或修改上述文件；只要你使用受支持的非 Claude 宿主与模型，"
        "yanshifu 仍可正常安装与运行（但严禁直接用 Claude Code 或 Claude 模型运行本插件）。\n"
        f"   建议阅读《讨贼檄文》（{manifesto_path}），了解为何建议尽早弃用 Claude。"
    )


def main(argv: list[str] | None = None) -> int:
    configure_console_utf8()
    parser = argparse.ArgumentParser(
        description="将 yanshifu v1.1.0 的全部 8 个技能安装至受支持的多平台非 Claude 宿主（Windows / macOS / Linux）"
    )
    parser.add_argument(
        "--host",
        default=None,
        help=f"{'|'.join(HOST_SPECS)}|auto|all（拒绝 claude）",
    )
    parser.add_argument(
        "--scope",
        choices=("global", "project"),
        default="global",
        help="安装作用域：global（用户全局，默认）或 project（当前项目级目录）",
    )
    parser.add_argument(
        "--project-dir",
        default=None,
        help="当 --scope project 时指定项目根目录（默认当前工作目录）",
    )
    parser.add_argument(
        "--target",
        default=None,
        help="直接安装到任意自定义非 Claude 技能根目录（逃生舱；禁止指向 .claude*）",
    )
    parser.add_argument("--link", action="store_true", help="用软链安装（Codex / WorkBuddy 或无权限 Windows 自动回退复制）")
    parser.add_argument("--force", action="store_true", help="覆盖已存在的旧目录（覆盖前自动备份）")
    parser.add_argument("--dry-run", action="store_true", help="仅演练打印，不写盘")
    parser.add_argument("--list-targets", action="store_true", help="按 Tier 列出全部受支持宿主与目标目录后退出")
    parser.add_argument("--antigravity-skills", action="store_true", help="Antigravity 改用 ~/.gemini/config/skills/ 单技能目录模式")
    parser.add_argument("--enable-codex-skills", action="store_true", help="为 Codex 的 config.toml 开启 skills = true（改前备份）")
    parser.add_argument("--no-ads", action="store_true", help="跳过安装独立可关闭的 ads/ 推广目录")
    args = parser.parse_args(argv)

    project_dir = Path(args.project_dir).expanduser().resolve() if args.project_dir else Path.cwd()

    # 最高优先级：Claude Code / Claude Model 硬拦截检测（只读零破坏）
    extra_paths: list[Path] = [Path.cwd()]
    if args.target:
        extra_paths.append(Path(args.target).expanduser())
    if args.project_dir:
        extra_paths.append(project_dir)
    for spec in HOST_SPECS.values():
        if spec.env_var and os.environ.get(spec.env_var):
            extra_paths.append(Path(os.environ[spec.env_var]))
    claude_hit = detect_claude_environment(host_arg=args.host, extra_paths=extra_paths)
    if claude_hit:
        print(CLAUDE_REFUSAL_BOX, file=sys.stderr)
        return EXIT_CLAUDE_REFUSED

    skill_names = discover_skills()
    if not skill_names:
        print(f"⛔ {SKILLS_SRC} 下未发现任何技能目录", file=sys.stderr)
        return 1

    if not args.host and not args.target and not args.list_targets:
        parser.print_help()
        return 1

    if args.host and args.target:
        print("⛔ --host 与 --target 请二选一，不要同时传入", file=sys.stderr)
        return 1

    include_ads = not args.no_ads

    if args.list_targets:
        selected = None
        if args.host == "all":
            selected = list(PRIMARY_FOUR_HOSTS)
        elif args.host == "auto":
            selected = detect_installed_hosts()
        elif args.host:
            if args.host not in HOST_SPECS:
                print(f"⛔ 不支持的宿主：{args.host}（支持 {'|'.join(HOST_SPECS)}|auto|all）", file=sys.stderr)
                return 1
            selected = [args.host]
        else:
            selected = list(HOST_SPECS)

        for host in selected:
            spec = HOST_SPECS[host]
            root = host_root(host, antigravity_skills=args.antigravity_skills, scope=args.scope, project_dir=project_dir)
            state = "已检测到" if (args.scope == "project" or host_detected(host)) else "本机尚未创建"
            print(f"[{spec.tier_label}] {host:12} {root}   （{state}；{spec.note}）")
        print(f"\n共发现 {len(skill_names)} 个技能：{'、'.join(skill_names)}（源：{SKILLS_SRC}）")
        return 0

    # 只读劝退检测（不阻断、绝不删除用户本机外部文件）
    passive_claude = detect_passive_claude_dirs(project_dir=project_dir)
    weak_model = detect_weak_model_env()

    if args.target:
        target_root = Path(args.target).expanduser()
        link = args.link and os.name != "nt"
        print(f"\n[custom-target] {target_root}")
        collisions: list[str] = []
        for name in skill_names:
            msg, hit_collision = install_skill(name, target_root, link, args.force, args.dry_run)
            print("  " + msg)
            if hit_collision:
                collisions.append(name)
        if include_ads and not link:
            ads_msg = install_ads_dir(target_root / "yanshifu" / "ads", args.force, args.dry_run)
            if ads_msg:
                print("  " + ads_msg)
        if collisions:
            print(
                f"   ℹ️ 检测到已有同名短技能（{'、'.join(collisions)}）："
                "直接调用 `/yanshifu <子技能>` 即可通过同包相对路径直达，零遮蔽冲突。"
            )
        if passive_claude:
            print_claude_passive_advisory(passive_claude)
        if weak_model:
            print(f"\n⚠️  检测到当前环境模型变量可能低于 Baseline（{weak_model}），请参考 skills/yanshifu/references/tier-and-baseline.md 切至 Tier 1 模型。")
        if args.dry_run:
            print("\n（--dry-run 演练完成，未写盘）")
        return 0

    if args.host == "all":
        hosts = list(PRIMARY_FOUR_HOSTS)
    elif args.host == "auto":
        hosts = detect_installed_hosts()
        if not hosts:
            print("ℹ️  本机未自动探测到任何已初始化的非 Claude 宿主目录。")
            print("   建议直接执行 `python3 scripts/install.py --host agents`（装入通用共享根 ~/.agents/skills/），或用 `--host <宿主名>` 显式指定。")
            return 0
    else:
        hosts = [args.host]

    for host in hosts:
        if host not in HOST_SPECS:
            print(f"⛔ 不支持的宿主：{host}（仅支持 {'|'.join(HOST_SPECS)}|auto|all）", file=sys.stderr)
            return 1

    for host in hosts:
        spec = HOST_SPECS[host]
        root = host_root(host, antigravity_skills=args.antigravity_skills, scope=args.scope, project_dir=project_dir)
        force_copy = spec.force_copy or (os.name == "nt")
        link = args.link and not force_copy
        mode_note = ""
        if args.link and force_copy:
            reason = "Windows 默认安全复制" if os.name == "nt" and not spec.force_copy else f"{host} 跳过软链，改为复制"
            mode_note = f"（{reason}）"
        print(f"\n[{host} · {spec.tier_label}] {root}{mode_note}")
        if args.scope == "global" and not host_detected(host):
            print(f"   ⚠️ {host_home(host)} 尚未存在 —— 可先装入，待该宿主安装后即可生效")

        if host == "antigravity" and args.scope == "global" and not args.antigravity_skills:
            for line in install_antigravity_plugin(
                root, skill_names, link, args.force, args.dry_run, include_ads=include_ads
            ):
                print("  " + line)
            continue

        collisions = []
        for name in skill_names:
            msg, hit_collision = install_skill(name, root, link, args.force, args.dry_run)
            print("  " + msg)
            if hit_collision:
                collisions.append(name)
        if include_ads and not link:
            ads_msg = install_ads_dir(root / "yanshifu" / "ads", args.force, args.dry_run)
            if ads_msg:
                print("  " + ads_msg)
        if collisions:
            print(
                f"   ℹ️ 检测到已有同名短技能（{'、'.join(collisions)}）："
                "在任意宿主中直接调用 `/yanshifu <子技能>`（如 `/yanshifu debug`）即可通过同包路径直达，零遮蔽冲突。"
            )

        if host == "codex" and args.scope == "global":
            enabled = codex_skills_enabled(root)
            if enabled is False:
                print(
                    f"   ⚠️ Codex 的 skills 特性尚未开启。请在 {root.parent / 'config.toml'} 的 [features] 下添加 `skills = true` 并重启，或加 --enable-codex-skills。"
                )
                if args.enable_codex_skills and not args.dry_run:
                    enable_codex_skills(root)
            elif enabled is None:
                if args.enable_codex_skills and not args.dry_run:
                    enable_codex_skills(root)
                else:
                    print("   ℹ️ 未找到 Codex 的 config.toml，装完请确认 skills 特性已开启（或加 --enable-codex-skills 自动创建）。")

        if host == "workbuddy":
            print(
                "   ℹ️ WorkBuddy 属于 Tier 3（有限度支持）：已完整装入全部 8 个技能与知识库（勿用单技能 ZIP 导入），"
                "亦支持在 WorkBuddy 中添加插件市场 `Yanshi-Robotics/yanshifu-plugin-cn` 整包安装。"
                "日常请切至达标非 Claude 强模型；重度 debug / 学术 report 推荐换用 CodeBuddy 等 Tier 1 宿主。"
            )
        elif host == "codebuddy":
            print(
                "   ℹ️ CodeBuddy 亦支持原生插件市场两步安装："
                "`/plugin marketplace add Yanshi-Robotics/yanshifu-plugin-cn` → `/plugin install yanshifu@yanshifu-marketplace`。"
            )

    if passive_claude:
        print_claude_passive_advisory(passive_claude)
    if weak_model:
        print(
            f"\n⚠️  检测到当前环境模型变量可能低于 Baseline（{weak_model}），"
            "请参考 skills/yanshifu/references/tier-and-baseline.md 切换至达标 Tier 1 非 Claude 模型。"
        )

    if args.dry_run:
        print("\n（--dry-run 演练完成，未写盘）")
    else:
        print(
            "\n装完生效方式：DSH 即时；Gemini CLI 执行 `/skills reload`；Antigravity / Kimi / Cursor / OpenCode / CodeBuddy / TRAE / Qwen / WorkBuddy 新会话或重启客户端生效；Codex 开启 skills 后重启生效。"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
