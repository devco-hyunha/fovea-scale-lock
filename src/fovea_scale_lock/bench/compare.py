"""균일 / Fovea·OFF / Fovea·ON 3경로 비교."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np

from fovea_scale_lock import defaults
from fovea_scale_lock.bench.fovea.path import run_fovea_path
from fovea_scale_lock.bench.paths import run_uniform_path
from fovea_scale_lock.compare_table import write_compare_table
from fovea_scale_lock.detect_p1 import load_model
from fovea_scale_lock.example_images import write_example_images
from fovea_scale_lock.locale import bench as locale
from fovea_scale_lock.path_metrics import PathMetrics


@dataclass(frozen=True)
class CompareResult:
    """3경로 비교 결과와 산출 경로."""

    metrics: list[PathMetrics]
    table_path: Path
    example_paths: dict[str, Path]


def compare_three_paths(
    image: np.ndarray,
    out_dir: Path,
    *,
    model: Any | None = None,
    model_name: str = defaults.MODEL_NAME,
    device: str = defaults.DEVICE,
    conf: float = defaults.CONF,
    grid_rows: int = defaults.GRID_ROWS,
    grid_cols: int = defaults.GRID_COLS,
    region_cell_rows: int = defaults.REGION_CELL_ROWS,
    region_cell_cols: int = defaults.REGION_CELL_COLS,
    stride_cells: int = defaults.STRIDE_CELLS,
    sharp_radius_ratio: float = defaults.SHARP_RADIUS_RATIO,
    blur_sigma: float = defaults.BLUR_SIGMA,
) -> CompareResult:
    """균일·Fovea OFF·Fovea ON을 돌려 표와 예시 이미지를 남김."""
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise ValueError(locale.ERR_OUT_DIR.format(path=out_dir)) from exc

    yolo = model if model is not None else load_model(model_name, device)

    uniform = run_uniform_path(
        yolo,
        image,
        conf=conf,
        device=device,
        model_name=model_name,
    )
    fovea_off = run_fovea_path(
        yolo,
        image,
        priority_scan=False,
        conf=conf,
        device=device,
        model_name=model_name,
        grid_rows=grid_rows,
        grid_cols=grid_cols,
        region_cell_rows=region_cell_rows,
        region_cell_cols=region_cell_cols,
        stride_cells=stride_cells,
        sharp_radius_ratio=sharp_radius_ratio,
        blur_sigma=blur_sigma,
    )
    fovea_on = run_fovea_path(
        yolo,
        image,
        priority_scan=True,
        conf=conf,
        device=device,
        model_name=model_name,
        grid_rows=grid_rows,
        grid_cols=grid_cols,
        region_cell_rows=region_cell_rows,
        region_cell_cols=region_cell_cols,
        stride_cells=stride_cells,
        sharp_radius_ratio=sharp_radius_ratio,
        blur_sigma=blur_sigma,
    )
    metrics_list = [uniform, fovea_off, fovea_on]
    table_path = write_compare_table(
        metrics_list,
        out_dir / "compare_table.md",
        model_name=model_name,
        conf=conf,
    )
    examples = write_example_images(image, metrics_list, out_dir)
    return CompareResult(
        metrics=metrics_list,
        table_path=table_path,
        example_paths=examples,
    )
