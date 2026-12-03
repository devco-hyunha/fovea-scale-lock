"""ON 관심점 우선 스캔 순서 시험."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

_SRC = Path(__file__).resolve().parents[2] / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from fovea_scale_lock.region_grid import cell_size, list_region_origins
from fovea_scale_lock.scan.common import MODE_OFF, MODE_ON
from fovea_scale_lock.scan.off import scan_order_off
from fovea_scale_lock.scan.on import scan_order_on


class TestScanOrderOn(unittest.TestCase):
    """AC3: ON/OFF 순서 차이·동률 래스터 인덱스."""

    def test_on_and_off_orders_differ(self) -> None:
        """동일 입력에서 ON·OFF scan_order가 서로 다른지 확인."""
        image_h, image_w = 256, 256
        cell_h, cell_w = cell_size(image_h, image_w)
        origins = list_region_origins()

        with self.assertLogs("fovea_scale_lock.scan.common", level="INFO") as cm:
            off = scan_order_off(origins)
            on = scan_order_on(
                origins,
                image_h=image_h,
                image_w=image_w,
                cell_h=cell_h,
                cell_w=cell_w,
            )

        self.assertEqual(off.mode, MODE_OFF)
        self.assertEqual(on.mode, MODE_ON)
        self.assertEqual(len(off.scan_order), len(on.scan_order))
        self.assertEqual(set(off.scan_order), set(on.scan_order))
        self.assertNotEqual(off.scan_order, on.scan_order)

        # ON은 프레임 중앙 최근접으로 시작(래스터 첫 칸과 다름)
        self.assertNotEqual(on.scan_order[0], off.scan_order[0])

        joined = "\n".join(cm.output)
        self.assertIn("scan_order mode=off", joined)
        self.assertIn("scan_order mode=on", joined)

    def test_on_tie_breaks_by_raster_index(self) -> None:
        """동률이면 래스터 인덱스가 작은 쪽을 고르는지 확인."""
        # 2개 영역만: 프레임 중앙에서 대칭이면 인덱스 0 우선
        origins = [(0, 0), (0, 2)]
        image_h, image_w = 64, 64
        cell_h, cell_w = 16, 16
        on = scan_order_on(
            origins,
            image_h=image_h,
            image_w=image_w,
            cell_h=cell_h,
            cell_w=cell_w,
            region_cell_rows=2,
            region_cell_cols=2,
        )
        self.assertEqual(set(on.scan_order), set(origins))
        self.assertEqual(len(on.scan_order), 2)
        self.assertEqual(on.scan_order[0], (0, 0))


if __name__ == "__main__":
    unittest.main()
