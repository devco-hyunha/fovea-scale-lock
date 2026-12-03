"""detect_p1 가벼운 모킹·스모크 시험."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

import numpy as np

_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from fovea_scale_lock.detect_p1 import Detection, load_model, run_detect


class _FakeBoxes:
    """Ultralytics boxes 흉내."""

    def __init__(self) -> None:
        self.xyxy = _Tensor([[10.0, 20.0, 30.0, 40.0], [5.0, 5.0, 15.0, 25.0]])
        self.conf = _Tensor([0.9, 0.4])
        self.cls = _Tensor([0.0, 1.0])

    def __len__(self) -> int:
        return 2


class _Tensor:
    """cpu().numpy()만 지원하는 가짜 텐서."""

    def __init__(self, data: list) -> None:
        self._data = np.asarray(data, dtype=np.float32)

    def cpu(self) -> "_Tensor":
        return self

    def numpy(self) -> np.ndarray:
        return self._data


class _FakeResult:
    """predict 결과 한 장 흉내."""

    def __init__(self) -> None:
        self.boxes = _FakeBoxes()


class TestDetectP1(unittest.TestCase):
    """P1 호출 래퍼 동작 시험."""

    def test_run_detect_parses_boxes(self) -> None:
        """모킹 모델 출력이 Detection 목록이 되는지 확인."""
        model = MagicMock()
        model.predict.return_value = [_FakeResult()]
        image = np.zeros((64, 64, 3), dtype=np.uint8)

        dets = run_detect(model, image, conf=0.25, device="cpu", model_name="yolov8n.pt")

        self.assertEqual(len(dets), 2)
        self.assertIsInstance(dets[0], Detection)
        self.assertEqual(dets[0].xyxy, (10.0, 20.0, 30.0, 40.0))
        self.assertAlmostEqual(dets[0].confidence, 0.9)
        self.assertEqual(dets[0].class_id, 0)
        self.assertEqual(dets[1].class_id, 1)
        model.predict.assert_called_once()
        kwargs = model.predict.call_args.kwargs
        self.assertEqual(kwargs["device"], "cpu")
        self.assertEqual(kwargs["conf"], 0.25)

    def test_run_detect_empty_boxes(self) -> None:
        """박스가 없으면 빈 목록을 반환하는지 확인."""
        model = MagicMock()
        empty = MagicMock()
        empty.boxes = None
        model.predict.return_value = [empty]
        image = np.zeros((32, 32, 3), dtype=np.uint8)

        dets = run_detect(model, image)
        self.assertEqual(dets, [])

    def test_device_must_be_cpu(self) -> None:
        """device가 cpu가 아니면 거절하는지 확인."""
        model = MagicMock()
        image = np.zeros((16, 16, 3), dtype=np.uint8)
        with self.assertRaises(ValueError):
            run_detect(model, image, device="cuda")

    def test_load_model_calls_yolo(self) -> None:
        """load_model이 Ultralytics YOLO를 호출하는지 확인."""
        fake_cls = MagicMock(return_value="model-obj")
        fake_mod = MagicMock(YOLO=fake_cls)
        with patch.dict("sys.modules", {"ultralytics": fake_mod}):
            model = load_model("yolov8n.pt", device="cpu")
        fake_cls.assert_called_once_with("yolov8n.pt")
        self.assertEqual(model, "model-obj")

    def test_center_yx(self) -> None:
        """Detection 중심 좌표 계산 확인."""
        det = Detection(x0=0, y0=0, x1=10, y1=20, confidence=0.5, class_id=0)
        self.assertEqual(det.center_yx, (10.0, 5.0))


if __name__ == "__main__":
    unittest.main()
