"""스캔 관심점 계산 시험."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from fovea_scale_lock.interest_point import (
    interest_from_detections,
    update_interest_point,
)
from fovea_scale_lock.region_grid import RegionBox


class TestInterestPoint(unittest.TestCase):
    """관심점 가중·폴백."""

    def test_interest_from_detections_weighted(self) -> None:
        """탐지 박스가 있으면 신뢰도 가중 관심점으로 갱신되는지 확인."""
        fallback = (10.0, 10.0)
        point = interest_from_detections(
            [(0.0, 0.0), (100.0, 100.0)],
            [1.0, 3.0],
            fallback,
        )
        self.assertAlmostEqual(point[0], 75.0)
        self.assertAlmostEqual(point[1], 75.0)

        empty = interest_from_detections([], [], fallback)
        self.assertEqual(empty, fallback)

        region = RegionBox(0, 0, 11, 11)
        mask_only = update_interest_point(region)
        self.assertEqual(mask_only, (5.0, 5.0))


if __name__ == "__main__":
    unittest.main()
