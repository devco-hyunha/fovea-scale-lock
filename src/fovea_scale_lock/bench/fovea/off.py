"""Fovea OFF 경로: 고정 래스터 순 방문·탐지."""

from __future__ import annotations

from typing import Any

import numpy as np

from fovea_scale_lock.bench.visit import visit_region
from fovea_scale_lock.detect_p1 import Detection
from fovea_scale_lock.region_grid import region_box_from_origin
from fovea_scale_lock.scan.off import scan_order_off


def run_fovea_off(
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
    """OFF: 고정 래스터 순으로 방문·탐지."""
    h, w = image.shape[:2]
    plan = scan_order_off(origins)
    collected: list[Detection] = []
    for origin_row, origin_col in plan.scan_order:
        region = region_box_from_origin(
            origin_row,
            origin_col,
            cell_h,
            cell_w,
            h,
            w,
            region_cell_rows=region_cell_rows,
            region_cell_cols=region_cell_cols,
        )
        collected.extend(
            visit_region(
                model,
                image,
                region,
                conf=conf,
                device=device,
                model_name=model_name,
                sharp_radius_ratio=sharp_radius_ratio,
                blur_sigma=blur_sigma,
            )
        )
    return collected, plan.scan_order
