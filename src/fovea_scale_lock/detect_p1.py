"""Ultralytics nano(P1) 미수정 호출."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import Any

import numpy as np

from fovea_scale_lock import defaults
from fovea_scale_lock.locale import detect_p1 as locale

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class Detection:
    """탐지 박스 하나(원본 이미지 좌표 xyxy)."""

    x0: float
    y0: float
    x1: float
    y1: float
    confidence: float
    class_id: int

    @property
    def center_yx(self) -> tuple[float, float]:
        """박스 중심 (y, x)."""
        return (self.y0 + self.y1) * 0.5, (self.x0 + self.x1) * 0.5

    @property
    def xyxy(self) -> tuple[float, float, float, float]:
        """(x0, y0, x1, y1) 튜플."""
        return self.x0, self.y0, self.x1, self.y1


def _validate_image(image: np.ndarray) -> None:
    """탐지 입력 이미지 형태 검사."""
    if image.size == 0:
        raise ValueError(locale.ERR_IMAGE_EMPTY)
    if image.ndim not in (2, 3):
        raise ValueError(locale.ERR_IMAGE_NDIM.format(ndim=image.ndim))


def _validate_conf(conf: float) -> None:
    """신뢰도 임계 범위 검사."""
    if conf < 0.0 or conf > 1.0:
        raise ValueError(locale.ERR_CONF_RANGE.format(conf=conf))


def _validate_device(device: str) -> None:
    """v1은 cpu만 허용."""
    if device != "cpu":
        raise ValueError(locale.ERR_DEVICE_CPU_ONLY.format(device=device))


def load_model(
    model_name: str = defaults.MODEL_NAME,
    device: str = defaults.DEVICE,
) -> Any:
    """Ultralytics YOLO 가중치 로드(설치 트리 수정 없음)."""
    _validate_device(device)
    if not model_name:
        raise ValueError(locale.ERR_MODEL_NAME_EMPTY)
    # ultralytics는 패키지 API만 호출(소스 미수정)
    from ultralytics import YOLO

    model = YOLO(model_name)
    return model


def run_detect(
    model: Any,
    image: np.ndarray,
    *,
    conf: float = defaults.CONF,
    device: str = defaults.DEVICE,
    model_name: str = defaults.MODEL_NAME,
) -> list[Detection]:
    """이미지를 P1 nano로 탐지해 Detection 목록 반환."""
    _validate_image(image)
    _validate_conf(conf)
    _validate_device(device)

    results = model.predict(
        source=image,
        conf=conf,
        device=device,
        verbose=False,
    )
    detections: list[Detection] = []
    if not results:
        logger.info(locale.LOG_DETECT, model_name, device, conf, 0)
        return detections

    first = results[0]
    boxes = getattr(first, "boxes", None)
    if boxes is None or len(boxes) == 0:
        logger.info(locale.LOG_DETECT, model_name, device, conf, 0)
        return detections

    xyxy = boxes.xyxy.cpu().numpy()
    confs = boxes.conf.cpu().numpy()
    clss = boxes.cls.cpu().numpy()
    for i in range(len(xyxy)):
        x0, y0, x1, y1 = (float(v) for v in xyxy[i])
        detections.append(
            Detection(
                x0=x0,
                y0=y0,
                x1=x1,
                y1=y1,
                confidence=float(confs[i]),
                class_id=int(clss[i]),
            )
        )

    logger.info(locale.LOG_DETECT, model_name, device, conf, len(detections))
    return detections
