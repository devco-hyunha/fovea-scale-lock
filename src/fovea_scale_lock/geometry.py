"""영역 로컬 bbox를 원본 좌표로 역산."""

from __future__ import annotations

import logging
import math
from collections.abc import Sequence

from fovea_scale_lock.locale import geometry as locale
from fovea_scale_lock.region_grid import RegionBox

logger = logging.getLogger(__name__)


def round_px(value: float) -> int:
    """픽셀 좌표를 0.5에서 0에서 멀어지게 반올림한 정수로 반환."""
    # 음수 좌표도 같은 규칙(절댓값 기준 0.5 올림)
    if value >= 0:
        return int(math.floor(value + 0.5))
    return int(math.ceil(value - 0.5))


def local_xy_to_original(
    x: float,
    y: float,
    region: RegionBox,
) -> tuple[int, int]:
    """영역 로컬 (x,y)를 원본 픽셀 정수 좌표로 역산."""
    if region.height < 1 or region.width < 1:
        raise ValueError(
            locale.ERR_REGION_SIZE_MIN.format(h=region.height, w=region.width)
        )
    ox = round_px(float(x) + region.x0)
    oy = round_px(float(y) + region.y0)
    return ox, oy


def local_bbox_to_original(
    bbox_xyxy: Sequence[float],
    region: RegionBox,
) -> tuple[int, int, int, int]:
    """영역 로컬 bbox(x0,y0,x1,y1)를 원본 정수 bbox로 역산."""
    if len(bbox_xyxy) != 4:
        raise ValueError(locale.ERR_BBOX_LEN.format(n=len(bbox_xyxy)))
    x0, y0, x1, y1 = (float(v) for v in bbox_xyxy)
    if x0 > x1 or y0 > y1:
        raise ValueError(
            locale.ERR_BBOX_ORDER.format(x0=x0, y0=y0, x1=x1, y1=y1)
        )
    if region.height < 1 or region.width < 1:
        raise ValueError(
            locale.ERR_REGION_SIZE_MIN.format(h=region.height, w=region.width)
        )

    ox0, oy0 = local_xy_to_original(x0, y0, region)
    ox1, oy1 = local_xy_to_original(x1, y1, region)
    logger.info(
        locale.LOG_LOCAL_TO_ORIG,
        x0,
        y0,
        x1,
        y1,
        ox0,
        oy0,
        ox1,
        oy1,
        region.x0,
        region.y0,
    )
    return ox0, oy0, ox1, oy1
