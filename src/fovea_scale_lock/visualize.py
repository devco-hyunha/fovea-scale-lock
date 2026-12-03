"""Fovea 영역 디버그 오버레이 그리기."""

from __future__ import annotations

import cv2
import numpy as np

from fovea_scale_lock.fovea_region import FoveaResult
from fovea_scale_lock.locale import visualize as locale
from fovea_scale_lock.region_grid import RegionBox


def draw_region_outline(
    image: np.ndarray,
    region: RegionBox,
    color: tuple[int, int, int] = (0, 255, 0),
    thickness: int = 2,
) -> np.ndarray:
    """영역 사각형 테두리 그리기."""
    out = image.copy()
    cv2.rectangle(
        out,
        (region.x0, region.y0),
        (region.x1 - 1, region.y1 - 1),
        color,
        thickness,
    )
    return out


def draw_sharp_circle(
    image: np.ndarray,
    center_yx: tuple[float, float],
    radius_px: float,
    color: tuple[int, int, int] = (0, 255, 255),
    thickness: int = 2,
) -> np.ndarray:
    """선명 원 경계 그리기."""
    out = image.copy()
    cy, cx = int(round(center_yx[0])), int(round(center_yx[1]))
    r = max(1, int(round(radius_px)))
    cv2.circle(out, (cx, cy), r, color, thickness)
    return out


def draw_fovea_debug(
    result: FoveaResult,
    *,
    annotate_ratio: bool = True,
) -> np.ndarray:
    """선명 원·영역·비율 문구를 올린 디버그 이미지 반환."""
    base = result.image
    if base.ndim == 2:
        canvas = cv2.cvtColor(base, cv2.COLOR_GRAY2BGR)
    else:
        canvas = base.copy()

    canvas = draw_region_outline(canvas, result.region)
    canvas = draw_sharp_circle(
        canvas,
        result.center_yx,
        result.sharp_radius_px,
    )

    if annotate_ratio:
        label = locale.LABEL_SHARP_RADIUS_RATIO.format(
            ratio=result.sharp_radius_ratio
        )
        org = (result.region.x0 + 4, max(16, result.region.y0 + 18))
        cv2.putText(
            canvas,
            label,
            org,
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 255),
            1,
            cv2.LINE_AA,
        )
    return canvas
