import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCAFFOLD = Path(__file__).with_name("scaffold.py")

class ScaffoldTest(unittest.TestCase):
    def invoke(self, target, *args):
        return subprocess.run([sys.executable, str(SCAFFOLD), str(target), *args],
                              capture_output=True, text=True)

    def assertLocalLinks(self, root):
        for md in root.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", md.read_text()):
                if not link.startswith(("http", "#")):
                    self.assertTrue((md.parent / link).is_file(), (md, link))

    def test_full_inventory_and_local_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "full"
            r = self.invoke(out)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(len(list((out / "docs").glob("[0-9]*.md"))), 15)
            self.assertEqual(len(list((out / "docs/agents").glob("[0-9]*.md"))), 21)
            self.assertIn("PENDING", (out / "docs/00-index.md").read_text())
            self.assertLocalLinks(out)

    def test_lite_inventory_and_local_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "lite"
            r = self.invoke(out, "--mode", "lite")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(len(list(out.rglob("*.*"))), 5)
            self.assertLocalLinks(out)

    def test_dry_run_is_read_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "dry"
            r = self.invoke(out, "--dry-run")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("docs/00-index.md", r.stdout)
            self.assertFalse(out.exists())

    def test_refuses_existing_destination(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            existing = out / "AGENTS.md"
            existing.write_text("keep")
            self.assertNotEqual(self.invoke(out).returncode, 0)
            self.assertEqual(existing.read_text(), "keep")
            self.assertEqual(list(out.iterdir()), [existing])

    def test_refuses_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "link"
            out.symlink_to(Path(tmp) / "missing")
            self.assertNotEqual(self.invoke(out).returncode, 0)
            self.assertTrue(out.is_symlink())

if __name__ == "__main__":
    unittest.main()
