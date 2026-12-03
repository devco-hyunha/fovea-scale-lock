"""스캔 관심점 계산·갱신."""

from __future__ import annotations

from collections.abc import Sequence

from fovea_scale_lock.locale import interest_point as locale
from fovea_scale_lock.region_grid import RegionBox


def region_center_yx(region: RegionBox) -> tuple[float, float]:
    """영역 선명 마스크 중심(픽셀 y, x) 반환."""
    cy = region.y0 + (region.height - 1) * 0.5
    cx = region.x0 + (region.width - 1) * 0.5
    return cy, cx


def interest_from_detections(
    box_centers_yx: Sequence[tuple[float, float]],
    confidences: Sequence[float],
    fallback_yx: tuple[float, float],
) -> tuple[float, float]:
    """탐지 박스 중심의 신뢰도 가중 평균으로 관심점 계산."""
    if len(box_centers_yx) != len(confidences):
        raise ValueError(
            locale.ERR_DETECTION_LEN.format(
                n_boxes=len(box_centers_yx),
                n_conf=len(confidences),
            )
        )
    if not box_centers_yx:
        return fallback_yx

    weight_sum = 0.0
    y_acc = 0.0
    x_acc = 0.0
    for (cy, cx), conf in zip(box_centers_yx, confidences):
        if conf < 0:
            raise ValueError(locale.ERR_CONF_NEGATIVE.format(conf=conf))
        weight_sum += conf
        y_acc += cy * conf
        x_acc += cx * conf
    if weight_sum <= 0:
        return fallback_yx
    return y_acc / weight_sum, x_acc / weight_sum


def update_interest_point(
    region: RegionBox,
    box_centers_yx: Sequence[tuple[float, float]] | None = None,
    confidences: Sequence[float] | None = None,
) -> tuple[float, float]:
    """방문 영역 기준 관심점 갱신(박스 없으면 마스크 중심)."""
    mask_yx = region_center_yx(region)
    if not box_centers_yx:
        return mask_yx
    confs = confidences if confidences is not None else ()
    return interest_from_detections(box_centers_yx, confs, mask_yx)
