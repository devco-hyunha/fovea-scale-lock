"""영역 로컬 bbox → 원본 역산 시험."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from fovea_scale_lock.region_grid import RegionBox
from fovea_scale_lock.geometry import (
    local_bbox_to_original,
    local_xy_to_original,
    round_px,
)


class TestGeometry(unittest.TestCase):
    """AC4: 역산 축별 오차 ≤ 1px."""

    def test_round_px_half_away_from_zero(self) -> None:
        """0.5는 0에서 멀어지는 쪽으로 반올림되는지 확인."""
        self.assertEqual(round_px(1.5), 2)
        self.assertEqual(round_px(2.5), 3)
        self.assertEqual(round_px(-1.5), -2)
        self.assertEqual(round_px(1.4), 1)
        self.assertEqual(round_px(1.6), 2)

    def test_local_xy_integer_exact(self) -> None:
        """정수 로컬 좌표는 오프셋만 가산되는지 확인."""
        region = RegionBox(y0=10, x0=20, y1=100, x1=120)
        ox, oy = local_xy_to_original(3.0, 5.0, region)
        self.assertEqual((ox, oy), (23, 15))

    def test_local_bbox_reverse_error_le_1px(self) -> None:
        """합성 bbox 역산이 축별 오차 ≤1px인지 확인."""
        region = RegionBox(y0=10, x0=20, y1=100, x1=120)
        local = (3.4, 5.6, 40.2, 50.8)
        true_f = (
            20 + 3.4,
            10 + 5.6,
            20 + 40.2,
            10 + 50.8,
        )
        with self.assertLogs("fovea_scale_lock.geometry", level="INFO") as cm:
            got = local_bbox_to_original(local, region)

        for g, t in zip(got, true_f, strict=True):
            self.assertLessEqual(abs(g - t), 1.0)

        # 라운딩 규칙과 일치하는 기대값
        self.assertEqual(got, (23, 16, 60, 61))

        joined = "\n".join(cm.output)
        self.assertIn("local_bbox=", joined)
        self.assertIn("orig=", joined)

    def test_bbox_order_rejected(self) -> None:
        """x0>x1 또는 y0>y1이면 거부되는지 확인."""
        region = RegionBox(y0=0, x0=0, y1=10, x1=10)
        with self.assertRaises(ValueError):
            local_bbox_to_original((5.0, 1.0, 2.0, 3.0), region)


if __name__ == "__main__":
    unittest.main()
