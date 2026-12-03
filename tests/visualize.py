"""Fovea 디버그 오버레이 시험."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

import numpy as np

_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from fovea_scale_lock import defaults
from fovea_scale_lock.fovea_region import apply_fovea_region
from fovea_scale_lock.region_grid import cell_size, region_box_from_origin
from fovea_scale_lock.visualize import draw_fovea_debug


def _checker_image(h: int = 256, w: int = 256) -> np.ndarray:
    """선명도 비교용 격자 패턴 이미지 생성."""
    yy, xx = np.mgrid[:h, :w]
    tile = ((yy // 8) + (xx // 8)) % 2
    return (tile * 255).astype(np.uint8)


class TestVisualize(unittest.TestCase):
    """draw_fovea_debug 출력 형상 단언."""

    def test_draw_fovea_debug_shape(self) -> None:
        """디버그 오버레이가 원본과 같은 높·너비·3채널인지 확인."""
        img = _checker_image()
        h, w = img.shape[:2]
        cell_h, cell_w = cell_size(h, w)
        mid_r = (defaults.GRID_ROWS - defaults.REGION_CELL_ROWS) // 2
        mid_c = (defaults.GRID_COLS - defaults.REGION_CELL_COLS) // 2
        region = region_box_from_origin(mid_r, mid_c, cell_h, cell_w, h, w)
        result = apply_fovea_region(img, region)
        debug = draw_fovea_debug(result)
        self.assertEqual(debug.shape[:2], img.shape[:2])
        self.assertEqual(debug.shape[2], 3)


if __name__ == "__main__":
    unittest.main()
