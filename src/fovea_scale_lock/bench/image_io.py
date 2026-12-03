"""벤치용 이미지 로드·합성."""

from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np

from fovea_scale_lock.locale import bench as locale


def _ensure_under_root(path: Path, root: Path) -> Path:
    """해석된 경로가 root 아래인지 확인."""
    resolved = path.resolve()
    root_res = root.resolve()
    try:
        resolved.relative_to(root_res)
    except ValueError as exc:
        raise ValueError(locale.ERR_PATH_ESCAPE.format(path=path)) from exc
    return resolved


def make_synthetic_image(height: int = 128, width: int = 128) -> np.ndarray:
    """스모크용 작은 합성 BGR 이미지 생성."""
    image = np.full((height, width, 3), 40, dtype=np.uint8)
    y0, y1 = height // 4, (3 * height) // 4
    x0, x1 = width // 4, (3 * width) // 4
    image[y0:y1, x0:x1] = (180, 180, 200)
    cv2.rectangle(image, (x0, y0), (x1 - 1, y1 - 1), (0, 200, 255), 2)
    return image


def load_image(path: Path | None, *, root: Path) -> np.ndarray:
    """경로 이미지나 합성 이미지 로드."""
    if path is None:
        return make_synthetic_image()
    safe = _ensure_under_root(path, root)
    image = cv2.imread(str(safe), cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError(locale.ERR_IMAGE_PATH.format(path=safe))
    return image
