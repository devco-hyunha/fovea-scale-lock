"""균일 경로 실행."""

from __future__ import annotations

from typing import Any

import numpy as np

from fovea_scale_lock import defaults
from fovea_scale_lock.detect_p1 import run_detect
from fovea_scale_lock.locale import bench as locale
from fovea_scale_lock.path_metrics import (
    PathMetrics,
    log_path_metrics,
    metrics_from_detections,
)


def run_uniform_path(
    model: Any,
    image: np.ndarray,
    *,
    conf: float = defaults.CONF,
    device: str = defaults.DEVICE,
    model_name: str = defaults.MODEL_NAME,
) -> PathMetrics:
    """균일 입력 한 번 탐지."""
    dets = run_detect(
        model,
        image,
        conf=conf,
        device=device,
        model_name=model_name,
    )
    metrics = metrics_from_detections(locale.PATH_UNIFORM, dets, scan_order=None)
    log_path_metrics(metrics)
    return metrics
