"""경로별 탐지 지표 자료형."""

from __future__ import annotations

import logging
from dataclasses import dataclass

from fovea_scale_lock.detect_p1 import Detection
from fovea_scale_lock.locale import bench as locale

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class PathMetrics:
    """한 경로의 탐지 지표."""

    path_name: str
    detections: list[Detection]
    scan_order: list[tuple[int, int]] | None
    count: int
    mean_confidence: float | None
    gt_note: str


def metrics_from_detections(
    path_name: str,
    detections: list[Detection],
    scan_order: list[tuple[int, int]] | None = None,
) -> PathMetrics:
    """탐지 목록으로 개수·평균신뢰도 지표 작성."""
    count = len(detections)
    if count == 0:
        mean_conf: float | None = None
    else:
        mean_conf = sum(d.confidence for d in detections) / count
    return PathMetrics(
        path_name=path_name,
        detections=list(detections),
        scan_order=list(scan_order) if scan_order is not None else None,
        count=count,
        mean_confidence=mean_conf,
        gt_note=locale.GT_NONE,
    )


def log_path_metrics(metrics: PathMetrics) -> None:
    """경로 지표를 로그에 남김."""
    if metrics.mean_confidence is None:
        mean_s = locale.MEAN_CONF_EMPTY
    else:
        mean_s = f"{metrics.mean_confidence:.4f}"
    logger.info(locale.LOG_PATH_DONE, metrics.path_name, metrics.count, mean_s)
