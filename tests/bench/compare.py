"""3경로 비교 표·예시 이미지 시험(모킹)."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock

_SRC = Path(__file__).resolve().parents[2] / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from fovea_scale_lock.bench.compare import compare_three_paths
from fovea_scale_lock.bench.image_io import make_synthetic_image
from fovea_scale_lock.locale import bench as locale


class _FakeBoxes:
    """박스가 비어 있는 결과."""

    def __len__(self) -> int:
        return 0


class _FakeResult:
    """빈 탐지 결과."""

    def __init__(self) -> None:
        self.boxes = _FakeBoxes()


class TestBenchCompare(unittest.TestCase):
    """AC5: 표·GT 없음·3경로 지표."""

    def test_compare_three_paths_writes_table(self) -> None:
        """모킹 모델로 비교 표와 예시 이미지가 생기는지 확인."""
        model = MagicMock()
        model.predict.return_value = [_FakeResult()]
        image = make_synthetic_image(64, 64)

        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "out"
            result = compare_three_paths(
                image,
                out_dir,
                model=model,
                model_name="yolov8n.pt",
                device="cpu",
                grid_rows=4,
                grid_cols=4,
                region_cell_rows=2,
                region_cell_cols=2,
                stride_cells=2,
            )
            self.assertTrue(result.table_path.is_file())
            text = result.table_path.read_text(encoding="utf-8")
            self.assertIn(locale.PATH_UNIFORM, text)
            self.assertIn(locale.PATH_FOVEA_OFF, text)
            self.assertIn(locale.PATH_FOVEA_ON, text)
            self.assertIn(locale.GT_NONE, text)
            self.assertEqual(len(result.metrics), 3)
            self.assertEqual(len(result.example_paths), 3)
            for path in result.example_paths.values():
                self.assertTrue(path.is_file())
            self.assertIn("scan_order", text)


if __name__ == "__main__":
    unittest.main()
