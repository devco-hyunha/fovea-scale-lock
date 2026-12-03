"""Fovea ON 경로: 방문마다 관심점 갱신."""

from __future__ import annotations

from typing import Any

import numpy as np

from fovea_scale_lock.bench.visit import visit_region
from fovea_scale_lock.detect_p1 import Detection
from fovea_scale_lock.interest_point import update_interest_point
from fovea_scale_lock.region_grid import region_box_from_origin
from fovea_scale_lock.scan.common import MODE_ON, log_scan_order, pick_nearest_origin


def run_fovea_on(
    model: Any,
    image: np.ndarray,
    origins: list[tuple[int, int]],
    cell_h: int,
    cell_w: int,
    *,
    conf: float,
    device: str,
    model_name: str,
    region_cell_rows: int,
    region_cell_cols: int,
    sharp_radius_ratio: float,
    blur_sigma: float,
) -> tuple[list[Detection], list[tuple[int, int]]]:
    """ON: 방문마다 탐지 후 관심점 갱신으로 다음 칸 선택."""
    h, w = image.shape[:2]
    remaining = set(origins)
    raster_index = {origin: i for i, origin in enumerate(origins)}
    interest = ((h - 1) * 0.5, (w - 1) * 0.5)
    scan_order: list[tuple[int, int]] = []
    collected: list[Detection] = []

    while remaining:
        chosen = pick_nearest_origin(
            remaining,
            interest,
            raster_index=raster_index,
            cell_h=cell_h,
            cell_w=cell_w,
            image_h=h,
            image_w=w,
            region_cell_rows=region_cell_rows,
            region_cell_cols=region_cell_cols,
        )
        remaining.remove(chosen)
        scan_order.append(chosen)
        region = region_box_from_origin(
            chosen[0],
            chosen[1],
            cell_h,
            cell_w,
            h,
            w,
            region_cell_rows=region_cell_rows,
            region_cell_cols=region_cell_cols,
        )
        region_dets = visit_region(
            model,
            image,
            region,
            conf=conf,
            device=device,
            model_name=model_name,
            sharp_radius_ratio=sharp_radius_ratio,
            blur_sigma=blur_sigma,
        )
        collected.extend(region_dets)
        boxes = [d.center_yx for d in region_dets]
        confs = [d.confidence for d in region_dets]
        interest = update_interest_point(region, boxes, confs)

    log_scan_order(MODE_ON, scan_order)
    return collected, scan_order
