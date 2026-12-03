"""스캔 공통: 타입·모드·최근접 선택·순서 로그."""

from __future__ import annotations

import logging
import math
from collections.abc import Sequence
from dataclasses import dataclass

from fovea_scale_lock.interest_point import region_center_yx
from fovea_scale_lock.locale import scan as locale
from fovea_scale_lock.region_grid import RegionBox, region_box_from_origin

logger = logging.getLogger(__name__)

MODE_OFF = "off"
MODE_ON = "on"


@dataclass(frozen=True)
class ScanPlan:
    """스캔 모드와 방문 순서."""

    mode: str
    scan_order: list[tuple[int, int]]


def origin_region(
    origin: tuple[int, int],
    cell_h: int,
    cell_w: int,
    image_h: int,
    image_w: int,
    region_cell_rows: int,
    region_cell_cols: int,
) -> RegionBox:
    """시작 칸으로 영역 박스 계산."""
    return region_box_from_origin(
        origin[0],
        origin[1],
        cell_h,
        cell_w,
        image_h,
        image_w,
        region_cell_rows=region_cell_rows,
        region_cell_cols=region_cell_cols,
    )


def dist2(a: tuple[float, float], b: tuple[float, float]) -> float:
    """두 점 사이 거리 제곱."""
    dy = a[0] - b[0]
    dx = a[1] - b[1]
    return dy * dy + dx * dx


def log_scan_order(mode: str, order: Sequence[tuple[int, int]]) -> None:
    """scan_order를 로그에 남김."""
    rendered = ",".join(f"({r},{c})" for r, c in order)
    logger.info(locale.LOG_SCAN_ORDER, mode, len(order), rendered)


def pick_nearest_origin(
    remaining: set[tuple[int, int]],
    target: tuple[float, float],
    *,
    raster_index: dict[tuple[int, int], int],
    cell_h: int,
    cell_w: int,
    image_h: int,
    image_w: int,
    region_cell_rows: int,
    region_cell_cols: int,
) -> tuple[int, int]:
    """관심점(또는 프레임 중앙)에 가장 가까운 미방문 영역 선택."""
    best: tuple[int, int] | None = None
    best_d = math.inf
    best_idx = math.inf
    for origin in remaining:
        region = origin_region(
            origin,
            cell_h,
            cell_w,
            image_h,
            image_w,
            region_cell_rows,
            region_cell_cols,
        )
        center = region_center_yx(region)
        d = dist2(center, target)
        idx = raster_index[origin]
        if d < best_d or (d == best_d and idx < best_idx):
            best = origin
            best_d = d
            best_idx = idx
    if best is None:
        raise ValueError(locale.ERR_EMPTY_ORIGINS)
    return best
