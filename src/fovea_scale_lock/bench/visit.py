"""영역 한 번 방문(Fovea·탐지·귀속)."""

from __future__ import annotations

from typing import Any

import numpy as np

from fovea_scale_lock.detect_p1 import Detection, run_detect
from fovea_scale_lock.fovea_region import apply_fovea_region
from fovea_scale_lock.locale import bench as locale
from fovea_scale_lock.region_grid import (
    RegionBox,
    cell_size,
    list_region_origins,
)


def center_in_region(det: Detection, region: RegionBox) -> bool:
    """박스 중심이 영역 안인지 확인."""
    cy, cx = det.center_yx
    return region.y0 <= cy < region.y1 and region.x0 <= cx < region.x1


def origins_and_cells(
    image: np.ndarray,
    *,
    grid_rows: int,
    grid_cols: int,
    region_cell_rows: int,
    region_cell_cols: int,
    stride_cells: int,
) -> tuple[list[tuple[int, int]], int, int]:
    """영역 시작 칸과 칸 크기 계산."""
    h, w = image.shape[:2]
    cell_h, cell_w = cell_size(h, w, grid_rows, grid_cols)
    origins = list_region_origins(
        grid_rows=grid_rows,
        grid_cols=grid_cols,
        region_cell_rows=region_cell_rows,
        region_cell_cols=region_cell_cols,
        stride_cells=stride_cells,
    )
    if not origins:
        raise ValueError(locale.ERR_EMPTY_ORIGINS)
    return origins, cell_h, cell_w


def visit_region(
    model: Any,
    image: np.ndarray,
    region: RegionBox,
    *,
    conf: float,
    device: str,
    model_name: str,
    sharp_radius_ratio: float,
    blur_sigma: float,
) -> list[Detection]:
    """한 영역에 Fovea 적용 후 영역 귀속 탐지 반환."""
    foveated = apply_fovea_region(
        image,
        region,
        sharp_radius_ratio=sharp_radius_ratio,
        blur_sigma=blur_sigma,
    )
    dets = run_detect(
        model,
        foveated.image,
        conf=conf,
        device=device,
        model_name=model_name,
    )
    return [det for det in dets if center_in_region(det, region)]
