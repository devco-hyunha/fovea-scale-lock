"""ON: 관심점 우선 스캔 순서."""

from __future__ import annotations

from collections.abc import Sequence

from fovea_scale_lock import defaults
from fovea_scale_lock.interest_point import update_interest_point
from fovea_scale_lock.locale import scan as locale
from fovea_scale_lock.scan.common import (
    MODE_ON,
    ScanPlan,
    log_scan_order,
    origin_region,
    pick_nearest_origin,
)


def scan_order_on(
    origins: Sequence[tuple[int, int]],
    *,
    image_h: int,
    image_w: int,
    cell_h: int,
    cell_w: int,
    region_cell_rows: int = defaults.REGION_CELL_ROWS,
    region_cell_cols: int = defaults.REGION_CELL_COLS,
    detection_by_origin: dict[tuple[int, int], tuple[Sequence[tuple[float, float]], Sequence[float]]]
    | None = None,
) -> ScanPlan:
    """ON: 프레임 중앙 최근접 시작 후 관심점 최근접 미방문 순회."""
    if not origins:
        raise ValueError(locale.ERR_EMPTY_ORIGINS)
    if image_h < 1 or image_w < 1:
        raise ValueError(locale.ERR_IMAGE_SIZE_MIN.format(h=image_h, w=image_w))
    if cell_h < 1 or cell_w < 1:
        raise ValueError(locale.ERR_CELL_SIZE_MIN.format(h=cell_h, w=cell_w))
    if region_cell_rows < 1 or region_cell_cols < 1:
        raise ValueError(
            locale.ERR_REGION_CELLS_MIN.format(
                rows=region_cell_rows, cols=region_cell_cols
            )
        )

    raster_index = {origin: i for i, origin in enumerate(origins)}
    remaining = set(origins)
    frame_center = ((image_h - 1) * 0.5, (image_w - 1) * 0.5)
    detections = detection_by_origin or {}

    order: list[tuple[int, int]] = []
    interest = frame_center
    while remaining:
        chosen = pick_nearest_origin(
            remaining,
            interest,
            raster_index=raster_index,
            cell_h=cell_h,
            cell_w=cell_w,
            image_h=image_h,
            image_w=image_w,
            region_cell_rows=region_cell_rows,
            region_cell_cols=region_cell_cols,
        )
        remaining.remove(chosen)
        order.append(chosen)
        region = origin_region(
            chosen,
            cell_h,
            cell_w,
            image_h,
            image_w,
            region_cell_rows,
            region_cell_cols,
        )
        boxes: Sequence[tuple[float, float]] | None = None
        confs: Sequence[float] | None = None
        if chosen in detections:
            boxes, confs = detections[chosen]
        interest = update_interest_point(region, boxes, confs)

    log_scan_order(MODE_ON, order)
    return ScanPlan(mode=MODE_ON, scan_order=order)
