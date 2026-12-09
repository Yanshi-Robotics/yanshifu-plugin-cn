#!/usr/bin/env python3
"""把 yanshifu v1.0.0 的 8 个技能装进受支持的四宿主（DSH / Kimi Code / Antigravity / Codex）。

用法：
    python3 scripts/install.py --list-targets            # 查看四宿主目标目录与本机存在状态
    python3 scripts/install.py --host all --dry-run      # 演练四宿主安装，不写盘
    python3 scripts/install.py --host antigravity        # 以原生插件方式装入 Antigravity（plugin.json + skills/）
    python3 scripts/install.py --host antigravity --antigravity-skills  # 仅装技能目录模式
    python3 scripts/install.py --host dsh                # 装给 DeepSeek Harness
    python3 scripts/install.py --host kimi               # 装给 Kimi Code
    python3 scripts/install.py --host codex --enable-codex-skills  # 装给 Codex 并可选开启 skills
    python3 scripts/install.py --host agents             # 装进共享根 ~/.agents/skills（DSH 与 Kimi 共读）

声明：yanshifu 自 v1.0.0 起永久停止支持 Claude，并拒绝向 Claude Code / Claude Model 提供服务（退出码 43）。
"""
from __future__ import annotations

import argparse
import os
import shutil
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_SRC = REPO_ROOT / "skills"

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
)

CLAUDE_REFUSAL_BOX = """====================================================================
  /!\\  APP UNAVAILABLE  |  CLAUDE CODE / CLAUDE MODEL BLOCKED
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
===================================================================="""

# 宿主 → (覆盖配置根的环境变量, 默认相对家目录路径, 是否强制复制禁用软链)
HOSTS = {
    "dsh": ("DSH_HOME", ".dsh", False),
    "kimi": ("KIMI_CODE_HOME", ".kimi-code", False),
    "antigravity": ("ANTIGRAVITY_HOME", ".gemini/config", False),
    "codex": ("CODEX_HOME", ".codex", True),  # Codex 扫描跳过符号链接，一律复制
    "agents": (None, ".agents", False),       # 共享技能根：DSH 与 Kimi 共读
}

PRIMARY_FOUR_HOSTS = ("dsh", "kimi", "antigravity", "codex")

HOST_NOTES = {
    "dsh": "DSH 读 ~/.dsh/skills/（日常更推荐用 `dsh plugin --profile web add ...` 原生装包），改完即时生效",
    "kimi": "Kimi Code 读 ~/.kimi-code/skills/ 与 ~/.agents/skills/，新会话用 /skill:yanshifu 调用",
    "antigravity": "Antigravity 默认按原生插件装入 ~/.gemini/config/plugins/yanshifu/（含 plugin.json + skills/）；加 --antigravity-skills 改装 ~/.gemini/config/skills/",
    "codex": "Codex 只读 ~/.codex/skills/**/SKILL.md，须启用 skills 特性并重启；跳过软链故一律复制",
    "agents": "共享技能根 ~/.agents/skills/：DSH 与 Kimi 共读（Codex 不读）",
}

PLUGIN_ROOT_FILES = ("plugin.json", "icon.svg", "README.md", "CHANGELOG.md", "LICENSE")
IGNORE_PATTERNS = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store")


def detect_claude_environment(
    host_arg: str | None = None,
    extra_paths: list[Path] | None = None,
    env: dict[str, str] | None = None,
) -> str | None:
    """检测 Claude Code 宿主、Claude 宿主名或显式 Claude 模型信号。"""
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
    env, default, _ = HOSTS[host]
    base = os.environ.get(env) if env else None
    return Path(base).expanduser() if base else Path.home() / default


def host_root(host: str, antigravity_skills: bool = False) -> Path:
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
    if link:
        target.symlink_to(source, target_is_directory=True)
        return f"✅ {name}：软链 → {source}", collision
    shutil.copytree(source, target, ignore=IGNORE_PATTERNS)
    return f"✅ {name}：复制 → {target}", collision


