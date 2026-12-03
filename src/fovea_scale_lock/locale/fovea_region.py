"""fovea_region 사람 문구(에러·로그)."""

ERR_REGION_SIZE_MIN = "영역 크기는 1 이상: {h}, {w}"
ERR_SHARP_RATIO_POS = "sharp_radius_ratio는 양수: {ratio}"
ERR_IMAGE_NDIM = "이미지 차원은 2 또는 3: {ndim}"
ERR_REGION_OOB = "영역이 이미지 밖이거나 비어 있음: {region}"
ERR_BLUR_SIGMA_POS = "blur_sigma는 양수: {sigma}"

LOG_SHARP_RADIUS = (
    "sharp_radius_ratio=%s sharp_radius_px=%.3f region=(%d,%d)-(%d,%d)"
)
