"""region_grid 사람 문구(에러)."""

ERR_GRID_MIN = "grid_rows·grid_cols는 1 이상: {rows}, {cols}"
ERR_IMAGE_SIZE_MIN = "이미지 크기는 1 이상: {h}, {w}"
ERR_CELL_SIZE_MIN = "칸 크기는 1 이상: {h}, {w}"
ERR_REGION_CELLS_MIN = "region 칸 수는 1 이상: {rows}, {cols}"
ERR_EMPTY_REGION = "빈 영역: origin=({orow},{ocol}) box=({y0},{x0},{y1},{x1})"
ERR_STRIDE_MIN = "stride_cells는 1 이상: {stride}"
ERR_REGION_GT_GRID = (
    "영역이 그리드보다 큼: region=({rrows},{rcols}) grid=({grows},{gcols})"
)
