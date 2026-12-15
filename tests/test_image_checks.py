"""Regression tests for strict preparation thresholds."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
CHECK = ROOT / "plugins/temu-kr-listing-skill/skills/temu-kr-listing-skill/scripts/check_images.py"
spec = importlib.util.spec_from_file_location("check_images", CHECK)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class ImageChecks(unittest.TestCase):
    def test_thresholds(self):
        cases = [
            ("non-apparel", (800, 800), False),
            ("non-apparel", (801, 801), True),
            ("non-apparel", (1200, 1300), False),
            ("apparel", (1500, 2000), True),
            ("apparel", (1340, 1785), False),
            ("apparel", (1500, 2001), False),
            ("detail", (480, 1440), False),
            ("detail", (1200, 3600), True),
            ("detail", (1200, 3601), False),
            ("detail", (600, 99), False),
        ]
        with tempfile.TemporaryDirectory() as td:
            for kind, size, expected in cases:
                with self.subTest(kind=kind, size=size):
                    p = Path(td) / "sample.png"
                    Image.new("RGB", size, "white").save(p)
                    self.assertEqual(module.inspect(p, kind)["technical_pass"], expected)
    def test_missing(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertFalse(module.inspect(Path(td) / "missing.png", "detail")["technical_pass"])
    def test_file_limit(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "large.png"
            Image.new("RGB", (801, 801), "white").save(p)
            with p.open("ab") as f:
                f.write(b"0" * (3_000_001 - p.stat().st_size))
            self.assertFalse(module.inspect(p, "non-apparel")["technical_pass"])

if __name__ == "__main__":
    unittest.main()
