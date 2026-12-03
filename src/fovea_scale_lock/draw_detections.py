"""탐지 박스 그리기."""

from __future__ import annotations

import numpy as np
import cv2

from fovea_scale_lock.detect_p1 import Detection


def draw_detections(
    image: np.ndarray,
    detections: list[Detection],
    color: tuple[int, int, int] = (0, 255, 0),
) -> np.ndarray:
    """탐지 박스를 그린 예시 이미지 반환."""
    if image.ndim == 2:
        canvas = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
    else:
        canvas = image.copy()
    for det in detections:
        p0 = (int(round(det.x0)), int(round(det.y0)))
        p1 = (int(round(det.x1)), int(round(det.y1)))
        cv2.rectangle(canvas, p0, p1, color, 2)
        label = f"{det.confidence:.2f}"
        cv2.putText(
            canvas,
            label,
            (p0[0], max(0, p0[1] - 4)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.4,
            color,
            1,
            cv2.LINE_AA,
        )
    return canvas
