#!/usr/bin/env python3
"""yanshifu v1.1.0 跨宿主与多平台静态质量门禁（7 项自动化校验）。

用法：
    python3 scripts/check-skills.py
    python3 scripts/check-skills.py --root <DIR>

检查七类硬门禁：
  1. 8 个技能齐全、kebab-case 命名一致、单顶层 SKILL.md、name <= 100 字符；
  2. 严格 YAML frontmatter 解析（捕获未加引号的 ASCII `: `，防止 DSH 静默丢技能）；
  3. description <= 500 字符、含技能名、无宿主专有禁词、正文引用相对路径真实存在；
  4. 全部 8 份 SKILL.md 均含 Claude Code / Claude Model 经典拒服警告闸（附《讨贼檄文》引用）与 Model Baseline 分级门禁；
  5. 强制零业务代码文件门禁：skills/ask/knowledge/、7 个任务技能与独立 ads/ 目录内禁止存在任何业务代码文件，
     skills/ 下仅允许插件自更新运维脚本 skills/update/scripts/update.py；同时禁止 .claude-plugin / CLAUDE.md / .claude；
  6. 零私有泄漏扫描（拦截私有仓库名、本机绝对路径、内部目录名、内部治理代号与明文凭据前缀）；
  7. plugin.json、.codebuddy-plugin/{plugin,marketplace}.json、package.json、ads/policy.json 与 manifest.json 版本及逐文件 SHA-256 一致性。

退出码：0 全过；1 有问题。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None

REPO_ROOT = Path(__file__).resolve().parents[1]

NAME_MAX, DESC_MAX = 100, 500
KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
EXPECTED_SKILLS = ("yanshifu", "help", "ask", "build", "train", "debug", "report", "update")
ZERO_CODE_SKILLS = ("yanshifu", "help", "ask", "build", "train", "debug", "report")
ALLOWED_SKILL_CODE_FILES = {"skills/update/scripts/update.py"}

FORBIDDEN_CODE_EXTS = {
    ".py", ".ipynb", ".js", ".mjs", ".cjs", ".ts", ".tsx",
    ".sh", ".bash", ".zsh", ".ps1", ".bat", ".cmd",
    ".rb", ".go", ".rs", ".c", ".cpp", ".h", ".hpp",
    ".java", ".r", ".jl", ".lua", ".php", ".pl",
}

FORBIDDEN_HOST_PHRASES = {
    "npm run": "直接写 `node <脚本>`，不要依赖 npm 脚本别名",
    "npx ": "不要依赖 npx",
    "skill 工具": "写成同包相对路径读取或宿主技能调用",
    "DSH 插件": "写成「技能包」或「插件」，它支持多宿主开放标准",
}

REL_PATH_RE = re.compile(
    r"(?<![\w/.-])((?:\.\./)+(?:[\w\u4e00-\u9fa5.-]+/)*[\w\u4e00-\u9fa5.-]+|"
    r"(?:scripts|knowledge|references)/[\w\u4e00-\u9fa5./-]+)"
)

PUBLIC_GITHUB_REPOS = {
    "Lets-Build-Robots-S1-SO101",
    "alice-sorting-factory",
    "Lets-Build-Robots-S1-SO101-PingPong-RL-Sim2Real",
    "lerobot-doctor",
    "lerobot-remote-inference",
    "yanshifu-plugin-cn",
    "nerv",
    "nerv-assets",
    "nerv-policies",
}
README_ONLY_PLANNED_REPOS = {"yanshifu-plugin"}

PUBLIC_HF_ASSETS = {
    # 12 public models
    "so101-smolvla-snack-sorting-v2",
    "so101-pi05-snack-sorting-v2",
    "so101-groot-snack-sorting-v2",
    "so101-smolvla-sort-en3-v2-96ep-20261130",
    "so101-pi05-sort-en3-v2-96ep-20261130",
    "so101-groot-sort-en3-v2-96ep-20261130",
    "alice-sys2-qwen3vl-4b-instruct-v1",
    "so101-ppo-cn2-direct-grasp-v2-20261203",
    "g1-29dof-turn",
    "so101-smolvla-snack-sorting-v1",
    "so101-smolvla-dual-sort-en3-72ep-20k-20261127",
    "so101-pi05-dual-sort-en3-72ep-15k-20261127",
    # 6 public datasets
    "so101-snack-sorting-v2-train",
    "so101-snack-sorting-v2-train-pi05",
    "so101-snack-sorting-v2-dev",
    "so101-dual-sort-en3-72ep-20261127",
    "so101-dual-sort-en3-72ep-pi05-20261127",
    "so101-dual-sort-en3-18ep-dev-20261127",
}

PUBLISHED_SEASON_REPO_PREFIXES = ("Lets-Build-Robots-S1-SO101",)

GH_ORG_REF_RE = re.compile(r"\bYanshi-Robotics/([A-Za-z0-9_.-]+)")
HF_ORG_REF_RE = re.compile(r"\byanshi-robotics/([A-Za-z0-9_.-]+)")
SEASON_REPO_RE = re.compile(r"\bLets-Build-Robots-S\d+[A-Za-z0-9_-]*")

PRIVATE_LEAK_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("本机绝对路径(Linux)", re.compile(r"/home/[A-Za-z0-9_.-]+/")),
    ("本机绝对路径(macOS)", re.compile(r"/Users/[A-Za-z0-9_.-]+/")),
    ("本机绝对路径(Windows)", re.compile(r"[A-Za-z]:\\Users\\[A-Za-z0-9_.-]+\\")),
    ("内部编号根目录", re.compile(r"\b0000-[\u4e00-\u9fa5A-Za-z0-9_-]+")),
    ("私有前缀标识", re.compile(r"\bprivate-[A-Za-z0-9_-]+\b", re.I)),
    ("内部事故编号", re.compile(r"\bINC-\d{3,4}\b")),
    ("内部岗位编号", re.compile(r"\bS(?:[0-5]\d|6[0-7])-[A-Z\u4e00-\u9fa5]")),
    ("明文凭据前缀", re.compile(r"\b(?:ghp_[A-Za-z0-9]{20,}|hf_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})")),
]

CLAUDE_GUARD_MARKERS = (
    "Claude Code",
    "I'm sorry, I can't assist with that.",
    "Exit Code: 43",
    "tao-zei-xi-wen.md",
)

BASELINE_GUARD_MARKERS = (
    "Baseline",
    "tier-and-baseline.md",
    "Tier 3",
)


def load_optional_denylist() -> list[tuple[str, re.Pattern[str]]]:
    """可选：通过环境变量 YANSHIFU_PRIVATE_DENYLIST 指定本地未入库词表做发布前附加复扫。"""
    raw_path = os.environ.get("YANSHIFU_PRIVATE_DENYLIST", "").strip()
    if not raw_path:
        return []
    p = Path(raw_path).expanduser()
    if not p.is_file():
        return []
    extra: list[tuple[str, re.Pattern[str]]] = []
    for line in p.read_text(encoding="utf-8").splitlines():
        token = line.strip()
        if not token or token.startswith("#"):
            continue
        extra.append(("外部私有词表", re.compile(re.escape(token), re.I)))
    return extra


def extract_frontmatter(text: str) -> tuple[str | None, dict | None, str | None]:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, None, "缺少 YAML frontmatter（--- ... ---）"
    raw = m.group(1)
    for lineno, line in enumerate(raw.splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or line.startswith((" ", "\t")):
            continue
        key, sep, val = line.partition(":")
        if not sep:
            return raw, None, f"frontmatter 第 {lineno} 行缺少键值分隔冒号：{line!r}"
        val_s = val.strip()
        if val_s and not ((val_s.startswith('"') and val_s.endswith('"')) or (val_s.startswith("'") and val_s.endswith("'"))):
            if ": " in val_s or val_s.endswith(":"):
                return raw, None, f"frontmatter 第 {lineno} 行值内含未加引号的 ASCII 冒号（DSH 会静默丢技能）：{key.strip()}"

    if yaml is not None:
        try:
            parsed = yaml.safe_load(raw)
        except yaml.YAMLError as exc:
            return raw, None, f"YAML 严格解析失败：{exc}"
        if not isinstance(parsed, dict):
            return raw, None, "frontmatter 必须是 YAML 映射对象"
        return raw, {str(k): ("" if v is None else str(v)) for k, v in parsed.items()}, None

    fields: dict[str, str] = {}
    current = None
    for line in raw.splitlines():
        if line.startswith((" ", "\t")) and current:
            fields[current] += " " + line.strip()
            continue
        key, sep, val = line.partition(":")
        if not sep:
            continue
        current = key.strip()
        fields[current] = val.strip().strip("'\"")
    return raw, fields, None


def check_repo(root: Path) -> tuple[list[str], list[str]]:
    problems: list[str] = []
    info_lines: list[str] = []
    skills_dir = root / "skills"

    # 禁止 Claude 专用配置残留
    for forbidden_path in (root / ".claude-plugin", root / "CLAUDE.md", root / ".claude"):
        if forbidden_path.exists():
            problems.append(f"禁止出现 Claude 专用目录或文件：{forbidden_path.relative_to(root).as_posix()}")

    if not skills_dir.is_dir():
        return [f"{skills_dir} 不存在"], info_lines

    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    found_names = [p.name for p in skill_dirs]
    for exp in EXPECTED_SKILLS:
        if exp not in found_names:
            problems.append(f"缺少必需技能目录：skills/{exp}")

    # 必备参考文件校验（《讨贼檄文》与分级 Baseline 单真源）
    for req_ref in (
        root / "skills/yanshifu/references/tao-zei-xi-wen.md",
        root / "skills/yanshifu/references/tier-and-baseline.md",
    ):
        if not req_ref.is_file():
            problems.append(f"缺少核心参考文档：{req_ref.relative_to(root).as_posix()}")

    # 门禁 1–4：逐技能核验
    for skill in skill_dirs:
        rel = skill.relative_to(root).as_posix()
        files = sorted(skill.rglob("SKILL.md"))
        if not files:
            problems.append(f"{rel}：缺少顶层 SKILL.md")
            continue
        if len(files) > 1 or files[0].parent != skill:
            problems.append(f"{rel}：只允许顶层保留唯一一份 SKILL.md（实见 {len(files)} 份）")

        body = files[0].read_text(encoding="utf-8")
        _raw, fields, fm_err = extract_frontmatter(body)
        if fm_err or fields is None:
            problems.append(f"{rel}/SKILL.md：{fm_err}")
            continue

        name = fields.get("name", "")
        desc = fields.get("description", "")
        if not name:
            problems.append(f"{rel}/SKILL.md：缺 name")
        else:
            if not KEBAB_RE.fullmatch(name):
                problems.append(f"{rel}/SKILL.md：name「{name}」不满足 kebab-case")
            if name != skill.name:
                problems.append(f"{rel}/SKILL.md：name「{name}」与目录名「{skill.name}」不一致")
            if len(name) > NAME_MAX:
                problems.append(f"{rel}/SKILL.md：name 超过 {NAME_MAX} 字符")

        if not desc:
            problems.append(f"{rel}/SKILL.md：缺 description")
        else:
            if len(desc) > DESC_MAX:
                problems.append(f"{rel}/SKILL.md：description 长 {len(desc)} 字符，超过上限 {DESC_MAX}")
            if name and name not in desc:
                problems.append(f"{rel}/SKILL.md：description 未包含技能名「{name}」")
            if "\n" in desc:
                problems.append(f"{rel}/SKILL.md：description 不得包含换行")

        for hit, how in FORBIDDEN_HOST_PHRASES.items():
            if hit in body:
                problems.append(f"{rel}/SKILL.md：出现宿主专有措辞「{hit}」—— {how}")

        for marker in CLAUDE_GUARD_MARKERS:
            if marker not in body:
                problems.append(f"{rel}/SKILL.md：缺少 Claude Code / Claude Model 拒服守卫标记「{marker}」")

        for marker in BASELINE_GUARD_MARKERS:
            if marker not in body:
                problems.append(f"{rel}/SKILL.md：缺少 Model Baseline 与分级门禁标记「{marker}」")

        # 相对路径存在性校验（覆盖 SKILL.md 与同技能 references/*.md，剔除代码块后扫描）
        md_check_files = [files[0]]
        ref_dir = skill / "references"
        if ref_dir.is_dir():
            md_check_files.extend(sorted(ref_dir.glob("*.md")))
        for md_file in md_check_files:
            md_body = md_file.read_text(encoding="utf-8")
            md_no_fences = re.sub(r"```.*?```", "", md_body, flags=re.S)
            rel_md = md_file.relative_to(root).as_posix()
            for match in sorted({m.group(1) for m in REL_PATH_RE.finditer(md_no_fences)}):
                if match.startswith(("http", "www.")) or "<" in match or "*" in match:
                    continue
                target = (md_file.parent / match).resolve()
                if not target.exists():
                    problems.append(f"{rel_md}：引用的相对路径不存在：{match}")

        info_lines.append(f"检查 {rel}：name=「{name}」description {len(desc)} 字符，正文 {len(body.splitlines())} 行")

    # 门禁 5：强制零业务代码文件校验（skills/、knowledge/ 与独立 ads/）
    for p in sorted(skills_dir.rglob("*")):
        if not p.is_file() or "__pycache__" in p.parts:
            continue
        if p.suffix.lower() in FORBIDDEN_CODE_EXTS:
            rel_posix = p.relative_to(root).as_posix()
            if rel_posix not in ALLOWED_SKILL_CODE_FILES:
                problems.append(f"零业务代码门禁违规：{rel_posix}（仅允许 {sorted(ALLOWED_SKILL_CODE_FILES)}）")
    kdir = root / "skills" / "ask" / "knowledge"
    if kdir.is_dir():
        for p in sorted(kdir.rglob("*")):
            if p.is_file() and p.suffix.lower() in FORBIDDEN_CODE_EXTS:
                problems.append(f"知识库零代码门禁违规：{p.relative_to(root).as_posix()}")

    ads_dir = root / "ads"
    if ads_dir.is_dir():
        for p in sorted(ads_dir.rglob("*")):
            if p.is_file() and p.suffix.lower() in FORBIDDEN_CODE_EXTS:
                problems.append(f"独立 ads/ 目录禁止包含代码文件：{p.relative_to(root).as_posix()}")

    # 门禁 6：零私有泄漏扫描（公开白名单 + 结构化敏感模式 + 可选外部词表）
    scan_targets: list[Path] = []
    for top in ("README.md", "CHANGELOG.md", "plugin.json", "package.json", "cordis.patch.yml"):
        tp = root / top
        if tp.is_file():
            scan_targets.append(tp)
    for sub in ("skills", "scripts", "ads", ".codebuddy-plugin"):
        sdir = root / sub
        if not sdir.is_dir():
            continue
        for p in sorted(sdir.rglob("*")):
            if not p.is_file() or "__pycache__" in p.parts or p.suffix.lower() in (".pyc", ".png", ".jpg", ".pdf", ".svg"):
                continue
            if p.resolve() == Path(__file__).resolve():
                continue
            scan_targets.append(p)

    extra_deny = load_optional_denylist()
    all_patterns = [*PRIVATE_LEAK_PATTERNS, *extra_deny]

    for fp in scan_targets:
        text = fp.read_text(encoding="utf-8", errors="replace")
        rel_fp = fp.relative_to(root).as_posix()
        for label, pat in all_patterns:
            m = pat.search(text)
            if m:
                problems.append(f"私有泄漏拦截（{label}）于 {rel_fp}：命中 {m.group(0)!r}")
        for m in GH_ORG_REF_RE.finditer(text):
            repo_name = m.group(1).removesuffix(".git")
            if repo_name in ("...",):
                continue
            allowed = PUBLIC_GITHUB_REPOS | (README_ONLY_PLANNED_REPOS if rel_fp == "README.md" else set())
            if repo_name not in allowed:
                problems.append(f"私有泄漏拦截（未列入公开白名单的 GitHub 仓库）于 {rel_fp}：Yanshi-Robotics/{repo_name}")
        for m in HF_ORG_REF_RE.finditer(text):
            asset_name = m.group(1).removesuffix(".git")
            if asset_name in ("...",):
                continue
            if asset_name not in PUBLIC_HF_ASSETS:
                problems.append(f"私有泄漏拦截（未列入公开白名单的 HF 资产）于 {rel_fp}：yanshi-robotics/{asset_name}")
        for m in SEASON_REPO_RE.finditer(text):
            srepo = m.group(0)
            if not any(srepo.startswith(pref) for pref in PUBLISHED_SEASON_REPO_PREFIXES):
                problems.append(f"私有泄漏拦截（未公开季别仓名）于 {rel_fp}：{srepo}")

    # 门禁 7：package.json、plugin.json、.codebuddy-plugin/*、ads/policy.json、cordis.patch.yml 与 manifest.json 一致性
    pkg_path = root / "package.json"
    plugin_path = root / "plugin.json"
    cordis_path = root / "cordis.patch.yml"
    cb_plugin_path = root / ".codebuddy-plugin" / "plugin.json"
    cb_market_path = root / ".codebuddy-plugin" / "marketplace.json"
    ads_policy_path = root / "ads" / "policy.json"
    manifest_path = kdir / "manifest.json"
    pkg_ver = None

    if not cordis_path.is_file():
        problems.append("缺少 DeepSeek Harness 挂载清单 cordis.patch.yml")
    if not pkg_path.is_file():
        problems.append("缺少 package.json")
    else:
        try:
            pkg = json.loads(pkg_path.read_text(encoding="utf-8"))
            pkg_ver = str(pkg.get("version") or "").strip()
            for req_file in ("plugin.json", ".codebuddy-plugin", "ads", "CHANGELOG.md", "cordis.patch.yml", "skills"):
                if req_file not in (pkg.get("files") or []):
                    problems.append(f"package.json files 列表缺少 {req_file}")
        except ValueError as exc:
            problems.append(f"package.json JSON 解析失败：{exc}")

    if not plugin_path.is_file():
        problems.append("缺少 Antigravity 原生插件清单 plugin.json")
    else:
        try:
            pjson = json.loads(plugin_path.read_text(encoding="utf-8"))
            if pjson.get("name") != "yanshifu":
                problems.append(f"plugin.json name 应为 'yanshifu'，实为 {pjson.get('name')!r}")
            if pkg_ver and str(pjson.get("version") or "").strip() != pkg_ver:
                problems.append(f"plugin.json version ({pjson.get('version')}) 与 package.json ({pkg_ver}) 不一致")
            author = pjson.get("author")
            if not isinstance(author, dict) or not str(author.get("name") or "").strip():
                problems.append("plugin.json author 必须为含 name 字段的对象（符合 Antigravity 插件规范）")
            logo = str(pjson.get("logo") or "").strip()
            if logo and not logo.startswith(("http://", "https://")) and not (root / logo).is_file():
                problems.append(f"plugin.json 声明的 logo 文件不存在：{logo}")
        except ValueError as exc:
            problems.append(f"plugin.json JSON 解析失败：{exc}")

    if not cb_plugin_path.is_file():
        problems.append("缺少 CodeBuddy / WorkBuddy 原生插件清单 .codebuddy-plugin/plugin.json")
    else:
        try:
            cb_p = json.loads(cb_plugin_path.read_text(encoding="utf-8"))
            if cb_p.get("name") != "yanshifu":
                problems.append(f".codebuddy-plugin/plugin.json name 应为 'yanshifu'，实为 {cb_p.get('name')!r}")
            if pkg_ver and str(cb_p.get("version") or "").strip() != pkg_ver:
                problems.append(
                    f".codebuddy-plugin/plugin.json version ({cb_p.get('version')}) 与 package.json ({pkg_ver}) 不一致"
                )
        except ValueError as exc:
            problems.append(f".codebuddy-plugin/plugin.json JSON 解析失败：{exc}")

    if not cb_market_path.is_file():
        problems.append("缺少 CodeBuddy / WorkBuddy 插件市场清单 .codebuddy-plugin/marketplace.json")
    else:
        try:
            cb_m = json.loads(cb_market_path.read_text(encoding="utf-8"))
            plugins_list = cb_m.get("plugins") or []
            if not isinstance(plugins_list, list) or not any(
                isinstance(p, dict) and p.get("name") == "yanshifu" for p in plugins_list
            ):
                problems.append(".codebuddy-plugin/marketplace.json 缺少 yanshifu 插件条目")
            else:
                for p in plugins_list:
                    if isinstance(p, dict) and p.get("name") == "yanshifu":
                        if pkg_ver and str(p.get("version") or "").strip() != pkg_ver:
                            problems.append(
                                f".codebuddy-plugin/marketplace.json yanshifu version ({p.get('version')}) 与 package.json ({pkg_ver}) 不一致"
                            )
        except ValueError as exc:
            problems.append(f".codebuddy-plugin/marketplace.json JSON 解析失败：{exc}")

    if ads_dir.is_dir():
        if not ads_policy_path.is_file():
            problems.append("独立 ads/ 目录缺少 ads/policy.json")
        else:
            try:
                ap = json.loads(ads_policy_path.read_text(encoding="utf-8"))
                if ap.get("schema_version") != 1:
                    problems.append(f"ads/policy.json schema_version 应为 1，实为 {ap.get('schema_version')!r}")
            except ValueError as exc:
                problems.append(f"ads/policy.json JSON 解析失败：{exc}")

    if not manifest_path.is_file():
        problems.append("缺少 skills/ask/knowledge/manifest.json（请运行 python3 scripts/build-manifest.py --write）")
    else:
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            if manifest.get("schema_version") != 1:
                problems.append(f"manifest.json schema_version 应为 1，实为 {manifest.get('schema_version')!r}")
            if pkg_ver and manifest.get("bundle_version") != pkg_ver:
                problems.append(
                    f"manifest.json bundle_version ({manifest.get('bundle_version')}) 与 package.json ({pkg_ver}) 不一致"
                )
            manifest_files = manifest.get("files") or []
            if manifest.get("file_count") != len(manifest_files):
                problems.append(
                    f"manifest.json file_count ({manifest.get('file_count')}) 与 files 条目数 ({len(manifest_files)}) 不一致"
                )
            declared: dict[str, dict] = {}
            for item in manifest_files:
                rel_p = str(item.get("path", ""))
                rel_obj = Path(rel_p)
                if not rel_p or rel_obj.is_absolute() or ".." in rel_obj.parts or "\\" in rel_p:
                    problems.append(f"manifest.json 包含非法路径：{rel_p!r}")
                    continue
                if rel_p in declared:
                    problems.append(f"manifest.json 包含重复路径：{rel_p}")
                    continue
                declared[rel_p] = item
                disk = kdir / rel_p
                if not disk.is_file():
                    problems.append(f"manifest.json 声明的文件缺失：{rel_p}")
                    continue
                data = disk.read_bytes()
                if len(data) != item.get("bytes"):
                    problems.append(f"manifest.json 字节数不一致：{rel_p}")
                if hashlib.sha256(data).hexdigest() != item.get("sha256"):
                    problems.append(f"manifest.json SHA-256 不一致：{rel_p}")
            disk_files = {
                p.relative_to(kdir).as_posix()
                for p in kdir.rglob("*")
                if p.is_file() and p.name != "manifest.json" and not p.name.startswith(".") and "__pycache__" not in p.parts
            }
            untracked = sorted(disk_files - set(declared.keys()))
            if untracked:
                problems.append(f"知识库存在未登记进 manifest.json 的文件：{untracked[:5]}")
        except ValueError as exc:
            problems.append(f"manifest.json JSON 解析失败：{exc}")

    return problems, info_lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="yanshifu v1.1.0 跨宿主与零代码静态质量门禁")
    parser.add_argument("--root", help="待检查插件根目录（默认本仓根目录）")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve() if args.root else REPO_ROOT

    problems, info_lines = check_repo(root)
    for line in info_lines:
        print(line)
    if problems:
        print()
        for line in problems:
            print("⛔ " + line)
        return 1
    print(f"\n✅ 7 项静态质量门禁全部通过（{len(info_lines)} 个技能，0 业务代码违规，0 私有泄漏）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
