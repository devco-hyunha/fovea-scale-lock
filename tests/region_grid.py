"""그리드·영역 박스 계산 시험."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from fovea_scale_lock import defaults
from fovea_scale_lock.region_grid import (
    cell_size,
    list_region_origins,
    region_box_from_origin,
)


def _checker_image(h: int = 256, w: int = 256):
    """격자 패턴용 크기만 쓰는 더미 크기."""
    return h, w


class TestRegionGrid(unittest.TestCase):
    """그리드·영역 박스 유효성."""

    def test_cell_and_region_shapes(self) -> None:
        """그리드·영역 박스가 기본 설정으로 유효한지 확인."""
        h, w = _checker_image()
        cell_h, cell_w = cell_size(h, w)
        self.assertEqual(cell_h, h // defaults.GRID_ROWS)
        self.assertEqual(cell_w, w // defaults.GRID_COLS)

        origins = list_region_origins()
        self.assertGreater(len(origins), 0)
        box = region_box_from_origin(
            origins[0][0],
            origins[0][1],
            cell_h,
            cell_w,
            h,
            w,
        )
        self.assertEqual(box.height, defaults.REGION_CELL_ROWS * cell_h)
        self.assertEqual(box.width, defaults.REGION_CELL_COLS * cell_w)


if __name__ == "__main__":
    unittest.main()
