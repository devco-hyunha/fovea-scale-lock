"""그리드 칸·영역 박스 계산."""

from __future__ import annotations

from dataclasses import dataclass

from fovea_scale_lock import defaults
from fovea_scale_lock.locale import region_grid as locale


@dataclass(frozen=True)
class RegionBox:
    """원본 이미지 위 영역 사각형(픽셀, y0:y1 x0:x1)."""

    y0: int
    x0: int
    y1: int
    x1: int

    @property
    def height(self) -> int:
        return self.y1 - self.y0

    @property
    def width(self) -> int:
        return self.x1 - self.x0


def cell_size(
    image_h: int,
    image_w: int,
    grid_rows: int = defaults.GRID_ROWS,
    grid_cols: int = defaults.GRID_COLS,
) -> tuple[int, int]:
    """이미지 크기와 그리드로 칸 높이·너비 계산."""
    if grid_rows < 1 or grid_cols < 1:
        raise ValueError(
            locale.ERR_GRID_MIN.format(rows=grid_rows, cols=grid_cols)
        )
    if image_h < 1 or image_w < 1:
        raise ValueError(locale.ERR_IMAGE_SIZE_MIN.format(h=image_h, w=image_w))
    return image_h // grid_rows, image_w // grid_cols


def region_box_from_origin(
    origin_row: int,
    origin_col: int,
    cell_h: int,
    cell_w: int,
    image_h: int,
    image_w: int,
    region_cell_rows: int = defaults.REGION_CELL_ROWS,
    region_cell_cols: int = defaults.REGION_CELL_COLS,
) -> RegionBox:
    """그리드 시작 칸으로 영역 픽셀 박스 계산."""
    if cell_h < 1 or cell_w < 1:
        raise ValueError(locale.ERR_CELL_SIZE_MIN.format(h=cell_h, w=cell_w))
    if region_cell_rows < 1 or region_cell_cols < 1:
        raise ValueError(
            locale.ERR_REGION_CELLS_MIN.format(
                rows=region_cell_rows, cols=region_cell_cols
            )
        )
    y0 = origin_row * cell_h
    x0 = origin_col * cell_w
    y1 = min(y0 + region_cell_rows * cell_h, image_h)
    x1 = min(x0 + region_cell_cols * cell_w, image_w)
    if y1 <= y0 or x1 <= x0:
        raise ValueError(
            locale.ERR_EMPTY_REGION.format(
                orow=origin_row,
                ocol=origin_col,
                y0=y0,
                x0=x0,
                y1=y1,
                x1=x1,
            )
        )
    return RegionBox(y0=y0, x0=x0, y1=y1, x1=x1)


def list_region_origins(
    grid_rows: int = defaults.GRID_ROWS,
    grid_cols: int = defaults.GRID_COLS,
    region_cell_rows: int = defaults.REGION_CELL_ROWS,
    region_cell_cols: int = defaults.REGION_CELL_COLS,
    stride_cells: int = defaults.STRIDE_CELLS,
) -> list[tuple[int, int]]:
    """영역 시작 칸 목록을 래스터 순으로 반환."""
    if stride_cells < 1:
        raise ValueError(locale.ERR_STRIDE_MIN.format(stride=stride_cells))
    max_row = grid_rows - region_cell_rows
    max_col = grid_cols - region_cell_cols
    if max_row < 0 or max_col < 0:
        raise ValueError(
            locale.ERR_REGION_GT_GRID.format(
                rrows=region_cell_rows,
                rcols=region_cell_cols,
                grows=grid_rows,
                gcols=grid_cols,
            )
        )
    origins: list[tuple[int, int]] = []
    row = 0
    while row <= max_row:
        col = 0
        while col <= max_col:
            origins.append((row, col))
            col += stride_cells
        row += stride_cells
    return origins
