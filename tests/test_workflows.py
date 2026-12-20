"""Exercise the same CLI and files a maintainer hands to the next user."""

from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "scripts/project_memory.py"


class Workflows(unittest.TestCase):
    def cli(self, action, target, *args, code=0):
        result = subprocess.run(
            [sys.executable, "-B", str(CLI), action, str(target), *args],
            cwd=ROOT, capture_output=True, text=True, timeout=15,
        )
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, code, f"{action} {target}\n{output}")
        return output

    def test_repository(self):
        """维护仓库的四文件、默认交接路线和运行说明可达。"""
        self.cli("check", ROOT)
        self.cli("walk", ROOT)
        self.cli("walk", ROOT, "AGENTS.md", "README.md", "docs/project.md", "docs/handoff.md")

    def test_readme_only(self):
        """同一项目保留 README，生成三份文件，识别错误链接并恢复两跳导航。"""
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        project = Path(temp.name).resolve() / "项目 A"
        project.mkdir()
        readme = project / "README.md"
        original = b"# Demo\r\n"
        readme.write_bytes(original)
        generated = ("AGENTS.md", "docs/project.md", "tasks/todo.md")

        preview = self.cli("init", project)
        self.assertEqual(list(project.iterdir()), [readme], "预览不应创建文件")
        self.assertEqual(readme.read_bytes(), original)
        self.assertIn("KEEP README.md", preview.splitlines())
        self.assertCountEqual(re.findall(r"^CREATE (.+)$", preview, re.M), generated)
        token = re.search(r"--apply ([0-9a-f]{64})$", preview)
        self.assertIsNotNone(token, preview)

        self.cli("init", project, "--apply", token[1])
        self.assertEqual(readme.read_bytes(), original, "应用时改写了 README")
        self.assertCountEqual(
            (str(p.relative_to(project)) for p in project.rglob("*")),
            ("README.md", "docs", "tasks", *generated),
        )
        for name in generated:
            path = project / name
            self.assertFalse(path.is_symlink(), name)
            self.assertEqual(path.read_bytes(), (ROOT / "starter" / name).read_bytes(), name)

        for action in ("check", "walk"):
            self.assertIn("残留占位符", self.cli(action, project, code=1))

        # Isolate navigation in the disposable fixture. Never fill a user's project this way.
        for name in generated:
            path = project / name
            path.write_text(path.read_text().replace("待填写", "示例"))
        self.cli("check", project)
        route = self.cli("walk", project)
        self.assertRegex(route, r"AGENTS\.md:\d+ → tasks/todo\.md")
        self.assertRegex(route, r"tasks/todo\.md:\d+ → docs/project\.md")

        # A link to an existing but wrong file passes check and must fail walk.
        entry = project / "AGENTS.md"
        good = entry.read_text()
        entry.write_text(good.replace("tasks/todo.md", "README.md"))
        self.cli("check", project)
        failure = self.cli("walk", project, code=1)
        self.assertIn("缺少可用链接 AGENTS.md → tasks/todo.md", failure)
        entry.write_text(good)
        self.assertEqual(self.cli("walk", project), route)
        self.assertEqual(readme.read_bytes(), original)
