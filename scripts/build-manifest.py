#!/usr/bin/env python3
"""生成或校验 skills/ask/knowledge/ 的四域多季总清单（manifest.json）与顶层索引（INDEX.md）。

用法：
    python3 scripts/build-manifest.py --write          # 扫描四域知识库，刷新 INDEX.md 与 manifest.json
    python3 scripts/build-manifest.py --check          # 校验磁盘上的 INDEX.md 与 manifest.json 是否与现状一致
    python3 scripts/build-manifest.py --root <DIR> --check

退出码：0 一致 / 写入成功；1 发现不一致、版本冲突或违规代码文件。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE_REL = Path("skills/ask/knowledge")

FORBIDDEN_CODE_EXTS = {
    ".py", ".ipynb", ".js", ".mjs", ".cjs", ".ts", ".tsx",
    ".sh", ".bash", ".zsh", ".ps1", ".bat", ".cmd",
    ".rb", ".go", ".rs", ".c", ".cpp", ".h", ".hpp",
    ".java", ".r", ".jl", ".lua", ".php", ".pl",
}

DOMAIN_META = (
    ("general", "域 1 · 通用具身方法论与跨季工具指南（`general/`）"),
    ("algorithms", "域 2 · 纯算法与工程规约库（`algorithms/` · 零业务代码文件）"),
    ("ecosystem", "域 3 · 偃师造物公开开源生态与上游具身生态（`ecosystem/`）"),
    ("seasons", "域 4 · 可扩展多季课程知识库（`seasons/`）"),
)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def parse_frontmatter(text: str) -> dict[str, str]:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    out: dict[str, str] = {}
    for line in m.group(1).split("\n"):
        if ":" in line:
            k, _, v = line.partition(":")
            out[k.strip()] = v.strip().strip("'\"")
    return out


def extract_title(path: Path) -> str:
    if path.suffix == ".json":
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict) and data.get("title"):
                return f"季别元数据 · {data['title']}"
        except (OSError, ValueError):
            pass
        return f"元数据文件（`{path.name}`）"
    try:
        for line in path.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if s.startswith("# "):
                return s[2:].strip()
    except OSError:
        pass
    return path.name


def write_atomic(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


def major_of(version: str) -> int:
    m = re.match(r"^v?(\d+)\.", str(version or "").strip())
    if not m:
        raise ValueError(f"无法解析主版本号：{version!r}")
    return int(m.group(1))


def collect_seasons(kdir: Path, pkg_version: str) -> tuple[dict[str, dict], list[str], str | None]:
    seasons: dict[str, dict] = {}
    errors: list[str] = []
    synced_dates: list[str] = []
    seasons_dir = kdir / "seasons"
    if not seasons_dir.is_dir():
        return seasons, ["缺少 skills/ask/knowledge/seasons/ 目录"], None

    for child in sorted(seasons_dir.iterdir()):
        if not child.is_dir() or child.name.startswith("_"):
            continue
        season_id = child.name
        meta_path = child / "SEASON.json"
        sources_path = child / "SOURCES.md"
        if not meta_path.is_file():
            errors.append(f"seasons/{season_id} 缺少 SEASON.json")
            continue
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            errors.append(f"seasons/{season_id}/SEASON.json 解析失败：{exc}")
            continue

        entry = {
            "title": meta.get("title", season_id),
            "robot": meta.get("robot", ""),
            "status": meta.get("status", "active"),
            "latest_episode": str(meta.get("latest_episode", "")),
            "guide_file": f"seasons/{season_id}/{meta['guide_file']}" if meta.get("guide_file") else None,
        }

        if sources_path.is_file():
            fm = parse_frontmatter(sources_path.read_text(encoding="utf-8"))
            src_ver = fm.get("bundle_version")
            src_ep = fm.get("latest_episode") or fm.get("latest_ep")
            src_sync = fm.get("synced_at")
            if src_ver and src_ver != pkg_version:
                errors.append(
                    f"seasons/{season_id}/SOURCES.md 的 bundle_version={src_ver} 与 package.json ({pkg_version}) 不一致"
                )
            if src_ep and entry["latest_episode"] and str(src_ep) != str(entry["latest_episode"]):
                errors.append(
                    f"seasons/{season_id}/SEASON.json 的 latest_episode={entry['latest_episode']} 与 SOURCES.md ({src_ep}) 不一致"
                )
            if src_ep:
                entry["latest_episode"] = str(src_ep)
            if src_sync:
                entry["synced_at"] = src_sync
                synced_dates.append(src_sync)
        seasons[season_id] = entry

    latest_sync = max(synced_dates) if synced_dates else None
    return seasons, errors, latest_sync


def render_top_index(kdir: Path, pkg_version: str, seasons: dict[str, dict]) -> str:
    lines = [
        "# `yanshifu` 四域零代码知识库总索引",
        "",
        f"> 随包版本：`v{pkg_version}` · 生成工具：`scripts/build-manifest.py` · 严格零业务代码文件（仅纯 Markdown 规约与 JSON 元数据）。",
        "",
        "查询原则：**先查本总索引定位文件，再按需局部读取对应文件或行号区间，绝不把大文档从头读到尾。** 涉及需要写代码运行的任务（数据法医、日志解析、反事实探针、脚手架搭建、LaTeX 出图），先读 `algorithms/` 对应规约再结合用户现场现写。",
        "",
    ]

    for domain_key, heading in DOMAIN_META:
        dom_dir = kdir / domain_key
        lines.append(f"## {heading}")
        lines.append("")
        if not dom_dir.is_dir():
            lines.append("（目录尚空）")
            lines.append("")
            continue
        files = sorted(
            p for p in dom_dir.rglob("*")
            if p.is_file() and not p.name.startswith(".") and "__pycache__" not in p.parts
        )
        lines.append("| 相对路径（`skills/ask/knowledge/`） | 标题与用途 |")
        lines.append("|---|---|")
        for f in files:
            rel = f.relative_to(kdir).as_posix()
            title = extract_title(f)
            lines.append(f"| `{rel}` | {title} |")
        lines.append("")

    if seasons:
        lines.append("## 已收录季别摘要")
        lines.append("")
        lines.append("| 季别 ID | 标题 | 机器人 | 状态 | 最新正片集号 |")
        lines.append("|---|---|---|---|---|")
        for sid, info in sorted(seasons.items()):
            ep = f"EP{info['latest_episode']}" if info.get("latest_episode") else "—"
            lines.append(f"| `{sid}` | {info['title']} | {info['robot']} | {info['status']} | {ep} |")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def build_outputs(root: Path) -> tuple[str, dict, list[str]]:
    errors: list[str] = []
    pkg_path = root / "package.json"
    if not pkg_path.is_file():
        return "", {}, [f"找不到 {pkg_path}"]
    pkg = json.loads(pkg_path.read_text(encoding="utf-8"))
    pkg_version = str(pkg.get("version") or "").strip()
    if not pkg_version:
        return "", {}, ["package.json 缺少 version"]

    plugin_json_path = root / "plugin.json"
    if plugin_json_path.is_file():
        pjson = json.loads(plugin_json_path.read_text(encoding="utf-8"))
        if str(pjson.get("version") or "").strip() != pkg_version:
            errors.append(f"plugin.json 版本 ({pjson.get('version')}) 与 package.json ({pkg_version}) 不一致")

    kdir = root / KNOWLEDGE_REL
    if not kdir.is_dir():
        return "", {}, [f"找不到知识库目录 {kdir}"]

    # 强制零业务代码文件校验
    for p in sorted(kdir.rglob("*")):
        if p.is_file() and p.suffix.lower() in FORBIDDEN_CODE_EXTS:
            errors.append(f"知识库内禁止出现代码文件：{p.relative_to(root).as_posix()}")

    seasons, season_errors, latest_sync = collect_seasons(kdir, pkg_version)
    errors.extend(season_errors)

    index_text = render_top_index(kdir, pkg_version, seasons)
    index_bytes = index_text.encode("utf-8")

    file_records: list[dict] = []
    all_files = sorted(
        p for p in kdir.rglob("*")
        if p.is_file() and p.name != "manifest.json" and not p.name.startswith(".") and "__pycache__" not in p.parts
    )
    seen_index = False
    for f in all_files:
        rel = f.relative_to(kdir).as_posix()
        if rel == "INDEX.md":
            data = index_bytes
            seen_index = True
        else:
            data = f.read_bytes()
        file_records.append({
            "path": rel,
            "bytes": len(data),
            "sha256": sha256_bytes(data),
        })
    if not seen_index:
        file_records.append({
            "path": "INDEX.md",
            "bytes": len(index_bytes),
            "sha256": sha256_bytes(index_bytes),
        })
    file_records.sort(key=lambda r: r["path"])

    manifest = {
        "schema_version": 1,
        "compat_major": major_of(pkg_version),
        "bundle_version": pkg_version,
        "synced_at": latest_sync or "",
        "seasons": seasons,
        "file_count": len(file_records),
        "files": file_records,
    }
    return index_text, manifest, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="生成或校验四域多季知识库 manifest.json 与顶层 INDEX.md")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="生成并原子写入 INDEX.md 与 manifest.json")
    mode.add_argument("--check", action="store_true", help="校验磁盘上的 INDEX.md 与 manifest.json 是否最新一致")
    parser.add_argument("--root", help="插件根目录（默认脚本所在仓库根目录）")
    args = parser.parse_args()
    if not args.write and not args.check:
        args.check = True

    root = Path(args.root).resolve() if args.root else REPO_ROOT
    index_text, manifest, errors = build_outputs(root)
    if errors:
        for err in errors:
            print(f"⛔ {err}", file=sys.stderr)
        return 1

    kdir = root / KNOWLEDGE_REL
    index_path = kdir / "INDEX.md"
    manifest_path = kdir / "manifest.json"
    manifest_text = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"

    if args.check:
        mismatches = []
        if not index_path.is_file() or index_path.read_text(encoding="utf-8") != index_text:
            mismatches.append("skills/ask/knowledge/INDEX.md")
        if not manifest_path.is_file() or manifest_path.read_text(encoding="utf-8") != manifest_text:
            mismatches.append("skills/ask/knowledge/manifest.json")
        if mismatches:
            print(f"⛔ 清单或顶层索引已过时：{', '.join(mismatches)}（请运行 python3 scripts/build-manifest.py --write）", file=sys.stderr)
            return 1
        print(
            f"✅ manifest.json 与顶层 INDEX.md 一致"
            f"（v{manifest['bundle_version']}，compat_major={manifest['compat_major']}，{manifest['file_count']} 个知识文件）"
        )
        return 0

    write_atomic(index_path, index_text.encode("utf-8"))
    write_atomic(manifest_path, manifest_text.encode("utf-8"))
    print(
        f"✅ 已生成 skills/ask/knowledge/INDEX.md 与 manifest.json"
        f"（v{manifest['bundle_version']}，{manifest['file_count']} 个知识文件，季别：{', '.join(manifest['seasons']) or '无'}）"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
