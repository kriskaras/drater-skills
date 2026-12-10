"""Tests for the --forbid-file scope: only text this branch adds is checked for a reel creator's words.

Run: python3 scripts/test_forbid_scope.py
"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import skills  # noqa: E402


def git(root, *args):
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)


class ForbidScopeTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        git(self.root, "init", "-q", "-b", "main")
        git(self.root, "config", "user.email", "t@example.com")
        git(self.root, "config", "user.name", "t")
        (self.root / "SECURITY.md").write_text("We use the widget daily.\n")
        (self.root / "README.md").write_text("# Skills\n\n- old skill\n")
        git(self.root, "add", ".")
        git(self.root, "commit", "-q", "-m", "base")
        git(self.root, "checkout", "-q", "-b", "skill/new")
        self.old_root = skills.ROOT
        skills.ROOT = self.root

    def tearDown(self):
        skills.ROOT = self.old_root
        self.tmp.cleanup()

    def hits(self):
        return skills.forbid_scan(["widget"])

    def test_word_already_on_main_is_not_a_hit(self):
        (self.root / "skills").mkdir()
        (self.root / "skills" / "SKILL.md").write_text("A clean new skill.\n")
        self.assertEqual(self.hits(), [])

    def test_word_in_a_new_untracked_file_is_a_hit(self):
        (self.root / "skills").mkdir()
        (self.root / "skills" / "SKILL.md").write_text("Add a widget here.\n")
        self.assertEqual(len(self.hits()), 1)
        self.assertIn("skills/SKILL.md", self.hits()[0])

    def test_word_added_to_a_tracked_file_is_a_hit(self):
        with open(self.root / "README.md", "a") as f:
            f.write("- widget skill\n")
        self.assertEqual(len(self.hits()), 1)
        self.assertIn("README.md", self.hits()[0])

    def test_word_in_a_committed_new_file_is_a_hit(self):
        (self.root / "NEW.md").write_text("widget\n")
        git(self.root, "add", ".")
        git(self.root, "commit", "-q", "-m", "add new")
        self.assertTrue(any("NEW.md" in h for h in self.hits()))

    def test_word_in_a_commit_message_is_a_hit(self):
        (self.root / "NEW.md").write_text("clean\n")
        git(self.root, "add", ".")
        git(self.root, "commit", "-q", "-m", "feat: widget")
        self.assertTrue(any("commit message" in h for h in self.hits()))


if __name__ == "__main__":
    unittest.main()
