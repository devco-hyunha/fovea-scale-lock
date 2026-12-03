"""OFF 래스터 스캔 순서 시험."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

_SRC = Path(__file__).resolve().parents[2] / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from fovea_scale_lock.region_grid import list_region_origins
from fovea_scale_lock.scan.common import MODE_OFF
from fovea_scale_lock.scan.off import scan_order_off


class TestScanOrderOff(unittest.TestCase):
    """AC2: OFF 래스터 순서·로그."""

    def test_off_scan_order_is_raster_and_logged(self) -> None:
        """OFF scan_order가 래스터이며 로그에 남는지 확인."""
        origins = list_region_origins()
        with self.assertLogs("fovea_scale_lock.scan.common", level="INFO") as cm:
            plan = scan_order_off(origins)

        self.assertEqual(plan.mode, MODE_OFF)
        self.assertEqual(plan.scan_order, list(origins))
        joined = "\n".join(cm.output)
        self.assertIn("scan_order mode=off", joined)
        self.assertIn(f"n={len(origins)}", joined)


if __name__ == "__main__":
    unittest.main()
