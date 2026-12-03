"""저장소·문서 골격 스모크."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


class TestRepoSmoke(unittest.TestCase):
    def test_product_doc_exists(self) -> None:
        self.assertTrue((ROOT / "docs" / "product" / "main.md").is_file())

    def test_package_import(self) -> None:
        import fovea_scale_lock  # noqa: F401


if __name__ == "__main__":
    unittest.main()