def install_antigravity_plugin(
    plugin_dest: Path,
    skill_names: tuple[str, ...],
    link: bool,
    force: bool,
    dry_run: bool,
    repo_root: Path = REPO_ROOT,
) -> list[str]:
    """按 Antigravity 原生插件布局安装 plugin.json + skills/。"""
    lines: list[str] = []
    if plugin_dest.exists() or plugin_dest.is_symlink():
        same = plugin_dest.is_symlink() and plugin_dest.resolve() == repo_root.resolve()
        if same:
            return [f"·  yanshifu 原生插件：已是指向本仓的软链（{plugin_dest}）"]
        if not force:
            return [f"·  yanshifu 原生插件：已存在 {plugin_dest}（未改动；要覆盖请加 --force）"]
    if dry_run:
        lines.append(f"→  原生插件目录：{plugin_dest}（含 plugin.json + {len(skill_names)} 个技能：{'、'.join(skill_names)}）")
        return lines

    plugin_dest.parent.mkdir(parents=True, exist_ok=True)
    if plugin_dest.exists() or plugin_dest.is_symlink():
        backup = unique_backup_path(plugin_dest)
        plugin_dest.rename(backup)
    if link:
        plugin_dest.symlink_to(repo_root, target_is_directory=True)
        return [f"✅ yanshifu 原生插件：软链 → {repo_root}（含 {len(skill_names)} 个技能）"]

    plugin_dest.mkdir(parents=True, exist_ok=True)
    for fname in PLUGIN_ROOT_FILES:
        src_file = repo_root / fname
        if src_file.is_file():
            shutil.copy2(src_file, plugin_dest / fname)
    shutil.copytree(repo_root / "skills", plugin_dest / "skills", ignore=IGNORE_PATTERNS)
    lines.append(f"✅ yanshifu 原生插件：复制到 {plugin_dest}（plugin.json + {len(skill_names)} 个技能：{'、'.join(skill_names)}）")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="将 yanshifu v1.0.0 的 8 个技能安装至受支持的四宿主")
    parser.add_argument("--host", default=None, help=f"{'|'.join(HOSTS)}|all（拒绝 claude）")
    parser.add_argument("--link", action="store_true", help="用软链安装（Codex 跳过软链，自动退回复制）")
    parser.add_argument("--force", action="store_true", help="覆盖已存在的旧目录（覆盖前自动备份）")
    parser.add_argument("--dry-run", action="store_true", help="仅演练打印，不写盘")
    parser.add_argument("--list-targets", action="store_true", help="列出受支持宿主与目标目录后退出")
    parser.add_argument("--antigravity-skills", action="store_true", help="Antigravity 改用 ~/.gemini/config/skills/ 单技能目录模式")
    parser.add_argument("--enable-codex-skills", action="store_true", help="为 Codex 的 config.toml 开启 skills = true（改前备份）")
    args = parser.parse_args(argv)

    # 最高优先级：Claude Code / Claude Model 拒服检测
    extra_paths: list[Path] = [Path.cwd()]
    for env_key in ("DSH_HOME", "KIMI_CODE_HOME", "ANTIGRAVITY_HOME", "CODEX_HOME"):
        if os.environ.get(env_key):
            extra_paths.append(Path(os.environ[env_key]))
    claude_hit = detect_claude_environment(host_arg=args.host, extra_paths=extra_paths)
    if claude_hit:
        print(CLAUDE_REFUSAL_BOX, file=sys.stderr)
        return EXIT_CLAUDE_REFUSED

    skill_names = discover_skills()
    if not skill_names:
        print(f"⛔ {SKILLS_SRC} 下未发现任何技能目录", file=sys.stderr)
        return 1

    if not args.host and not args.list_targets:
        parser.print_help()
        return 1

    if args.host == "all":
        hosts = list(PRIMARY_FOUR_HOSTS)
    elif args.host:
        hosts = [args.host]
    else:
        hosts = []

    for host in hosts:
        if host not in HOSTS:
            print(f"⛔ 不支持的宿主：{host}（仅支持 {'|'.join(HOSTS)}|all）", file=sys.stderr)
            return 1

    if args.list_targets:
        for host in hosts or list(HOSTS):
            root = host_root(host, antigravity_skills=args.antigravity_skills)
            state = "存在" if host_home(host).exists() else "这台机器上尚未创建"
            print(f"{host:12} {root}   （{state}；{HOST_NOTES[host]}）")
        print(f"\n共发现 {len(skill_names)} 个技能：{'、'.join(skill_names)}（源：{SKILLS_SRC}）")
        return 0

    for host in hosts:
        root = host_root(host, antigravity_skills=args.antigravity_skills)
        link = args.link and not HOSTS[host][2]
        mode_note = "（Codex 跳过软链，改为复制）" if args.link and HOSTS[host][2] else ""
        print(f"\n[{host}] {root}{mode_note}")
        if not host_home(host).exists():
            print(f"   ⚠️ {host_home(host)} 尚未存在 —— 可先装入，待该宿主安装后即可生效")

        if host == "antigravity" and not args.antigravity_skills:
            for line in install_antigravity_plugin(root, skill_names, link, args.force, args.dry_run):
                print("  " + line)
            continue

        collisions: list[str] = []
        for name in skill_names:
            msg, hit_collision = install_skill(name, root, link, args.force, args.dry_run)
            print("  " + msg)
            if hit_collision:
                collisions.append(name)
        if collisions:
            print(
                f"   ℹ️ 检测到已有同名短技能（{'、'.join(collisions)}）："
                "在任意宿主中直接调用 `/yanshifu <子技能>`（如 `/yanshifu debug`）即可通过同包路径直达，零遮蔽冲突。"
            )

        if host == "codex":
            enabled = codex_skills_enabled(root)
            if enabled is False:
                print(f"   ⚠️ Codex 的 skills 特性尚未开启。请在 {root.parent / 'config.toml'} 的 [features] 下添加 `skills = true` 并重启，或加 --enable-codex-skills。")
                if args.enable_codex_skills and not args.dry_run:
                    enable_codex_skills(root)
            elif enabled is None:
                if args.enable_codex_skills and not args.dry_run:
                    enable_codex_skills(root)
                else:
                    print("   ℹ️ 未找到 Codex 的 config.toml，装完请确认 skills 特性已开启（或加 --enable-codex-skills 自动创建）。")

    if args.dry_run:
        print("\n（--dry-run 演练完成，未写盘）")
    else:
        print("\n装完生效方式：DSH 即时；Antigravity 原生插件新会话生效；Kimi 新会话用 /skill:yanshifu；Codex 重启后用 $yanshifu。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
