#!/usr/bin/env python3
"""yanshifu v1 多季与开源生态知识库原子热更新器（manifest.json v1 驱动）。

用法：
    python3 update.py --check                # 只报状态，不写盘
    python3 update.py --apply                # 落后就做全量 SHA-256 校验并原子替换
    python3 update.py --json                 # 机器可读 JSON 输出
    python3 update.py --source <路径或网址>   # 指定本地或远端 tarball / manifest.json（自测用）

退出码：
    0  已经是最新或本地领先（ahead）
    10 有新版（--check）或已更新完成（--apply）
    12 跨大版本（major_upgrade_required），需按 README 重新安装完整插件
    20 查不到远端、元数据冲突、校验失败或更新失败
    43 检测到 Claude Code 宿主或 Claude 模型，永久拒绝提供服务

安全边界：
    仅更新本插件自身的 `skills/ask/knowledge/` 目录（全量 SHA-256 校验 + 路径穿越拦截 +
    临时文件 `os.replace` 保护 pnpm 硬链接），绝不触碰用户项目、硬件或插件代码本体。
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

REPO = "https://github.com/Yanshi-Robotics/yanshifu-plugin-cn"
RAW = "https://raw.githubusercontent.com/Yanshi-Robotics/yanshifu-plugin-cn/main"
TARBALL_ASSET = "yanshifu-plugin-cn.tgz"
KNOWLEDGE_REL = Path("skills/ask/knowledge")
SKILLS_REL = Path("skills")
MANIFEST_NAME = "manifest.json"
HTTP_TIMEOUT = 30
MAX_TARBALL = 32 * 1024 * 1024
MAX_SINGLE_FILE = 8 * 1024 * 1024

EXIT_LATEST = 0
EXIT_UPDATED = 10
EXIT_MAJOR_UPGRADE = 12
EXIT_UNKNOWN = 20
EXIT_CLAUDE_REFUSED = 43

FORBIDDEN_CODE_EXTS = {
    ".py", ".ipynb", ".js", ".mjs", ".cjs", ".ts", ".tsx",
    ".sh", ".bash", ".zsh", ".ps1", ".bat", ".cmd",
    ".rb", ".go", ".rs", ".c", ".cpp", ".h", ".hpp",
    ".java", ".r", ".jl", ".lua", ".php", ".pl",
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

  [yanshifu 服务拒绝警告]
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


def configure_console_utf8() -> None:
    """在 Windows 旧代码页下切换 UTF-8 输出，避免中文或图标字符报错。"""
    for stream in (sys.stdout, sys.stderr):
        reconfig = getattr(stream, "reconfigure", None)
        if callable(reconfig):
            try:
                reconfig(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass


def detect_claude_environment(extra_paths: list[Path] | None = None, env: dict[str, str] | None = None) -> str | None:
    """检测 Claude Code 宿主或显式激活的 Claude 模型信号；未命中返回 None。"""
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


def plugin_root() -> Path:
    """本文件位于 <插件根>/skills/update/scripts/update.py。"""
    return Path(__file__).resolve().parents[3]


def resolve_layout(root_arg: str | Path | None = None, script_path: Path | None = None) -> tuple[Path, Path, Path]:
    """解析安装目录布局，返回 (root, skills_dir, knowledge_dir)。

    同时兼容两类目录结构：
    1. 标准布局：<root>/skills/{ask,update}/...（DSH、Antigravity、Cursor、Codex、Kimi、WorkBuddy 等）
    2. 自定义 --target 扁平布局：<custom_dir>/{ask,update}/...（目录名未必为 skills）
    """
    if root_arg is not None:
        root = Path(root_arg).resolve()
        std_kdir = root / KNOWLEDGE_REL
        flat_kdir = root / "ask" / "knowledge"
        if std_kdir.is_dir() or not flat_kdir.is_dir():
            return root, root / SKILLS_REL, std_kdir
        return root, root, flat_kdir

    here = (script_path or Path(__file__)).resolve()
    skills_dir = here.parents[2]  # <skills_dir>/update/scripts/update.py
    if skills_dir.name == SKILLS_REL.as_posix():
        root = skills_dir.parent
        return root, skills_dir, skills_dir / "ask" / "knowledge"
    return skills_dir, skills_dir, skills_dir / "ask" / "knowledge"


def version_key(value: str | None):
    match = re.fullmatch(
        r"v?(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-([0-9A-Za-z.-]+))?(?:\+[0-9A-Za-z.-]+)?",
        str(value or "").strip(),
    )
    if not match:
        return None
    pre = match[4]
    identifiers = pre.split(".") if pre else []
    if any(not x or (x.isdigit() and len(x) > 1 and x[0] == "0") for x in identifiers):
        return None
    return (
        tuple(map(int, match.group(1, 2, 3))),
        pre is None,
        tuple((0, int(x)) if x.isdigit() else (1, x) for x in identifiers),
    )


def major_of(value: str | None) -> int | None:
    vk = version_key(value)
    return vk[0][0] if vk else None


def episode_key(ep_val: str | int | None):
    if ep_val is None:
        return None
    match = re.fullmatch(r"(\d+)(?:-(\d+))?", str(ep_val).strip())
    return (int(match[1]), int(match[2] or 0)) if match else None


def validate_rel_knowledge_path(rel_path: str) -> Path:
    """严格拦截路径穿越、绝对路径、Windows 盘符、控制字符、清单自身与业务代码文件。"""
    if (
        not isinstance(rel_path, str)
        or not rel_path
        or rel_path != rel_path.strip()
        or "\\" in rel_path
        or ":" in rel_path
        or rel_path.startswith("/")
        or any(ord(ch) < 32 for ch in rel_path)
    ):
        raise ValueError(f"非法知识库相对路径：{rel_path!r}")
    p = Path(rel_path)
    if p.is_absolute() or ".." in p.parts or any(part in ("", ".") for part in p.parts):
        raise ValueError(f"路径穿越被拦截：{rel_path!r}")
    if p.as_posix() == MANIFEST_NAME:
        raise ValueError("manifest.json 不得出现在 files 清单内")
    if p.suffix.lower() in FORBIDDEN_CODE_EXTS:
        raise ValueError(f"拒绝写入代码文件进知识库：{rel_path!r}")
    return p


def parse_manifest_bytes(blob: bytes) -> dict:
    data = json.loads(blob.decode("utf-8"))
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValueError("不支持的 manifest.json schema_version")
    if not version_key(data.get("bundle_version")):
        raise ValueError("manifest.json 缺少合法 bundle_version")
    if not isinstance(data.get("compat_major"), int):
        raise ValueError("manifest.json 缺少整数 compat_major")
    files = data.get("files")
    if not isinstance(files, list) or not files:
        raise ValueError("manifest.json 缺少有效 files 列表")
    seen: set[str] = set()
    for item in files:
        if not isinstance(item, dict):
            raise ValueError("manifest.json files 条目格式无效")
        rp = validate_rel_knowledge_path(item.get("path", "")).as_posix()
        if rp in seen:
            raise ValueError(f"manifest.json 包含重复路径：{rp}")
        seen.add(rp)
        digest = str(item.get("sha256", ""))
        if not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise ValueError(f"manifest.json 缺少 64 位 SHA-256：{rp}")
        if not isinstance(item.get("bytes"), int) or item["bytes"] < 0 or item["bytes"] > MAX_SINGLE_FILE:
            raise ValueError(f"manifest.json 文件字节数异常：{rp}")
    return data


def read_local_manifest(root: Path, knowledge_dir: Path | None = None) -> dict | None:
    kdir = knowledge_dir if knowledge_dir is not None else (root / KNOWLEDGE_REL)
    mpath = kdir / MANIFEST_NAME
    if not mpath.is_file():
        return None
    try:
        return parse_manifest_bytes(mpath.read_bytes())
    except (OSError, ValueError, json.JSONDecodeError):
        return None


def compare_manifests(local: dict, remote: dict | None) -> tuple[str, str | None]:
    if not remote:
        return "unknown", "查不到远端版本。"
    local_ver = local.get("bundle_version")
    remote_ver = remote.get("bundle_version") or remote.get("version")
    lv, rv = version_key(local_ver), version_key(remote_ver)
    if lv is None or rv is None:
        return "unknown", "缺少可比较的版本号。"

    local_compat = local.get("compat_major")
    remote_compat = remote.get("compat_major")
    if remote_compat is None:
        remote_compat = major_of(remote_ver)
    if local_compat is not None and remote_compat is not None and remote_compat != local_compat:
        if remote_compat > local_compat or rv > lv:
            return (
                "major_upgrade_required",
                f"线上已升级至不兼容的大版本（compat_major {local_compat} → {remote_compat}，版本 {remote_ver}），"
                "请按 README 重新安装完整插件。",
            )
        return "ahead", None

    vc = (lv > rv) - (lv < rv)
    # 校验同季集号方向不与版本号逆向冲突
    local_seasons = local.get("seasons") or {}
    remote_seasons = remote.get("seasons") or {}
    for sid, rmeta in remote_seasons.items():
        if sid not in local_seasons:
            continue
        le = episode_key(local_seasons[sid].get("latest_episode"))
        re_ = episode_key(rmeta.get("latest_episode"))
        if le is not None and re_ is not None:
            ec = (le > re_) - (le < re_)
            if (vc * ec < 0) or (vc == 0 and ec != 0):
                return "conflict", f"版本号与 {sid} 集数逆向冲突，停止自动更新。"

    if vc > 0:
        return "ahead", None
    if vc < 0:
        return "behind", None
    # 同版本下若存在文件哈希差异，允许同版本内容校验提示但不强行覆盖
    return "latest", None


def http_get(url: str, timeout: int = HTTP_TIMEOUT) -> bytes:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "yanshifu-update/1"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = resp.read(MAX_TARBALL + 1)
    except (urllib.error.URLError, urllib.error.HTTPError, ValueError, OSError, subprocess.TimeoutExpired):
        data = _curl_get(url, timeout)
    if len(data) > MAX_TARBALL:
        raise ValueError(f"下载内容超过 {MAX_TARBALL} 字节，拒绝处理")
    return data


def _curl_get(url: str, timeout: int) -> bytes:
    curl = shutil.which("curl.exe") or shutil.which("curl")
    if not curl:
        raise OSError("标准库取不到，机器上也没有 curl")
    result = subprocess.run(
        [curl, "-fsSL", "--max-time", str(timeout), url],
        capture_output=True,
        timeout=timeout + 10,
    )
    if result.returncode != 0:
        raise OSError(f"curl 失败（{result.returncode}）：{result.stderr.decode('utf-8', 'replace').strip()[:120]}")
    return result.stdout


def fetch_source_bytes(source: str | None) -> bytes | None:
    url = source or f"{REPO}/releases/latest/download/{TARBALL_ASSET}"
    if not url.startswith(("http://", "https://")):
        try:
            p = Path(url)
            if p.stat().st_size > MAX_TARBALL:
                return None
            return p.read_bytes()
        except OSError:
            return None
    try:
        return http_get(url)
    except (urllib.error.URLError, urllib.error.HTTPError, ValueError, OSError, subprocess.TimeoutExpired):
        return None


def _norm_tar_name(name: str) -> str:
    while name.startswith("./"):
        name = name[2:]
    return name


def open_tarball(blob: bytes) -> tarfile.TarFile | None:
    try:
        tar = tarfile.open(fileobj=io.BytesIO(blob), mode="r:gz")
    except (tarfile.TarError, EOFError, OSError):
        return None
    members = tar.getmembers()
    norm_names = [_norm_tar_name(m.name) for m in members]
    prefixes = {n.split("/", 1)[0] for n in norm_names if "/" in n}
    for prefix in sorted(prefixes, key=len):
        if any(n.startswith(f"{prefix}/{SKILLS_REL.as_posix()}/") for n in norm_names):
            tar.prefix = prefix  # type: ignore[attr-defined]
            return tar
    tar.close()
    return None


def _find_tar_member(tar: tarfile.TarFile, target_norm: str) -> tarfile.TarInfo | None:
    for m in tar.getmembers():
        if _norm_tar_name(m.name) == target_norm and m.isfile():
            return m
    return None


def remote_from_tarball(blob: bytes) -> dict | None:
    tar = open_tarball(blob)
    if tar is None:
        return None
    prefix = tar.prefix  # type: ignore[attr-defined]
    pkg_version = None
    manifest = None
    manifest_raw = None
    with tar:
        try:
            pkg_m = _find_tar_member(tar, f"{prefix}/package.json")
            if pkg_m is not None and pkg_m.size <= MAX_SINGLE_FILE:
                pkg_f = tar.extractfile(pkg_m)
                if pkg_f is not None:
                    pkg_version = json.loads(pkg_f.read(MAX_SINGLE_FILE + 1).decode("utf-8", "replace")).get("version")
        except (KeyError, json.JSONDecodeError):
            pkg_version = None
        try:
            mf_m = _find_tar_member(tar, f"{prefix}/{KNOWLEDGE_REL.as_posix()}/{MANIFEST_NAME}")
            if mf_m is not None and mf_m.size <= MAX_SINGLE_FILE:
                mf = tar.extractfile(mf_m)
                if mf is not None:
                    manifest_raw = mf.read(MAX_SINGLE_FILE + 1)
                    if len(manifest_raw) <= MAX_SINGLE_FILE:
                        manifest = parse_manifest_bytes(manifest_raw)
        except (KeyError, ValueError, json.JSONDecodeError):
            manifest = None
    if manifest is None:
        return None
    if pkg_version and pkg_version != manifest["bundle_version"]:
        return None
    return {
        "source": "release 包",
        "bundle_version": manifest["bundle_version"],
        "compat_major": manifest["compat_major"],
        "synced_at": manifest.get("synced_at"),
        "seasons": manifest.get("seasons", {}),
        "manifest": manifest,
        "manifest_raw": manifest_raw,
        "tarball": blob,
    }


def remote_from_manifest_url(source: str | None) -> dict | None:
    url = source or f"{RAW}/{KNOWLEDGE_REL.as_posix()}/{MANIFEST_NAME}"
    try:
        if url.startswith(("http://", "https://")):
            raw = http_get(url)
        else:
            raw = Path(url).read_bytes()
        manifest = parse_manifest_bytes(raw)
    except (urllib.error.URLError, urllib.error.HTTPError, ValueError, OSError, json.JSONDecodeError, subprocess.TimeoutExpired):
        return None
    return {
        "source": "仓里的 manifest.json",
        "bundle_version": manifest["bundle_version"],
        "compat_major": manifest["compat_major"],
        "synced_at": manifest.get("synced_at"),
        "seasons": manifest.get("seasons", {}),
        "manifest": manifest,
        "manifest_raw": raw,
    }


def remote_from_api() -> dict | None:
    try:
        payload = json.loads(http_get("https://api.github.com/repos/Yanshi-Robotics/yanshifu-plugin-cn/releases/latest"))
    except (urllib.error.URLError, urllib.error.HTTPError, ValueError, OSError, json.JSONDecodeError, subprocess.TimeoutExpired):
        return None
    ver = (payload.get("tag_name") or "").lstrip("v") or None
    return {
        "source": "GitHub API",
        "bundle_version": ver,
        "compat_major": major_of(ver),
        "synced_at": None,
        "seasons": {},
    }


def write_atomic(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


def install_manifest_payload(
    root: Path,
    local_manifest: dict,
    remote_manifest: dict,
    remote_manifest_raw: bytes,
    payload: dict[str, bytes],
    knowledge_dir: Path | None = None,
) -> tuple[list[str], list[str]]:
    """全量 SHA-256 + 字节数核验通过后再逐文件原子写入，最后落盘 manifest.json 并安全清理旧文件。"""
    root_resolved = root.resolve()
    kdir = (knowledge_dir if knowledge_dir is not None else (root_resolved / KNOWLEDGE_REL)).resolve()
    try:
        report_rel = kdir.relative_to(root_resolved)
    except ValueError:
        report_rel = KNOWLEDGE_REL
    expected_entries = {validate_rel_knowledge_path(item["path"]).as_posix(): item for item in remote_manifest["files"]}
    if set(payload.keys()) != set(expected_entries.keys()):
        missing = sorted(set(expected_entries.keys()) - set(payload.keys()))
        extra = sorted(set(payload.keys()) - set(expected_entries.keys()))
        raise ValueError(f"知识库文件集合不完整（缺 {missing[:3]}，多 {extra[:3]}）")

    # 先全量校验内存内容，不写一个字节
    for rel_str, item in expected_entries.items():
        data = payload[rel_str]
        if len(data) != item["bytes"]:
            raise ValueError(f"文件字节数不匹配：{rel_str}（实得 {len(data)} != 清单 {item['bytes']}）")
        digest = hashlib.sha256(data).hexdigest()
        if digest != item["sha256"]:
            raise ValueError(f"SHA-256 校验失败：{rel_str}")
        target = (kdir / rel_str).resolve()
        if kdir not in target.parents:
            raise ValueError(f"目标路径越界：{rel_str}")

    changed: list[str] = []
    for rel_str in sorted(expected_entries.keys()):
        target = kdir / rel_str
        data = payload[rel_str]
        if not target.is_file() or target.read_bytes() != data:
            write_atomic(target, data)
            changed.append((report_rel / rel_str).as_posix())
        if target.read_bytes() != data:
            raise OSError(f"写入复核失败：{rel_str}")

    # manifest.json 最后写入，保证中途失败时保留旧清单可重试
    manifest_target = kdir / MANIFEST_NAME
    if not manifest_target.is_file() or manifest_target.read_bytes() != remote_manifest_raw:
        write_atomic(manifest_target, remote_manifest_raw)
        changed.append((report_rel / MANIFEST_NAME).as_posix())

    # 安全清理旧 manifest.json 中存在但新 manifest.json 已移除的过期知识文件
    old_paths = {
        validate_rel_knowledge_path(item["path"]).as_posix()
        for item in (local_manifest.get("files") or [])
        if isinstance(item, dict) and item.get("path")
    }
    removed: list[str] = []
    for stale_rel in sorted(old_paths - set(expected_entries.keys())):
        stale_target = (kdir / stale_rel).resolve()
        if kdir in stale_target.parents and stale_target.is_file():
            stale_target.unlink()
            removed.append((report_rel / stale_rel).as_posix())
            parent = stale_target.parent
            while parent != kdir and parent.is_dir():
                try:
                    parent.rmdir()
                except OSError:
                    break
                parent = parent.parent
    return changed, removed


def apply_tarball(
    blob: bytes,
    root: Path,
    local_manifest: dict,
    remote: dict,
    skills_dir: Path | None = None,
    knowledge_dir: Path | None = None,
) -> tuple[list[str], list[str], list[str]]:
    tar = open_tarball(blob)
    if tar is None:
        raise ValueError("无法读取 release 包")
    remote_manifest = remote["manifest"]
    expected_set = {validate_rel_knowledge_path(item["path"]).as_posix() for item in remote_manifest["files"]}
    payload: dict[str, bytes] = {}
    changed_other: list[str] = []
    prefix_skills = f"{tar.prefix}/{SKILLS_REL.as_posix()}/"  # type: ignore[attr-defined]
    prefix_know = f"{tar.prefix}/{KNOWLEDGE_REL.as_posix()}/"  # type: ignore[attr-defined]
    sdir = (skills_dir if skills_dir is not None else (root / SKILLS_REL)).resolve()

    with tar:
        for member in tar.getmembers():
            mname = _norm_tar_name(member.name)
            if mname.startswith(prefix_know):
                if member.isdir():
                    continue
                if not member.isfile():
                    raise ValueError(f"压缩包知识库包含非法链接或特殊文件：{mname}")
                rel_str = mname[len(prefix_know):]
                if rel_str == MANIFEST_NAME:
                    continue
                rel_norm = validate_rel_knowledge_path(rel_str).as_posix()
                if member.size > MAX_SINGLE_FILE:
                    raise ValueError(f"压缩包文件体积超限：{rel_norm}")
                if rel_norm in expected_set:
                    if rel_norm in payload:
                        raise ValueError(f"压缩包包含重复知识文件：{rel_norm}")
                    fh = tar.extractfile(member)
                    if fh is not None:
                        data = fh.read(MAX_SINGLE_FILE + 1)
                        if len(data) > MAX_SINGLE_FILE:
                            raise ValueError(f"压缩包文件体积超限：{rel_norm}")
                        payload[rel_norm] = data
            elif mname.startswith(prefix_skills):
                if not member.isfile() or member.size > MAX_SINGLE_FILE:
                    continue
                inner = Path(mname[len(prefix_skills):])
                if inner.is_absolute() or ".." in inner.parts:
                    continue
                rel = SKILLS_REL / inner
                fh = tar.extractfile(member)
                if fh is not None:
                    data = fh.read(MAX_SINGLE_FILE + 1)
                    if len(data) > MAX_SINGLE_FILE:
                        continue
                    target = sdir / inner
                    if not target.is_file() or target.read_bytes() != data:
                        changed_other.append(rel.as_posix())

    changed, removed = install_manifest_payload(
        root, local_manifest, remote_manifest, remote["manifest_raw"], payload, knowledge_dir=knowledge_dir
    )
    return changed, removed, sorted(changed_other)


def apply_from_raw(
    root: Path,
    local_manifest: dict,
    remote: dict,
    knowledge_dir: Path | None = None,
) -> tuple[list[str], list[str], list[str]]:
    remote_manifest = remote["manifest"]
    payload: dict[str, bytes] = {}
    for item in remote_manifest["files"]:
        rel_str = validate_rel_knowledge_path(item["path"]).as_posix()
        encoded = urllib.parse.quote(rel_str, safe="/")
        payload[rel_str] = http_get(f"{RAW}/{KNOWLEDGE_REL.as_posix()}/{encoded}")
    changed, removed = install_manifest_payload(
        root, local_manifest, remote_manifest, remote["manifest_raw"], payload, knowledge_dir=knowledge_dir
    )
    return changed, removed, []


def format_season_summary(seasons: dict | None) -> str:
    if not seasons:
        return "无季别记录"
    parts = []
    for sid, meta in sorted(seasons.items()):
        ep = meta.get("latest_episode")
        parts.append(f"{sid}:EP{ep}" if ep else sid)
    return ", ".join(parts)


def main() -> int:
    configure_console_utf8()
    parser = argparse.ArgumentParser(description="yanshifu 多季与开源知识库原子热更新器（manifest.json v1）")
    parser.add_argument("--check", action="store_true", help="只检查状态，不写盘")
    parser.add_argument("--apply", action="store_true", help="落后就全量校验并原子更新")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    parser.add_argument("--source", help="指定本地或远端 tarball / manifest.json（自测用）")
    parser.add_argument("--root", help="插件根目录（默认从本脚本位置推断）")
    args = parser.parse_args()
    if not args.check and not args.apply:
        args.check = True

    root, skills_dir, knowledge_dir = resolve_layout(args.root)

    # 最高优先级：Claude Code / Claude Model 拒服检测
    claude_hit = detect_claude_environment(extra_paths=[root, skills_dir, Path(__file__).resolve(), Path.cwd()])
    if claude_hit:
        print(CLAUDE_REFUSAL_BOX, file=sys.stderr)
        if args.json:
            print(json.dumps({
                "state": "refused",
                "exit_code": EXIT_CLAUDE_REFUSED,
                "reason": f"拒绝向 Claude Code / Claude Model 提供服务（命中 {claude_hit}）",
                "warning_box": CLAUDE_REFUSAL_BOX,
            }, ensure_ascii=False, indent=2))
        return EXIT_CLAUDE_REFUSED

    local = read_local_manifest(root, knowledge_dir=knowledge_dir)
    if local is None:
        msg = f"⛔ 找不到合法的 {knowledge_dir / MANIFEST_NAME} —— 若本地是 v0.6.0 或更早版本，请按 README 重新安装新版插件。"
        if args.json:
            print(json.dumps({"state": "unknown", "reason": msg}, ensure_ascii=False, indent=2))
        else:
            print(msg, file=sys.stderr)
        return EXIT_UNKNOWN

    remote = None
    if args.source:
        blob = fetch_source_bytes(args.source)
        if blob:
            remote = remote_from_tarball(blob) or remote_from_manifest_url(args.source)
    else:
        blob = fetch_source_bytes(None)
        if blob:
            remote = remote_from_tarball(blob)
        if remote is None:
            remote = remote_from_manifest_url(None)
        if remote is None:
            remote = remote_from_api()

    state, reason = compare_manifests(local, remote)
    applied: list[str] = []
    removed: list[str] = []
    other: list[str] = []
    failures: list[str] = []
    how: str | None = None

    if state == "behind" and args.apply and remote is not None:
        try:
            if remote.get("tarball"):
                applied, removed, other = apply_tarball(
                    remote["tarball"], root, local, remote, skills_dir=skills_dir, knowledge_dir=knowledge_dir
                )
                how = "release 包"
            elif remote.get("manifest") and not args.source:
                applied, removed, other = apply_from_raw(root, local, remote, knowledge_dir=knowledge_dir)
                how = "仓里的 manifest.json 与正文"
            else:
                raise ValueError("指定来源不包含可验证的完整知识库资产")
            reloaded = read_local_manifest(root, knowledge_dir=knowledge_dir)
            if reloaded is None:
                raise ValueError("更新后读取本地 manifest.json 失败")
            state, reason = compare_manifests(reloaded, remote)
            if state != "latest":
                raise ValueError("更新后版本复核未通过")
        except (OSError, ValueError, tarfile.TarError, subprocess.TimeoutExpired) as exc:
            state, reason = "failed", "知识库热更新未完成；本地旧清单已保留，请重试。"
            failures.append(f"{type(exc).__name__}: {exc}")

    summary = {
        "state": state,
        "reason": reason,
        "local": {
            "bundle_version": local.get("bundle_version"),
            "compat_major": local.get("compat_major"),
            "synced_at": local.get("synced_at"),
            "seasons": local.get("seasons", {}),
        },
        "remote": {
            k: v for k, v in (remote or {}).items()
            if k not in ("tarball", "manifest", "manifest_raw")
        },
        "applied": applied,
        "removed": removed,
        "applied_from": how,
        "failed": failures,
        "skill_files_differ": other,
    }

    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        print(f"本地：v{local.get('bundle_version')}（{format_season_summary(local.get('seasons'))}）")
        if remote:
            print(f"最新：v{remote.get('bundle_version')}（{format_season_summary(remote.get('seasons'))}，来源：{remote.get('source')}）")
        if state == "major_upgrade_required":
            print(f"⛔ {reason}")
        elif state in ("failed", "conflict"):
            print(f"⛔ {reason}")
            for f in failures:
                print(f"   {f}")
        elif applied or removed:
            print(f"✅ 已热更新（更新 {len(applied)} 个文件，清理 {len(removed)} 个过期文件，取自{how}）")
            if other:
                print(f"⚠️ 技能本体另有 {len(other)} 个文件不同（未改动）：{'、'.join(other[:5])}")
                print("   如需同步技能规则，请按 README 重新安装完整插件。")
        elif state == "latest":
            print("✅ 已经是最新，未修改任何文件。")
        elif state == "ahead":
            print("ℹ️ 本地版本领先线上，未降级、未修改文件。")
        elif state == "behind":
            print("↑ 发现新版知识库，运行 `python3 skills/update/scripts/update.py --apply`（或在 update 技能目录下运行 `python3 scripts/update.py --apply`）安装。")
        else:
            print("⛔ 查不到最新版本（网络不通或远端不可用），没有猜测。")

    if state == "major_upgrade_required":
        return EXIT_MAJOR_UPGRADE
    if failures or state in ("failed", "conflict"):
        return EXIT_UNKNOWN
    if applied or removed:
        return EXIT_UPDATED
    if state in ("latest", "ahead"):
        return EXIT_LATEST
    if state == "behind" and args.apply:
        return EXIT_UNKNOWN
    return EXIT_UPDATED if state == "behind" else EXIT_UNKNOWN


if __name__ == "__main__":
    sys.exit(main())
