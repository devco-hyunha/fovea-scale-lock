"""OFF: 래스터(좌→우, 상→하) 스캔 순서."""

from __future__ import annotations

from collections.abc import Sequence

from fovea_scale_lock.locale import scan as locale
from fovea_scale_lock.scan.common import MODE_OFF, ScanPlan, log_scan_order


def scan_order_off(
    origins: Sequence[tuple[int, int]],
) -> ScanPlan:
    """OFF: 영역 시작 목록을 래스터(좌→우, 상→하) 순으로 고정."""
    if not origins:
        raise ValueError(locale.ERR_EMPTY_ORIGINS)
    order = list(origins)
    log_scan_order(MODE_OFF, order)
    return ScanPlan(mode=MODE_OFF, scan_order=order)
