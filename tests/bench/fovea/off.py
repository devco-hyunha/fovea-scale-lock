"""Fovea OFF 경로 고정 래스터 방문 시험(모킹)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock

import numpy as np

_SRC = Path(__file__).resolve().parents[3] / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from fovea_scale_lock.bench.fovea.off import run_fovea_off
from fovea_scale_lock.bench.image_io import make_synthetic_image
from fovea_scale_lock.region_grid import cell_size, list_region_origins
from fovea_scale_lock.scan.off import scan_order_off


class _FakeBoxes:
    """박스가 비어 있는 결과."""

    def __len__(self) -> int:
        return 0


class _FakeResult:
    """빈 탐지 결과."""

    def __init__(self) -> None:
        self.boxes = _FakeBoxes()


class _Tensor:
    """cpu().numpy()만 지원하는 가짜 텐서."""

    def __init__(self, data: list) -> None:
        self._data = np.asarray(data, dtype=np.float32)

    def cpu(self) -> "_Tensor":
        return self

    def numpy(self) -> np.ndarray:
        return self._data


class _BoxesWithOne:
    """박스 하나."""

    def __init__(self, xyxy: list[float], conf: float) -> None:
        self.xyxy = _Tensor([xyxy])
        self.conf = _Tensor([conf])
        self.cls = _Tensor([0.0])

    def __len__(self) -> int:
        return 1


class _ResultWithOne:
    """탐지 하나."""

    def __init__(self, xyxy: list[float], conf: float) -> None:
        self.boxes = _BoxesWithOne(xyxy, conf)


class TestBenchFoveaOff(unittest.TestCase):
    """OFF가 탐지와 무관하게 고정 래스터로 방문하는지 확인."""

    def test_off_keeps_fixed_raster_despite_detections(self) -> None:
        """OFF가 방문 탐지와 무관하게 고정 래스터 순·탐지 수집을 지키는지 확인."""
        image = make_synthetic_image(64, 64)
        h, w = image.shape[:2]
        # 첫 칸(0,0) 아래쪽 박스(ON이면 관심점이 바뀌는 입력)
        first_box = [12.0, 24.0, 20.0, 32.0]
        call_count = {"n": 0}

        def _predict(*_args, **_kwargs):
            call_count["n"] += 1
            if call_count["n"] == 1:
                return [_ResultWithOne(first_box, 0.9)]
            return [_FakeResult()]

        model = MagicMock()
        model.predict.side_effect = _predict

        cell_h, cell_w = cell_size(h, w, 4, 4)
        origins = list_region_origins(
            grid_rows=4,
            grid_cols=4,
            region_cell_rows=2,
            region_cell_cols=2,
            stride_cells=2,
        )
        planned = scan_order_off(origins)
        collected, scan_order = run_fovea_off(
            model,
            image,
            origins,
            cell_h,
            cell_w,
            conf=0.25,
            device="cpu",
            model_name="yolov8n.pt",
            region_cell_rows=2,
            region_cell_cols=2,
            sharp_radius_ratio=0.35,
            blur_sigma=5.0,
        )
        self.assertEqual(scan_order, planned.scan_order)
        self.assertEqual(scan_order, list(origins))
        self.assertEqual(call_count["n"], len(origins))
        self.assertEqual(len(collected), 1)
        self.assertAlmostEqual(collected[0].confidence, 0.9)


if __name__ == "__main__":
    unittest.main()
