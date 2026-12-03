"""NMS 중복 제거 시험."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from fovea_scale_lock.detect_p1 import Detection
from fovea_scale_lock.nms import nms_detections


class TestNms(unittest.TestCase):
    """겹친 박스 NMS."""

    def test_nms_keeps_higher_confidence(self) -> None:
        """겹친 박스에서 높은 신뢰도만 남는지 확인."""
        a = Detection(0, 0, 10, 10, 0.9, 0)
        b = Detection(1, 1, 11, 11, 0.5, 0)
        kept = nms_detections([a, b], iou_thresh=0.3)
        self.assertEqual(len(kept), 1)
        self.assertAlmostEqual(kept[0].confidence, 0.9)


if __name__ == "__main__":
    unittest.main()
