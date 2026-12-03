"""탐지 박스 NMS(중복 제거)."""

from __future__ import annotations

from fovea_scale_lock.detect_p1 import Detection

# 박스 중복 제거 IoU 임계
_NMS_IOU = 0.5


def _box_iou(a: Detection, b: Detection) -> float:
    """두 박스 IoU."""
    ix0 = max(a.x0, b.x0)
    iy0 = max(a.y0, b.y0)
    ix1 = min(a.x1, b.x1)
    iy1 = min(a.y1, b.y1)
    iw = max(0.0, ix1 - ix0)
    ih = max(0.0, iy1 - iy0)
    inter = iw * ih
    if inter <= 0:
        return 0.0
    area_a = max(0.0, a.x1 - a.x0) * max(0.0, a.y1 - a.y0)
    area_b = max(0.0, b.x1 - b.x0) * max(0.0, b.y1 - b.y0)
    union = area_a + area_b - inter
    if union <= 0:
        return 0.0
    return inter / union


def nms_detections(
    detections: list[Detection],
    iou_thresh: float = _NMS_IOU,
) -> list[Detection]:
    """신뢰도 순 NMS로 중복 박스 제거."""
    if not detections:
        return []
    ordered = sorted(detections, key=lambda d: d.confidence, reverse=True)
    kept: list[Detection] = []
    for det in ordered:
        if all(_box_iou(det, k) < iou_thresh for k in kept):
            kept.append(det)
    return kept
