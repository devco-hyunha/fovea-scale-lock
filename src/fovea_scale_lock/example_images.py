"""경로별 예시 이미지 저장."""

from __future__ import annotations

import logging
from pathlib import Path

import cv2
import numpy as np

from fovea_scale_lock.draw_detections import draw_detections
from fovea_scale_lock.locale import bench as locale
from fovea_scale_lock.path_metrics import PathMetrics

logger = logging.getLogger(__name__)


def write_example_images(
    image: np.ndarray,
    metrics_list: list[PathMetrics],
    out_dir: Path,
) -> dict[str, Path]:
    """경로별 예시 이미지 저장."""
    out_dir.mkdir(parents=True, exist_ok=True)
    paths: dict[str, Path] = {}
    name_map = {
        locale.PATH_UNIFORM: "example_uniform.png",
        locale.PATH_FOVEA_OFF: "example_fovea_off.png",
        locale.PATH_FOVEA_ON: "example_fovea_on.png",
    }
    for m in metrics_list:
        filename = name_map.get(m.path_name, f"example_{m.path_name}.png")
        path = out_dir / filename
        canvas = draw_detections(image, m.detections)
        cv2.imwrite(str(path), canvas)
        paths[m.path_name] = path
        logger.info(locale.LOG_EXAMPLE_WRITTEN, path)
    return paths
