import importlib.util
import unittest
from pathlib import Path
spec = importlib.util.spec_from_file_location("check_commit", Path(__file__).resolve().parents[1] / "check_commit.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class CommitTest(unittest.TestCase):
    def test_valid(self):
        for subject in ("feat: add reviewer", "fix(editor): preserve edits", "feat(storage)!: change schema", "ci: validate titles"):
            self.assertTrue(module.valid(subject), subject)
    def test_invalid(self):
        for subject in ("update stuff", "Feat: add feature", "feat:", "fix: fix.", "fix: x ", "docs: " + "a"*100, "feat:  double", "fix: bad\ttitle", "fix: bad\nbody", "fix: bad\x7ftitle"):
            self.assertFalse(module.valid(subject), subject)
