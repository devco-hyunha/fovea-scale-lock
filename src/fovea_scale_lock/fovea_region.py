"""영역 안 중심 선명·외곽 흐림 합성."""

from __future__ import annotations

import logging
from dataclasses import dataclass

import cv2
import numpy as np

from fovea_scale_lock import defaults
from fovea_scale_lock.locale import fovea_region as locale
from fovea_scale_lock.region_grid import RegionBox

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class FoveaResult:
    """Fovea 합성 결과와 로그용 메타."""

    image: np.ndarray
    region: RegionBox
    sharp_radius_ratio: float
    sharp_radius_px: float
    blur_sigma: float
    center_yx: tuple[float, float]


def sharp_radius_px(
    region_h: int,
    region_w: int,
    sharp_radius_ratio: float = defaults.SHARP_RADIUS_RATIO,
) -> float:
    """영역 짧은 변과 비율로 선명 반지름(px) 계산."""
    if region_h < 1 or region_w < 1:
        raise ValueError(
            locale.ERR_REGION_SIZE_MIN.format(h=region_h, w=region_w)
        )
    if sharp_radius_ratio <= 0:
        raise ValueError(
            locale.ERR_SHARP_RATIO_POS.format(ratio=sharp_radius_ratio)
        )
    return float(sharp_radius_ratio * min(region_h, region_w))


def _soft_circle_mask(
    height: int,
    width: int,
    radius: float,
) -> np.ndarray:
    """영역 중심 원형 선명 마스크(1=선명, 0=흐림) 생성."""
    cy = (height - 1) * 0.5
    cx = (width - 1) * 0.5
    yy, xx = np.ogrid[:height, :width]
    dist = np.sqrt((yy - cy) ** 2 + (xx - cx) ** 2).astype(np.float32)
    # 가장자리 부드럽게: 반지름의 약 10% 구간에서 감쇠
    soft = max(radius * 0.1, 1.0)
    mask = np.clip((radius - dist) / soft, 0.0, 1.0)
    return mask.astype(np.float32)


def apply_fovea_region(
    image: np.ndarray,
    region: RegionBox,
    sharp_radius_ratio: float = defaults.SHARP_RADIUS_RATIO,
    blur_sigma: float = defaults.BLUR_SIGMA,
) -> FoveaResult:
    """영역 안 중심 선명·외곽 흐림을 합성해 새 이미지 반환."""
    if image.ndim not in (2, 3):
        raise ValueError(locale.ERR_IMAGE_NDIM.format(ndim=image.ndim))
    h, w = image.shape[:2]
    if (
        region.y0 < 0
        or region.x0 < 0
        or region.y1 > h
        or region.x1 > w
        or region.height < 1
        or region.width < 1
    ):
        raise ValueError(locale.ERR_REGION_OOB.format(region=region))
    if blur_sigma <= 0:
        raise ValueError(locale.ERR_BLUR_SIGMA_POS.format(sigma=blur_sigma))

    radius = sharp_radius_px(region.height, region.width, sharp_radius_ratio)
    logger.info(
        locale.LOG_SHARP_RADIUS,
        sharp_radius_ratio,
        radius,
        region.y0,
        region.x0,
        region.y1,
        region.x1,
    )

    crop = image[region.y0 : region.y1, region.x0 : region.x1]
    # 커널은 홀수, 시그마에 맞춰 최소 크기 확보
    k = max(3, int(blur_sigma * 6) | 1)
    blurred = cv2.GaussianBlur(crop, (k, k), blur_sigma)

    mask = _soft_circle_mask(region.height, region.width, radius)
    if crop.ndim == 3:
        mask_b = mask[:, :, None]
    else:
        mask_b = mask

    blended = (
        crop.astype(np.float32) * mask_b
        + blurred.astype(np.float32) * (1.0 - mask_b)
    )
    out = image.copy()
    out[region.y0 : region.y1, region.x0 : region.x1] = blended.astype(image.dtype)

    cy = region.y0 + (region.height - 1) * 0.5
    cx = region.x0 + (region.width - 1) * 0.5
    return FoveaResult(
        image=out,
        region=region,
        sharp_radius_ratio=sharp_radius_ratio,
        sharp_radius_px=radius,
        blur_sigma=blur_sigma,
        center_yx=(cy, cx),
    )
