"""Check optional adapter diagnostics in isolated CLI environments."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = "references/production.md"


class DependencyTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)

    def missing(self, cmd, package, *commands):
        result = subprocess.run(cmd, cwd=ROOT, check=False, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(package, result.stderr)
        self.assertIn(GUIDE, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        guide = (ROOT / GUIDE).read_text(encoding="utf-8").splitlines()
        for command in commands:
            self.assertIn(command, result.stderr)
            self.assertIn(command, guide)

    def test_python_adapters(self):
        # Ignore site-packages and PYTHONPATH even on a fully provisioned renderer.
        python = [sys.executable, "-E", "-S"]
        for package, args in [
            ("python-pptx", ["scripts/deck.py", "examples/deck.json", "--out", self.out, "--pptx"]),
            ("PyMuPDF", ["scripts/contact-sheet.py", "test.pdf", "--out", self.out]),
            ("PyMuPDF", ["scripts/inspect-style.py", "test.pdf"]),
            ("Pillow", ["scripts/inspect-style.py", "test.png"]),
        ]:
            with self.subTest(package=package, script=args[0]):
                self.missing(
                    [*python, *args],
                    package,
                    "python3 -m pip install 'python-pptx>=1,<2' 'Pillow>=10' 'PyMuPDF>=1.23'",
                )
        self.assertFalse((self.out / "deck.html").exists())
        subprocess.run(
            [*python, "scripts/deck.py", "examples/deck.json", "--out", self.out],
            cwd=ROOT,
            check=True,
            capture_output=True,
        )
        self.assertTrue((self.out / "deck.html").is_file())

    @unittest.skipUnless(shutil.which("node"), "optional Node.js")
    def test_missing_playwright(self):
        for name in ("render-qa.cjs", "chromium.cjs", "check-layout.js"):
            shutil.copy(ROOT / "scripts" / name, self.out)
        self.missing(
            ["node", "--no-global-search-paths", self.out / "render-qa.cjs", "deck.html", self.out],
            "Playwright",
            "npm install --no-save playwright",
            "npx playwright install chromium",
        )
