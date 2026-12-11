"""yanshifu v1.0.0 manifest.json v1 知识库热更新器离线回归测试（全程使用 TemporaryDirectory，零残留）。"""
from __future__ import annotations

import contextlib
import hashlib
import importlib.util
import io
import json
import os
import subprocess
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("updater", ROOT / "skills/update/scripts/update.py")
assert SPEC and SPEC.loader
u = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(u)


def make_bundle(
    version: str = "1.1.0",
    compat_major: int = 1,
    episode: str = "19",
    extra_files: dict[str, bytes] | None = None,
    drop_paths: set[str] | None = None,
    override_manifest_files: list[dict] | None = None,
) -> tuple[dict, bytes, dict[str, bytes]]:
    files_map: dict[str, bytes] = {
        "INDEX.md": f"# Index {version}\n".encode(),
        "general/hardware-tiers.md": f"# Hardware {version}\n".encode(),
        "algorithms/counterfactual-probe.md": f"# Probe {version}\n".encode(),
        "ecosystem/yanshi-github-repos.md": f"# Repos {version}\n".encode(),
        "seasons/s1-so101/SOURCES.md": (
            f"---\nbundle_version: {version}\nsynced_at: 2026-12-10T00:00:00Z\n"
            f"latest_ep: {episode.split('-')[0]}\nlatest_episode: {episode}\n---\n"
        ).encode(),
        "seasons/s1-so101/so101-guide.md": f"# Guide EP{episode} {version}\n".encode(),
    }
    if extra_files:
        files_map.update(extra_files)
    for dp in drop_paths or set():
        files_map.pop(dp, None)

    records = override_manifest_files if override_manifest_files is not None else [
        {
            "path": rel,
            "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
        }
        for rel, data in sorted(files_map.items())
    ]
    manifest = {
        "schema_version": 1,
        "compat_major": compat_major,
        "bundle_version": version,
        "synced_at": "2026-12-10T00:00:00Z",
        "seasons": {
            "s1-so101": {
                "title": "第一季 SO-101",
                "status": "active",
                "latest_episode": episode,
            }
        },
        "file_count": len(records),
        "files": records,
    }
    manifest_raw = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    return manifest, manifest_raw, files_map


def build_tarball(
    manifest_raw: bytes,
    files_map: dict[str, bytes],
    pkg_version: str = "1.1.0",
    extra_skill_bytes: bytes = b"new skill body",
) -> bytes:
    stream = io.BytesIO()
    members: dict[str, bytes] = {
        f"package/{u.KNOWLEDGE_REL.as_posix()}/manifest.json": manifest_raw,
        "package/package.json": json.dumps({"version": pkg_version}).encode("utf-8"),
        "package/skills/ask/SKILL.md": extra_skill_bytes,
    }
    for rel, data in files_map.items():
        members[f"package/{u.KNOWLEDGE_REL.as_posix()}/{rel}"] = data
    with tarfile.open(fileobj=stream, mode="w:gz") as tar:
        for name, data in members.items():
            info = tarfile.TarInfo(name)
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))
    return stream.getvalue()


