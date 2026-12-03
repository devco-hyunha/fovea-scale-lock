"""경로 지표 작성 시험."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from fovea_scale_lock.locale import bench as locale
from fovea_scale_lock.path_metrics import metrics_from_detections


class TestPathMetrics(unittest.TestCase):
    """탐지 목록 → 지표 변환."""

    def test_metrics_gt_none_and_empty_mean(self) -> None:
        """탐지 0건이면 GT 없음·평균신뢰도 없음인지 확인."""
        m = metrics_from_detections(locale.PATH_UNIFORM, [])
        self.assertEqual(m.count, 0)
        self.assertIsNone(m.mean_confidence)
        self.assertEqual(m.gt_note, locale.GT_NONE)


if __name__ == "__main__":
    unittest.main()
