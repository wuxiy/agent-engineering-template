import contextlib
import io
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from scripts import project_memory as pm

ROOT = Path(__file__).resolve().parents[1]


class ProjectMemoryTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.root = self.base / "项目 A"
        self.root.mkdir()

    def run_cli(self, *args, code=0):
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            actual = pm.main([str(arg) for arg in args])
        self.assertEqual(actual, code, output.getvalue())
        return output.getvalue()

    def preview(self):
        output = self.run_cli("init", self.root)
        return re.search(r"--apply ([0-9a-f]{64})", output)[1]

    def apply(self, token, code=0):
        return self.run_cli("init", self.root, "--apply", token, code=code)

    def snapshot(self):
        return {str(p.relative_to(self.root)): p.read_bytes() if p.is_file() else None
                for p in self.root.rglob("*")}

    def test_create_replay_and_noop(self):
        token = self.preview()
        self.assertEqual(self.preview(), token)
        self.assertFalse(self.snapshot())
        self.apply(token)
        before = self.snapshot()
        for name in pm.FILES:
            self.assertEqual(before[name], (pm.STARTER / name).read_bytes())
        self.apply(token, 2)
        self.assertNotIn("CREATE", self.run_cli("init", self.root))
        self.assertIn("占位符", self.run_cli("check", self.root, code=1))
        self.assertEqual(before, self.snapshot())

    def test_keep_readme_license_git(self):
        (self.root / ".git").mkdir()
        for name in ["LICENSE", "README.md"]:
            (self.root / name).write_bytes(b"local\r\n")
        self.apply(self.preview())
        for name in ["LICENSE", "README.md"]:
            self.assertEqual((self.root / name).read_bytes(), b"local\r\n")

    def test_changed_readme_and_new_entry(self):
        f = self.root / "README.md"
        f.write_text("A")
        token = self.preview()
        f.write_text("B")
        self.apply(token, 2)
        token = self.preview()
        (self.root / "src").mkdir()
        self.apply(token, 2)
        self.assertEqual(self.snapshot(), {"README.md": b"B", "src": None})

    def test_token_bound_to_target_and_templates(self):
        token = self.preview()
        other = self.base / "other"
        other.mkdir()
        self.run_cli("init", other, "--apply", token, code=2)
        templates = self.base / "starter"
        shutil.copytree(pm.STARTER, templates)
        (templates / "AGENTS.md").write_text("new")
        with patch.object(pm, "STARTER", templates):
            self.apply(token, 2)
        self.assertFalse(self.snapshot())

    def test_custom_and_age(self):
        (self.root / "docs").mkdir()
        (self.root / "docs/overview.md").write_text("local")
        for name in ("docs/overview.md", "docs/index.md", "AGENTS.md"):
            (self.root / name).write_text("AGE" if name == "AGENTS.md" else "local")
            before = self.snapshot()
            for cmd in ("init", "check"):
                result = self.run_cli(cmd, self.root, code=1)
                self.assertIn("REVIEW", result)
                self.assertNotIn("--apply", result)
            self.assertEqual(before, self.snapshot())

    def test_age_wins_over_four_paths(self):
        self.apply(self.preview())
        (self.root / "docs/plans").mkdir()
        self.assertIn("AGE", self.run_cli("check", self.root, code=1))

    def test_symlinks_types_and_missing_root(self):
        link = self.base / "alias"
        link.symlink_to(self.root, target_is_directory=True)
        for path in [link, self.base / "missing", ""]:
            self.run_cli("init", path, code=2)
        (self.root / "docs").symlink_to(self.base)
        self.run_cli("init", self.root, code=2)
        (self.root / "docs").unlink()
        (self.root / "README.md").mkdir()
        self.run_cli("init", self.root, code=2)

    def test_file_link_blocks_create(self):
        (self.root / "AGENTS.md").symlink_to(self.base / "missing")
        self.run_cli("init", self.root, code=2)
        self.assertFalse((self.base / "missing").exists())

    def test_concurrent_conflict(self):
        token = self.preview()
        real_open = os.open

        def conflict(path, flags, *args, **kwargs):
            if path == "AGENTS.md":
                (self.root / path).write_text("concurrent")
            return real_open(path, flags, *args, **kwargs)

        with patch.object(pm.os, "open", conflict):
            self.assertIn("未创建", self.apply(token, 2))
        self.assertEqual((self.root / "AGENTS.md").read_text(), "concurrent")
        self.assertFalse((self.root / "docs").exists())
        self.assertIn("REVIEW", self.run_cli("init", self.root, code=1))

    def test_check_links_fences_and_escape(self):
        self.apply(self.preview())
        for name in pm.FILES:
            path = self.root / name
            path.write_text(path.read_text().replace("待填写", "示例"))
        readme = self.root / "README.md"
        readme.write_text("[ok](docs/project.md#abc) [site](https://example.org/a) [a](#b)\n"
                          "~~~md\n[ignore](missing)\n~~~\n`[ignored](x)`\n")
        self.run_cli("check", self.root)
        readme.write_text("[bad](missing) [escape](%2e%2e/secret) [link](alias)\n")
        (self.root / "alias").symlink_to(self.base)
        before = self.snapshot()
        output = self.run_cli("check", self.root, code=1)
        self.assertIn("缺失引用", output)
        self.assertEqual(output.count("越界引用"), 2)
        self.assertEqual(before, self.snapshot())

    def test_detached_skill(self):
        bundle = self.base / "w-project-memory"
        shutil.copytree(ROOT / "skills" / bundle.name, bundle)
        cli = [sys.executable, "-B", str(bundle / "scripts/project_memory.py")]
        def execute(*args):
            return subprocess.run(cli + list(args), cwd=self.base, text=True,
                                  capture_output=True)
        preview = execute("init", self.root)
        self.assertEqual(preview.returncode, 0, preview.stderr)
        token = re.search(r"--apply ([0-9a-f]{64})", preview.stdout)[1]
        self.assertEqual(token, self.preview())
        self.assertEqual(execute("init", self.root, "--apply", token).returncode, 0)
        self.assertEqual(execute("check", self.root).returncode, 1)
        for name in pm.FILES:
            self.assertEqual((self.root / name).read_bytes(), (pm.STARTER / name).read_bytes())
