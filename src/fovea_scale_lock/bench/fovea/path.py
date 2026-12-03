"""Fovea 경로 진입: OFF/ON 분기·NMS·지표."""

from __future__ import annotations

from typing import Any

import numpy as np

from fovea_scale_lock import defaults
from fovea_scale_lock.bench.fovea.off import run_fovea_off
from fovea_scale_lock.bench.fovea.on import run_fovea_on
from fovea_scale_lock.bench.visit import origins_and_cells
from fovea_scale_lock.locale import bench as locale
from fovea_scale_lock.nms import nms_detections
from fovea_scale_lock.path_metrics import (
    PathMetrics,
    log_path_metrics,
    metrics_from_detections,
)


def run_fovea_path(
    model: Any,
    image: np.ndarray,
    *,
    priority_scan: bool,
    conf: float = defaults.CONF,
    device: str = defaults.DEVICE,
    model_name: str = defaults.MODEL_NAME,
    grid_rows: int = defaults.GRID_ROWS,
    grid_cols: int = defaults.GRID_COLS,
    region_cell_rows: int = defaults.REGION_CELL_ROWS,
    region_cell_cols: int = defaults.REGION_CELL_COLS,
    stride_cells: int = defaults.STRIDE_CELLS,
    sharp_radius_ratio: float = defaults.SHARP_RADIUS_RATIO,
    blur_sigma: float = defaults.BLUR_SIGMA,
) -> PathMetrics:
    """Fovea 영역 스캔 후 영역 귀속 탐지를 모아 NMS."""
    origins, cell_h, cell_w = origins_and_cells(
        image,
        grid_rows=grid_rows,
        grid_cols=grid_cols,
        region_cell_rows=region_cell_rows,
        region_cell_cols=region_cell_cols,
        stride_cells=stride_cells,
    )
    common = dict(
        conf=conf,
        device=device,
        model_name=model_name,
        region_cell_rows=region_cell_rows,
        region_cell_cols=region_cell_cols,
        sharp_radius_ratio=sharp_radius_ratio,
        blur_sigma=blur_sigma,
    )
    if priority_scan:
        collected, scan_order = run_fovea_on(
            model, image, origins, cell_h, cell_w, **common
        )
        path_name = locale.PATH_FOVEA_ON
    else:
        collected, scan_order = run_fovea_off(
            model, image, origins, cell_h, cell_w, **common
        )
        path_name = locale.PATH_FOVEA_OFF

    merged = nms_detections(collected)
    metrics = metrics_from_detections(path_name, merged, scan_order=scan_order)
    log_path_metrics(metrics)
    return metrics
