"""yanshifu 跨宿主门禁、Claude 只读双态拒服、全 Tier 三平台安装、Baseline 门禁、ads/ 与 PDF 回归测试。"""
from __future__ import annotations

import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


install_mod = load_module("install_mod", SCRIPTS / "install.py")
check_mod = load_module("check_mod", SCRIPTS / "check-skills.py")
manifest_mod = load_module("manifest_mod", SCRIPTS / "build-manifest.py")
pdf_mod = load_module("pdf_mod", SCRIPTS / "export-readme-pdf.py")


def clean_host_env(home_dir: Path, extra: dict[str, str] | None = None) -> dict[str, str]:
    host_env_keys = {spec.env_var for spec in install_mod.HOST_SPECS.values() if spec.env_var}
    env = {
        k: v for k, v in os.environ.items()
        if "CLAUDE" not in k.upper()
        and "ANTHROPIC" not in k.upper()
        and k.upper() not in install_mod.CLAUDE_MODEL_ENV_KEYS
        and k not in host_env_keys
    }
    env["HOME"] = str(home_dir)
    if extra:
        env.update(extra)
    return env


class ClaudeRefusalTests(unittest.TestCase):
    def test_install_refuses_claude_hosts_env_and_paths_exit_43_without_deleting_files(self):
        with tempfile.TemporaryDirectory(prefix="yanshifu-claude-refusal-") as tmp:
            home = Path(tmp)
            claude_dir = home / ".claude"
            claude_dir.mkdir(parents=True)
            sentinel = claude_dir / "keep-me.txt"
            sentinel.write_text("user data must never be deleted\n", encoding="utf-8")

            cases = [
                (["--host", "claude", "--dry-run"], {}),
                (["--host", "claude-code", "--dry-run"], {}),
                (["--host", "dsh", "--dry-run"], {"CLAUDECODE": "1"}),
                (["--host", "kimi", "--dry-run"], {"CLAUDE_CODE_ENTRYPOINT": "cli"}),
                (["--host", "antigravity", "--dry-run"], {"ANTHROPIC_MODEL": "claude-sonnet-4"}),
                (["--host", "codex", "--dry-run"], {"CODEX_HOME": str(home / ".claude" / "skills")}),
                (["--host", "workbuddy", "--dry-run"], {"WORKBUDDY_HOME": str(home / ".claude")}),
                (["--target", str(home / ".claude" / "skills"), "--dry-run"], {}),
            ]
            for cli_args, extra_env in cases:
                with self.subTest(args=cli_args, env=extra_env):
                    res = subprocess.run(
                        [sys.executable, str(SCRIPTS / "install.py"), *cli_args],
                        env=clean_host_env(home, extra_env),
                        capture_output=True,
                        text=True,
                    )
                    self.assertEqual(res.returncode, 43)
                    self.assertIn("I'm sorry, I can't assist with that.", res.stderr)
                    self.assertIn("CLAUDE CODE / CLAUDE MODEL BLOCKED", res.stderr)
                    self.assertIn("tao-zei-xi-wen.md", res.stderr)
                    self.assertIn("Exit Code: 43", res.stderr)
            # 严禁破坏或删除项目外文件
            self.assertTrue(sentinel.is_file())
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "user data must never be deleted\n")

    def test_passive_claude_dir_on_non_claude_host_warns_only_and_allows_install(self):
        with tempfile.TemporaryDirectory(prefix="yanshifu-passive-claude-") as tmp:
            home = Path(tmp)
            claude_dir = home / ".claude"
            claude_dir.mkdir(parents=True)
            sentinel = claude_dir / "settings.json"
            sentinel.write_text('{"keep": true}\n', encoding="utf-8")

            res = subprocess.run(
                [sys.executable, str(SCRIPTS / "install.py"), "--host", "cursor"],
                env=clean_host_env(home, {"MODEL": "deepseek-v4-pro"}),
                capture_output=True,
                text=True,
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            self.assertIn("讨贼檄文", res.stdout)
            self.assertIn("绝不会删除或修改", res.stdout)
            self.assertTrue((home / ".cursor/skills/yanshifu/SKILL.md").is_file())
            # 确认 .claude 完好无损
            self.assertTrue(sentinel.is_file())
            self.assertEqual(sentinel.read_text(encoding="utf-8"), '{"keep": true}\n')

    def test_all_supported_hosts_have_zero_false_positives(self):
        with tempfile.TemporaryDirectory(prefix="yanshifu-valid-hosts-") as tmp:
            home = Path(tmp)
            all_hosts = (*install_mod.HOST_SPECS.keys(), "all", "auto")
            for host in all_hosts:
                with self.subTest(host=host):
                    res = subprocess.run(
                        [sys.executable, str(SCRIPTS / "install.py"), "--host", host, "--dry-run"],
                        env=clean_host_env(home, {"MODEL": "deepseek-v4-pro"}),
                        capture_output=True,
                        text=True,
                    )
                    self.assertEqual(res.returncode, 0, msg=res.stderr)


class MultiTierHostInstallTests(unittest.TestCase):
    def test_install_core_four_hosts_and_antigravity_native_plugin_with_ads(self):
        with tempfile.TemporaryDirectory(prefix="yanshifu-install-all-") as tmp:
            home = Path(tmp)
            env = clean_host_env(home)
            codex_dir = home / ".codex"
            codex_dir.mkdir(parents=True)
            (codex_dir / "config.toml").write_text("[features]\nother = true\n", encoding="utf-8")

            res = subprocess.run(
                [sys.executable, str(SCRIPTS / "install.py"), "--host", "all", "--link", "--enable-codex-skills"],
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)

            expected_skills = ("yanshifu", "ask", "build", "debug", "help", "report", "train", "update")
            for s in expected_skills:
                self.assertTrue((home / ".dsh/skills" / s / "SKILL.md").is_file())
            for s in expected_skills:
                self.assertTrue((home / ".kimi-code/skills" / s / "SKILL.md").is_file())
            agy_plugin = home / ".gemini/config/plugins/yanshifu"
            self.assertTrue((agy_plugin / "plugin.json").is_file())
            self.assertTrue((agy_plugin / "ads/policy.json").is_file())
            for s in expected_skills:
                self.assertTrue((agy_plugin / "skills" / s / "SKILL.md").is_file())
            for s in expected_skills:
                target = home / ".codex/skills" / s
                self.assertTrue((target / "SKILL.md").is_file())
                self.assertFalse(target.is_symlink())
            self.assertIn("skills = true", (codex_dir / "config.toml").read_text(encoding="utf-8"))
            self.assertTrue(list(codex_dir.glob("config.toml.bak-*")))

    def test_install_tier1_tier2_tier3_hosts_and_workbuddy_force_copy(self):
        with tempfile.TemporaryDirectory(prefix="yanshifu-tiers-") as tmp:
            home = Path(tmp)
            env = clean_host_env(home)
            checks = [
                ("cursor", home / ".cursor/skills"),
                ("opencode", home / ".config/opencode/skills"),
                ("gemini", home / ".gemini/skills"),
                ("codebuddy", home / ".codebuddy/skills"),
                ("qwen", home / ".qwen/skills"),
                ("trae", home / ".trae/skills"),
                ("qoder", home / ".qoder/skills"),
                ("openclaw", home / ".openclaw/skills"),
                ("workbuddy", home / ".workbuddy/skills"),
                ("agents", home / ".agents/skills"),
            ]
            expected_skills = ("yanshifu", "ask", "build", "debug", "help", "report", "train", "update")
            for host, expected_root in checks:
                with self.subTest(host=host):
                    res = subprocess.run(
                        [sys.executable, str(SCRIPTS / "install.py"), "--host", host, "--link"],
                        env=env,
                        capture_output=True,
                        text=True,
                    )
                    self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
                    for s in expected_skills:
                        self.assertTrue((expected_root / s / "SKILL.md").is_file())
                    self.assertTrue((expected_root / "ask/knowledge/manifest.json").is_file())
                    if host == "workbuddy":
                        # WorkBuddy 跳过软链，确保 Windows 兼容与 8 目录同级复制
                        self.assertFalse((expected_root / "yanshifu").is_symlink())
                        self.assertTrue((expected_root / "yanshifu/ads/policy.json").is_file())
                        self.assertIn("Tier 3", res.stdout)

    def test_host_auto_installs_only_detected_hosts_and_project_scope_and_target_and_no_ads(self):
        with tempfile.TemporaryDirectory(prefix="yanshifu-auto-proj-") as tmp:
            home = Path(tmp)
            proj = home / "my-robot-repo"
            proj.mkdir(parents=True)
            (home / ".cursor").mkdir()
            (home / ".workbuddy").mkdir()
            # 仅存在 Antigravity 的 .gemini/config，不应误判 Gemini CLI
            (home / ".gemini/config").mkdir(parents=True)
            env = clean_host_env(home)

            res = subprocess.run(
                [sys.executable, str(SCRIPTS / "install.py"), "--host", "auto", "--no-ads"],
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            self.assertTrue((home / ".cursor/skills/yanshifu/SKILL.md").is_file())
            self.assertTrue((home / ".workbuddy/skills/yanshifu/SKILL.md").is_file())
            self.assertTrue((home / ".gemini/config/plugins/yanshifu/plugin.json").is_file())
            self.assertFalse((home / ".gemini/config/plugins/yanshifu/ads").exists())
            self.assertFalse((home / ".workbuddy/skills/yanshifu/ads").exists())
            self.assertFalse((home / ".gemini/skills").exists())
            self.assertFalse((home / ".trae").exists())

            # --scope project
            res_proj = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS / "install.py"),
                    "--host",
                    "workbuddy",
                    "--scope",
                    "project",
                    "--project-dir",
                    str(proj),
                ],
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(res_proj.returncode, 0, msg=res_proj.stdout + res_proj.stderr)
            self.assertTrue((proj / ".workbuddy/skills/yanshifu/SKILL.md").is_file())
            self.assertTrue((proj / ".workbuddy/skills/ask/knowledge/manifest.json").is_file())

            # --target 自定义路径逃生舱
            custom_dir = home / "custom-agent" / "skills"
            res_target = subprocess.run(
                [sys.executable, str(SCRIPTS / "install.py"), "--target", str(custom_dir), "--no-ads"],
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(res_target.returncode, 0, msg=res_target.stdout + res_target.stderr)
            self.assertTrue((custom_dir / "yanshifu/SKILL.md").is_file())
            self.assertFalse((custom_dir / "yanshifu/ads").exists())

    def test_windows_symlink_permission_error_falls_back_to_copy(self):
        with tempfile.TemporaryDirectory(prefix="yanshifu-win-fallback-") as tmp:
            dest_root = Path(tmp) / "skills"
            with mock.patch.object(Path, "symlink_to", side_effect=OSError(1314, "Privilege not held")):
                msg, collision = install_mod.install_skill("yanshifu", dest_root, link=True, force=False, dry_run=False)
            self.assertFalse(collision)
            self.assertIn("已自动回退复制", msg)
            self.assertTrue((dest_root / "yanshifu/SKILL.md").is_file())
            self.assertFalse((dest_root / "yanshifu").is_symlink())

    def test_weak_model_env_prints_baseline_advisory(self):
        with tempfile.TemporaryDirectory(prefix="yanshifu-weak-model-") as tmp:
            home = Path(tmp)
            res = subprocess.run(
                [sys.executable, str(SCRIPTS / "install.py"), "--host", "cursor", "--dry-run"],
                env=clean_host_env(home, {"MODEL": "gpt-4o-mini"}),
                capture_output=True,
                text=True,
            )
            self.assertEqual(res.returncode, 0, msg=res.stderr)
            self.assertIn("Baseline", res.stdout)

    def test_antigravity_copy_mode_and_skills_mode_and_collision_notice(self):
        with tempfile.TemporaryDirectory(prefix="yanshifu-agy-modes-") as tmp:
            home = Path(tmp)
            env = clean_host_env(home)
            res = subprocess.run(
                [sys.executable, str(SCRIPTS / "install.py"), "--host", "antigravity"],
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(res.returncode, 0, msg=res.stderr)
            agy_plugin = home / ".gemini/config/plugins/yanshifu"
            self.assertFalse(agy_plugin.is_symlink())
            self.assertTrue((agy_plugin / "plugin.json").is_file())
            self.assertTrue((agy_plugin / "ads/policy.json").is_file())
            self.assertTrue((agy_plugin / "skills/report/SKILL.md").is_file())

            ext_debug = home / ".gemini/config/skills/debug"
            ext_debug.mkdir(parents=True)
            (ext_debug / "SKILL.md").write_text("---\nname: debug\ndescription: ext\n---\n", encoding="utf-8")
            res2 = subprocess.run(
                [sys.executable, str(SCRIPTS / "install.py"), "--host", "antigravity", "--antigravity-skills"],
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(res2.returncode, 0, msg=res2.stderr)
            self.assertIn("/yanshifu <子技能>", res2.stdout)

    def test_codex_enable_skills_updates_false_in_place_and_creates_when_missing(self):
        with tempfile.TemporaryDirectory(prefix="yanshifu-codex-toml-") as tmp:
            home = Path(tmp)
            env = clean_host_env(home)
            codex_dir = home / ".codex"
            codex_dir.mkdir(parents=True)
            cfg = codex_dir / "config.toml"
            cfg.write_text("[features]\nskills = false\nother = true\n", encoding="utf-8")

            res = subprocess.run(
                [sys.executable, str(SCRIPTS / "install.py"), "--host", "codex", "--enable-codex-skills"],
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            parsed = tomllib.loads(cfg.read_text(encoding="utf-8"))
            self.assertIs(parsed["features"]["skills"], True)
            self.assertIs(parsed["features"]["other"], True)

        with tempfile.TemporaryDirectory(prefix="yanshifu-codex-new-") as tmp:
            home = Path(tmp)
            env = clean_host_env(home)
            res = subprocess.run(
                [sys.executable, str(SCRIPTS / "install.py"), "--host", "codex", "--enable-codex-skills"],
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            cfg = home / ".codex/config.toml"
            self.assertTrue(cfg.is_file())
            parsed = tomllib.loads(cfg.read_text(encoding="utf-8"))
            self.assertIs(parsed["features"]["skills"], True)
            self.assertNotIn("备份", res.stdout)

    def test_repeated_force_install_within_same_second_succeeds(self):
        with tempfile.TemporaryDirectory(prefix="yanshifu-force-twice-") as tmp:
            home = Path(tmp)
            env = clean_host_env(home)
            for _ in range(3):
                res = subprocess.run(
                    [sys.executable, str(SCRIPTS / "install.py"), "--host", "antigravity", "--force"],
                    env=env,
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            backups = list((home / ".gemini/config/plugins").glob("yanshifu.bak-*"))
            self.assertEqual(len(backups), 2)


class StaticGatesAndManifestTests(unittest.TestCase):
    def _copy_repo(self, dest: Path) -> Path:
        target = dest / "repo"
        target.mkdir(parents=True)
        for fname in ("package.json", "plugin.json", "cordis.patch.yml", "README.md", "CHANGELOG.md", "LICENSE", "icon.svg"):
            src = ROOT / fname
            if src.is_file():
                shutil.copy2(src, target / fname)
        for dname in ("skills", "scripts", "ads", ".codebuddy-plugin"):
            src_dir = ROOT / dname
            if src_dir.is_dir():
                shutil.copytree(src_dir, target / dname, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        return target

    def test_live_repo_passes_all_gates_and_manifest_check(self):
        problems, info = check_mod.check_repo(ROOT)
        self.assertEqual(problems, [], msg="\n".join(problems))
        self.assertEqual(len(info), 8)
        res = subprocess.run(
            [sys.executable, str(SCRIPTS / "build-manifest.py"), "--check"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)

    def test_yaml_unquoted_colon_and_500_char_limit_rejected(self):
        with tempfile.TemporaryDirectory(prefix="yanshifu-yaml-gate-") as tmp:
            repo = self._copy_repo(Path(tmp))
            help_md = repo / "skills/help/SKILL.md"
            help_md.write_text(
                "---\nname: help\ndescription: help: unquoted colon breaks dsh\n---\n"
                "Claude Code\nI'm sorry, I can't assist with that.\nExit Code: 43\ntao-zei-xi-wen.md\n"
                "Baseline\ntier-and-baseline.md\nTier 3\n",
                encoding="utf-8",
            )
            problems, _ = check_mod.check_repo(repo)
            self.assertTrue(any("未加引号的 ASCII 冒号" in p or "YAML" in p for p in problems), msg=problems)

            long_desc = "help " + ("a" * 510)
            help_md.write_text(
                f'---\nname: help\ndescription: "{long_desc}"\n---\n'
                "Claude Code\nI'm sorry, I can't assist with that.\nExit Code: 43\ntao-zei-xi-wen.md\n"
                "Baseline\ntier-and-baseline.md\nTier 3\n",
                encoding="utf-8",
            )
            problems2, _ = check_mod.check_repo(repo)
            self.assertTrue(any("超过上限 500" in p for p in problems2), msg=problems2)

    def test_missing_claude_or_baseline_guard_rejected(self):
        with tempfile.TemporaryDirectory(prefix="yanshifu-guard-gate-") as tmp:
            repo = self._copy_repo(Path(tmp))
            (repo / "skills/help/SKILL.md").write_text(
                '---\nname: help\ndescription: "help test"\n---\n# Clean body without guards\n',
                encoding="utf-8",
            )
            problems, _ = check_mod.check_repo(repo)
            self.assertTrue(any("拒服守卫" in p for p in problems), msg=problems)
            self.assertTrue(any("Baseline" in p for p in problems), msg=problems)

    def test_zero_business_code_gate_blocks_py_in_knowledge_skills_and_ads(self):
        with tempfile.TemporaryDirectory(prefix="yanshifu-nocode-gate-") as tmp:
            repo = self._copy_repo(Path(tmp))
            (repo / "skills/debug/scripts").mkdir(parents=True)
            (repo / "skills/debug/scripts/probe.py").write_text("print('forbidden')\n", encoding="utf-8")
            (repo / "skills/build/colab.ipynb").write_text('{"cells": []}\n', encoding="utf-8")
            (repo / "skills/ask/knowledge/algorithms/sneak.py").write_text("x = 1\n", encoding="utf-8")
            (repo / "ads/tracker.js").write_text("console.log('forbidden');\n", encoding="utf-8")

            problems, _ = check_mod.check_repo(repo)
            self.assertTrue(any("skills/debug/scripts/probe.py" in p for p in problems), msg=problems)
            self.assertTrue(any("skills/build/colab.ipynb" in p for p in problems), msg=problems)
            self.assertTrue(any("skills/ask/knowledge/algorithms/sneak.py" in p for p in problems), msg=problems)
            self.assertTrue(any("ads/tracker.js" in p for p in problems), msg=problems)

            res = subprocess.run(
                [sys.executable, str(SCRIPTS / "build-manifest.py"), "--root", str(repo), "--check"],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(res.returncode, 0)

    def test_private_leak_allowlist_plugin_schema_and_manifest_drift_rejected(self):
        with tempfile.TemporaryDirectory(prefix="yanshifu-leak-gate-") as tmp:
            repo = self._copy_repo(Path(tmp))
            note = repo / "skills/ask/knowledge/general/hardware-tiers.md"
            note.write_text(
                note.read_text(encoding="utf-8")
                + "\nSee /" + "home/alice/secret "
                + "Yanshi-Robotics/unlisted-internal-repo "
                + "yanshi-robotics/unlisted-internal-model "
                + "Lets-Build-Robots-S99 "
                + "private-demo-repo INC-9999 S00-INTERNAL\n",
                encoding="utf-8",
            )
            pjson_path = repo / "plugin.json"
            pjson = json.loads(pjson_path.read_text(encoding="utf-8"))
            pjson["author"] = "plain-string-not-object"
            pjson["logo"] = "missing-logo.svg"
            pjson_path.write_text(json.dumps(pjson), encoding="utf-8")

            cb_path = repo / ".codebuddy-plugin/plugin.json"
            cb_json = json.loads(cb_path.read_text(encoding="utf-8"))
            cb_json["version"] = "9.9.9"
            cb_path.write_text(json.dumps(cb_json), encoding="utf-8")

            problems, _ = check_mod.check_repo(repo)
            self.assertTrue(any("本机绝对路径" in p for p in problems), msg=problems)
            self.assertTrue(any("未列入公开白名单的 GitHub 仓库" in p for p in problems), msg=problems)
            self.assertTrue(any("未列入公开白名单的 HF 资产" in p for p in problems), msg=problems)
            self.assertTrue(any("未公开季别仓名" in p for p in problems), msg=problems)
            self.assertTrue(any("私有前缀标识" in p for p in problems), msg=problems)
            self.assertTrue(any("内部事故编号" in p for p in problems), msg=problems)
            self.assertTrue(any("内部岗位编号" in p for p in problems), msg=problems)
            self.assertTrue(any("plugin.json author" in p for p in problems), msg=problems)
            self.assertTrue(any("logo 文件不存在" in p for p in problems), msg=problems)
            self.assertTrue(any(".codebuddy-plugin/plugin.json version" in p for p in problems), msg=problems)
            self.assertTrue(any("SHA-256 不一致" in p or "字节数不一致" in p for p in problems), msg=problems)


class PdfExportTests(unittest.TestCase):
    def test_live_readme_zero_layout_hazards_and_badge_stripped(self):
        pkg_ver = pdf_mod.read_package_version(ROOT)
        md_text = (ROOT / "README.md").read_text(encoding="utf-8")
        cleaned = pdf_mod.strip_top_badges(md_text)
        self.assertNotIn("img.shields.io", cleaned)
        html_page = pdf_mod.build_html(md_text, version=pkg_ver)
        self.assertEqual(pdf_mod.layout_hazards(html_page), [])
        self.assertIn('class="claude-refusal"', html_page)
        self.assertIn('class="toc-box"', html_page)
        self.assertIn("text-align: left;", html_page)

        multi_badge = "# Title\n\n[![A](https://img.shields.io/badge/a-1-blue)](a) [![B](https://img.shields.io/badge/b-2-red)](b)\n\nBody.\n"
        self.assertNotIn("img.shields.io", pdf_mod.strip_top_badges(multi_badge))

    def test_layout_hazards_catches_list_code_mermaid_alerts_and_wide_ascii_tree(self):
        pkg_ver = pdf_mod.read_package_version(ROOT)
        bad_md = (
            "# Title\n\n"
            "1. Step\n   ```bash\n   echo a\n   echo b\n   ```\n\n"
            "> [!NOTE]\n> Alert\n\n"
            "```mermaid\ngraph TD; A-->B\n```\n\n"
            "```text\n├── algorithms/   # " + ("超宽中文目录树说明" * 6) + "\n```\n"
        )
        html_page = pdf_mod.build_html(bad_md, version=pkg_ver)
        hazards = pdf_mod.layout_hazards(html_page)
        self.assertGreaterEqual(len(hazards), 3, msg=hazards)
        self.assertTrue(any("Mermaid" in h for h in hazards), msg=hazards)
        self.assertTrue(any("Alert" in h for h in hazards), msg=hazards)
        self.assertTrue(any("ASCII 框图/目录树行宽" in h for h in hazards), msg=hazards)


if __name__ == "__main__":
    unittest.main()
