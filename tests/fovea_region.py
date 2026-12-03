"""Fovea 영역 합성 시험."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

import cv2
import numpy as np

_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from fovea_scale_lock import defaults
from fovea_scale_lock.fovea_region import apply_fovea_region, sharp_radius_px
from fovea_scale_lock.region_grid import cell_size, region_box_from_origin


def _checker_image(h: int = 256, w: int = 256) -> np.ndarray:
    """선명도 비교용 격자 패턴 이미지 생성."""
    yy, xx = np.mgrid[:h, :w]
    tile = ((yy // 8) + (xx // 8)) % 2
    return (tile * 255).astype(np.uint8)


def _laplacian_var(gray: np.ndarray) -> float:
    """라플라시안 분산으로 선명도 측정."""
    return float(cv2.Laplacian(gray, cv2.CV_64F).var())


class TestFoveaRegion(unittest.TestCase):
    """영역 Fovea 합성 AC1 관련 단언."""

    def test_apply_fovea_preserves_shape_and_logs_ratio(self) -> None:
        """합성 결과 shape 유지와 sharp_radius_ratio 로그 확인."""
        img = _checker_image()
        h, w = img.shape[:2]
        cell_h, cell_w = cell_size(h, w)
        mid_r = (defaults.GRID_ROWS - defaults.REGION_CELL_ROWS) // 2
        mid_c = (defaults.GRID_COLS - defaults.REGION_CELL_COLS) // 2
        region = region_box_from_origin(mid_r, mid_c, cell_h, cell_w, h, w)

        with self.assertLogs("fovea_scale_lock.fovea_region", level="INFO") as cm:
            result = apply_fovea_region(img, region)

        self.assertEqual(result.image.shape, img.shape)
        self.assertEqual(result.sharp_radius_ratio, defaults.SHARP_RADIUS_RATIO)
        expected_r = sharp_radius_px(
            region.height, region.width, defaults.SHARP_RADIUS_RATIO
        )
        self.assertAlmostEqual(result.sharp_radius_px, expected_r)
        joined = "\n".join(cm.output)
        self.assertIn("sharp_radius_ratio=", joined)
        self.assertIn(str(defaults.SHARP_RADIUS_RATIO), joined)

    def test_center_sharper_than_edge(self) -> None:
        """영역 중심 선명도가 외곽보다 큼을 확인."""
        img = _checker_image(320, 320)
        h, w = img.shape[:2]
        cell_h, cell_w = cell_size(h, w)
        mid_r = (defaults.GRID_ROWS - defaults.REGION_CELL_ROWS) // 2
        mid_c = (defaults.GRID_COLS - defaults.REGION_CELL_COLS) // 2
        region = region_box_from_origin(mid_r, mid_c, cell_h, cell_w, h, w)
        result = apply_fovea_region(img, region)

        crop = result.image[region.y0 : region.y1, region.x0 : region.x1]
        cy = crop.shape[0] // 2
        cx = crop.shape[1] // 2
        r = int(result.sharp_radius_px * 0.4)
        center_patch = crop[cy - r : cy + r, cx - r : cx + r]
        # 모서리 쪽 작은 패치
        edge_patch = crop[2:18, 2:18]

        center_s = _laplacian_var(center_patch)
        edge_s = _laplacian_var(edge_patch)
        self.assertGreater(
            center_s,
            edge_s,
            msg=f"center_var={center_s} edge_var={edge_s}",
        )


if __name__ == "__main__":
    unittest.main()