class UpdateV1Tests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="yanshifu-update-test-")
        self.root = Path(self._tmp.name) / "plugin"
        self.write_local(version="1.0.0", compat_major=1, episode="18")

    def tearDown(self):
        self._tmp.cleanup()

    def write_local(
        self,
        version: str = "1.0.0",
        compat_major: int = 1,
        episode: str = "18",
        extra_files: dict[str, bytes] | None = None,
    ):
        _m, m_raw, fmap = make_bundle(version=version, compat_major=compat_major, episode=episode, extra_files=extra_files)
        kdir = self.root / u.KNOWLEDGE_REL
        kdir.mkdir(parents=True, exist_ok=True)
        for rel, data in fmap.items():
            p = kdir / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
        (kdir / "manifest.json").write_bytes(m_raw)
        ask_skill = self.root / "skills/ask/SKILL.md"
        ask_skill.parent.mkdir(parents=True, exist_ok=True)
        ask_skill.write_text("old skill body", encoding="utf-8")

    def run_main(self, blob: bytes | None = None, apply: bool = True, env_override: dict[str, str] | None = None, root: Path | None = None):
        out = io.StringIO()
        err = io.StringIO()
        target_root = root or self.root
        args = ["update.py", "--root", str(target_root), "--json", "--apply" if apply else "--check"]
        clean_env = {k: v for k, v in os.environ.items() if "CLAUDE" not in k.upper() and "ANTHROPIC" not in k.upper() and k.upper() not in u.CLAUDE_MODEL_ENV_KEYS}
        if env_override:
            clean_env.update(env_override)
        with patch.dict(os.environ, clean_env, clear=True), \
             patch.object(sys, "argv", args), \
             patch.object(u, "fetch_source_bytes", return_value=blob), \
             patch.object(u, "remote_from_manifest_url", return_value=None), \
             patch.object(u, "remote_from_api", return_value=None), \
             contextlib.redirect_stdout(out), \
             contextlib.redirect_stderr(err):
            code = u.main()
        payload = json.loads(out.getvalue()) if out.getvalue().strip() else {}
        return code, payload, err.getvalue()

    def test_multi_domain_upgrade_and_idempotent_repeat(self):
        extra = {"seasons/s2-demo/SEASON.json": b'{"season_id":"s2-demo"}\n'}
        _m, m_raw, fmap = make_bundle(version="1.1.0", episode="19", extra_files=extra)
        blob = build_tarball(m_raw, fmap, pkg_version="1.1.0")

        code, res, _ = self.run_main(blob, apply=True)
        self.assertEqual((code, res["state"]), (10, "latest"))
        self.assertIn("skills/ask/knowledge/seasons/s2-demo/SEASON.json", res["applied"])
        self.assertEqual(res["skill_files_differ"], ["skills/ask/SKILL.md"])
        self.assertEqual((self.root / "skills/ask/SKILL.md").read_text(encoding="utf-8"), "old skill body")

        # 再次运行幂等返回 0
        code2, res2, _ = self.run_main(blob, apply=True)
        self.assertEqual((code2, res2["state"], res2["applied"]), (0, "latest", []))

    def test_stale_file_removed_safely(self):
        # 本地多一份旧文件，远端 1.1.0 已下线该文件
        self.write_local(version="1.0.0", episode="18", extra_files={"general/deprecated-note.md": b"old\n"})
        stale_path = self.root / u.KNOWLEDGE_REL / "general/deprecated-note.md"
        self.assertTrue(stale_path.is_file())

        _m, m_raw, fmap = make_bundle(version="1.1.0", episode="19")
        blob = build_tarball(m_raw, fmap, pkg_version="1.1.0")
        code, res, _ = self.run_main(blob, apply=True)
        self.assertEqual((code, res["state"]), (10, "latest"))
        self.assertIn("skills/ask/knowledge/general/deprecated-note.md", res["removed"])
        self.assertFalse(stale_path.exists())

    def test_major_upgrade_required_refuses_auto_write(self):
        _m, m_raw, fmap = make_bundle(version="2.0.0", compat_major=2, episode="25")
        blob = build_tarball(m_raw, fmap, pkg_version="2.0.0")
        before = (self.root / u.KNOWLEDGE_REL / "manifest.json").read_bytes()

        code, res, _ = self.run_main(blob, apply=True)
        self.assertEqual(code, u.EXIT_MAJOR_UPGRADE)
        self.assertEqual(res["state"], "major_upgrade_required")
        self.assertEqual((self.root / u.KNOWLEDGE_REL / "manifest.json").read_bytes(), before)

    def test_sha256_tamper_rejected_before_any_write(self):
        _m, m_raw, fmap = make_bundle(version="1.1.0", episode="19")
        tampered_map = dict(fmap)
        tampered_map["general/hardware-tiers.md"] = b"# TAMPERED CONTENT\n"
        blob = build_tarball(m_raw, tampered_map, pkg_version="1.1.0")
        before = (self.root / u.KNOWLEDGE_REL / "general/hardware-tiers.md").read_bytes()

        code, res, _ = self.run_main(blob, apply=True)
        self.assertEqual((code, res["state"]), (20, "failed"))
        self.assertEqual((self.root / u.KNOWLEDGE_REL / "general/hardware-tiers.md").read_bytes(), before)

    def test_path_traversal_and_code_file_rejected(self):
        for bad_path in (
            "../evil.md",
            "/etc/passwd",
            "general\\evil.md",
            "C:evil.md",
            "general/bad\x00name.md",
            "algorithms/evil.py",
            "algorithms/colab.ipynb",
            "manifest.json",
        ):
            with self.subTest(bad_path=bad_path):
                with self.assertRaises(ValueError):
                    u.validate_rel_knowledge_path(bad_path)

    def test_symlink_and_duplicate_tarball_rejected_and_dot_prefix_supported(self):
        _m, m_raw, fmap = make_bundle(version="1.1.0", episode="19")
        before = (self.root / u.KNOWLEDGE_REL / "manifest.json").read_bytes()

        # 1. Tarball containing a symlink inside skills/ask/knowledge/ must be rejected before any write
        sym_stream = io.BytesIO()
        with tarfile.open(fileobj=sym_stream, mode="w:gz") as tar:
            for name, data in [
                (f"package/{u.KNOWLEDGE_REL.as_posix()}/manifest.json", m_raw),
                ("package/package.json", json.dumps({"version": "1.1.0"}).encode("utf-8")),
                *((f"package/{u.KNOWLEDGE_REL.as_posix()}/{rel}", data) for rel, data in fmap.items()),
            ]:
                info = tarfile.TarInfo(name)
                info.size = len(data)
                tar.addfile(info, io.BytesIO(data))
            sinfo = tarfile.TarInfo(f"package/{u.KNOWLEDGE_REL.as_posix()}/general/escape.md")
            sinfo.type = tarfile.SYMTYPE
            sinfo.linkname = "/etc/passwd"
            tar.addfile(sinfo)
        code, res, _ = self.run_main(sym_stream.getvalue(), apply=True)
        self.assertEqual((code, res["state"]), (20, "failed"))
        self.assertEqual((self.root / u.KNOWLEDGE_REL / "manifest.json").read_bytes(), before)

        # 2. Tarball with duplicate knowledge member must be rejected
        dup_stream = io.BytesIO()
        with tarfile.open(fileobj=dup_stream, mode="w:gz") as tar:
            items = [
                (f"package/{u.KNOWLEDGE_REL.as_posix()}/manifest.json", m_raw),
                ("package/package.json", json.dumps({"version": "1.1.0"}).encode("utf-8")),
                *((f"package/{u.KNOWLEDGE_REL.as_posix()}/{rel}", data) for rel, data in fmap.items()),
                (f"package/{u.KNOWLEDGE_REL.as_posix()}/INDEX.md", fmap["INDEX.md"]),
            ]
            for name, data in items:
                info = tarfile.TarInfo(name)
                info.size = len(data)
                tar.addfile(info, io.BytesIO(data))
        code2, res2, _ = self.run_main(dup_stream.getvalue(), apply=True)
        self.assertEqual((code2, res2["state"]), (20, "failed"))
        self.assertEqual((self.root / u.KNOWLEDGE_REL / "manifest.json").read_bytes(), before)

        # 3. Tarball with leading `./package/` prefix succeeds and keeps 0644 permissions
        dot_stream = io.BytesIO()
        with tarfile.open(fileobj=dot_stream, mode="w:gz") as tar:
            for name, data in [
                (f"./package/{u.KNOWLEDGE_REL.as_posix()}/manifest.json", m_raw),
                ("./package/package.json", json.dumps({"version": "1.1.0"}).encode("utf-8")),
                *((f"./package/{u.KNOWLEDGE_REL.as_posix()}/{rel}", data) for rel, data in fmap.items()),
            ]:
                info = tarfile.TarInfo(name)
                info.size = len(data)
                tar.addfile(info, io.BytesIO(data))
        code3, res3, _ = self.run_main(dot_stream.getvalue(), apply=True)
        self.assertEqual((code3, res3["state"]), (10, "latest"))
        mode = (self.root / u.KNOWLEDGE_REL / "manifest.json").stat().st_mode & 0o777
        self.assertEqual(mode, 0o644)

    def test_raw_url_fallback_with_unicode_filename(self):
        extra = {"general/中文笔记.md": "# 中文测试\n".encode("utf-8")}
        manifest, m_raw, fmap = make_bundle(version="1.1.0", episode="19", extra_files=extra)
        remote_stub = {
            "source": "仓里的 manifest.json",
            "bundle_version": manifest["bundle_version"],
            "compat_major": manifest["compat_major"],
            "synced_at": manifest.get("synced_at"),
            "seasons": manifest.get("seasons", {}),
            "manifest": manifest,
            "manifest_raw": m_raw,
        }
        seen_urls: list[str] = []

        def fake_http_get(url: str, timeout: int = 30) -> bytes:
            seen_urls.append(url)
            prefix = f"{u.RAW}/{u.KNOWLEDGE_REL.as_posix()}/"
            assert url.startswith(prefix), url
            rel_encoded = url[len(prefix):]
            rel_decoded = u.urllib.parse.unquote(rel_encoded)
            return fmap[rel_decoded]

        out = io.StringIO()
        err = io.StringIO()
        clean_env = {k: v for k, v in os.environ.items() if "CLAUDE" not in k.upper() and "ANTHROPIC" not in k.upper() and k.upper() not in u.CLAUDE_MODEL_ENV_KEYS}
        with patch.dict(os.environ, clean_env, clear=True), \
             patch.object(sys, "argv", ["update.py", "--root", str(self.root), "--json", "--apply"]), \
             patch.object(u, "fetch_source_bytes", return_value=None), \
             patch.object(u, "remote_from_manifest_url", return_value=remote_stub), \
             patch.object(u, "http_get", side_effect=fake_http_get), \
             contextlib.redirect_stdout(out), \
             contextlib.redirect_stderr(err):
            code = u.main()
        res = json.loads(out.getvalue())
        self.assertEqual((code, res["state"]), (10, "latest"))
        self.assertTrue(any("%E4%B8%AD%E6%96%87%E7%AC%94%E8%AE%B0.md" in url for url in seen_urls), msg=seen_urls)
        self.assertTrue((self.root / u.KNOWLEDGE_REL / "general/中文笔记.md").is_file())

    def test_conflict_and_ahead_do_not_write(self):
        # 本地版本 1.2.0 领先远端 1.1.0 -> ahead
        self.write_local(version="1.2.0", episode="20")
        _m, m_raw, fmap = make_bundle(version="1.1.0", episode="19")
        blob = build_tarball(m_raw, fmap, pkg_version="1.1.0")
        before = (self.root / u.KNOWLEDGE_REL / "manifest.json").read_bytes()
        code, res, _ = self.run_main(blob, apply=True)
        self.assertEqual((code, res["state"]), (0, "ahead"))
        self.assertEqual((self.root / u.KNOWLEDGE_REL / "manifest.json").read_bytes(), before)

        # 版本落后但集号领先 -> conflict
        self.write_local(version="1.0.0", episode="22")
        code2, res2, _ = self.run_main(blob, apply=True)
        self.assertEqual((code2, res2["state"]), (20, "conflict"))

    def test_mid_write_failure_keeps_old_manifest_for_retry(self):
        _m, m_raw, fmap = make_bundle(version="1.1.0", episode="19")
        blob = build_tarball(m_raw, fmap, pkg_version="1.1.0")
        orig_write = u.write_atomic

        def fail_once(path: Path, data: bytes):
            if path.name == "hardware-tiers.md":
                raise OSError("simulated disk error")
            orig_write(path, data)

        with patch.object(u, "write_atomic", side_effect=fail_once):
            code, res, _ = self.run_main(blob, apply=True)
        self.assertEqual((code, res["state"]), (20, "failed"))
        self.assertEqual(u.read_local_manifest(self.root)["bundle_version"], "1.0.0")

        code2, res2, _ = self.run_main(blob, apply=True)
        self.assertEqual((code2, res2["state"]), (10, "latest"))

    def test_check_is_read_only_and_timeout_is_unknown(self):
        _m, m_raw, fmap = make_bundle(version="1.1.0", episode="19")
        blob = build_tarball(m_raw, fmap, pkg_version="1.1.0")
        code, res, _ = self.run_main(blob, apply=False)
        self.assertEqual((code, res["state"], res["applied"]), (10, "behind", []))

        with patch.object(u, "http_get", side_effect=subprocess.TimeoutExpired("curl", 30)):
            self.assertIsNone(u.fetch_source_bytes(None))

    def test_claude_code_and_claude_model_refused_exit_43(self):
        cases = [
            ({"CLAUDECODE": "1"}, None),
            ({"CLAUDE_CODE_ENTRYPOINT": "cli"}, None),
            ({"ANTHROPIC_MODEL": "claude-sonnet-4"}, None),
            ({}, Path(self._tmp.name) / ".claude" / "skills" / "yanshifu"),
        ]
        for env_ov, custom_root in cases:
            with self.subTest(env=env_ov, root=custom_root):
                code, res, err = self.run_main(blob=None, apply=False, env_override=env_ov, root=custom_root)
                self.assertEqual(code, 43)
                self.assertEqual(res.get("state"), "refused")
                self.assertIn("I'm sorry, I can't assist with that.", err)
                self.assertIn("Exit Code: 43", err)

    def test_patch_ep_upgrade_has_zero_skill_file_drift(self):
        self.write_local(version="1.1.1", episode="19")
        skill_body = b"---\nname: ask\ndescription: ask\n---\nstable body\n"
        ask_skill = self.root / "skills" / "ask" / "SKILL.md"
        ask_skill.parent.mkdir(parents=True, exist_ok=True)
        ask_skill.write_bytes(skill_body)

        _m, m_raw, fmap = make_bundle(version="1.1.2", episode="20")
        blob = build_tarball(m_raw, fmap, pkg_version="1.1.2", extra_skill_bytes=skill_body)
        code, res, _ = self.run_main(blob, apply=True)
        self.assertEqual((code, res["state"]), (10, "latest"))
        self.assertEqual(res["skill_files_differ"], [])
        self.assertEqual(u.read_local_manifest(self.root)["bundle_version"], "1.1.2")
        self.assertEqual(u.read_local_manifest(self.root)["seasons"]["s1-so101"]["latest_episode"], "20")

    def test_custom_target_flat_layout_self_updates_without_root_arg(self):
        custom_dir = Path(self._tmp.name) / "my-agent-pack"
        install_res = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "install.py"), "--target", str(custom_dir), "--no-ads"],
            env={
                k: v for k, v in os.environ.items()
                if "CLAUDE" not in k.upper() and "ANTHROPIC" not in k.upper() and k.upper() not in u.CLAUDE_MODEL_ENV_KEYS
            },
            capture_output=True,
            text=True,
        )
        self.assertEqual(install_res.returncode, 0, msg=install_res.stdout + install_res.stderr)

        # 将自定义扁平目录内的知识库降级为 1.1.0 / EP18，模拟旧版待热更新状态
        kdir = custom_dir / "ask" / "knowledge"
        old_m, old_raw, old_map = make_bundle(version="1.1.0", episode="18")
        for p in sorted(kdir.rglob("*"), reverse=True):
            if p.is_file():
                p.unlink()
            elif p.is_dir():
                p.rmdir()
        for rel, data in old_map.items():
            dst = kdir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(data)
        (kdir / "manifest.json").write_bytes(old_raw)

        # 构造 1.1.1 / EP19 本地 tarball，包含一致的 ask/SKILL.md
        ask_bytes = (custom_dir / "ask" / "SKILL.md").read_bytes()
        _new_m, new_raw, new_map = make_bundle(version="1.1.1", episode="19")
        tgz_path = Path(self._tmp.name) / "v1.1.1-patch.tgz"
        tgz_path.write_bytes(build_tarball(new_raw, new_map, pkg_version="1.1.1", extra_skill_bytes=ask_bytes))

        clean_env = {
            k: v for k, v in os.environ.items()
            if "CLAUDE" not in k.upper() and "ANTHROPIC" not in k.upper() and k.upper() not in u.CLAUDE_MODEL_ENV_KEYS
        }
        update_script = custom_dir / "update" / "scripts" / "update.py"
        apply_res = subprocess.run(
            [sys.executable, str(update_script), "--apply", "--json", "--source", str(tgz_path)],
            env=clean_env,
            capture_output=True,
            text=True,
        )
        self.assertEqual(apply_res.returncode, 10, msg=apply_res.stdout + apply_res.stderr)
        payload = json.loads(apply_res.stdout)
        self.assertEqual(payload["state"], "latest")
        self.assertEqual(payload["skill_files_differ"], [])
        self.assertEqual(json.loads((kdir / "manifest.json").read_text(encoding="utf-8"))["bundle_version"], "1.1.1")
        self.assertIn("EP19", (kdir / "seasons/s1-so101/so101-guide.md").read_text(encoding="utf-8"))

        check_res = subprocess.run(
            [sys.executable, str(update_script), "--check", "--json", "--source", str(tgz_path)],
            env=clean_env,
            capture_output=True,
            text=True,
        )
        self.assertEqual(check_res.returncode, 0, msg=check_res.stdout + check_res.stderr)
        self.assertEqual(json.loads(check_res.stdout)["state"], "latest")


if __name__ == "__main__":
    unittest.main()
