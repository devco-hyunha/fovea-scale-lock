"""비교 표 마크다운 작성."""

from __future__ import annotations

import logging
from pathlib import Path

from fovea_scale_lock.locale import bench as locale
from fovea_scale_lock.path_metrics import PathMetrics

logger = logging.getLogger(__name__)


def _format_mean(mean_confidence: float | None) -> str:
    """표용 평균신뢰도 문자열."""
    if mean_confidence is None:
        return locale.MEAN_CONF_EMPTY
    return f"{mean_confidence:.4f}"


def write_compare_table(
    metrics_list: list[PathMetrics],
    out_path: Path,
    *,
    model_name: str,
    conf: float,
) -> Path:
    """마크다운 비교 표 파일 작성."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        f"# {locale.TITLE_COMPARE}",
        "",
        locale.NOTE_DEVICE.format(model=model_name, conf=conf),
        "",
        locale.NOTE_GT,
        "",
        locale.TABLE_HEADER.rstrip("\n"),
    ]
    order_notes: list[str] = []
    for m in metrics_list:
        lines.append(
            locale.TABLE_ROW.format(
                path=m.path_name,
                count=m.count,
                mean_conf=_format_mean(m.mean_confidence),
                gt=m.gt_note,
            ).rstrip("\n")
        )
        if m.scan_order is not None:
            order_s = ",".join(f"({r},{c})" for r, c in m.scan_order)
            order_notes.append(
                locale.NOTE_SCAN_ORDER.format(path=m.path_name, order=order_s)
            )
    if order_notes:
        lines.extend(["", locale.SECTION_SCAN_ORDER, *order_notes])
    text = "\n".join(lines) + "\n"
    out_path.write_text(text, encoding="utf-8")
    logger.info(locale.LOG_TABLE_WRITTEN, out_path)
    return out_path
