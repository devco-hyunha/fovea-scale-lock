"""detect_p1 사람 문구(에러·로그)."""

ERR_IMAGE_EMPTY = "탐지 입력이 비어 있음"
ERR_IMAGE_NDIM = "이미지 차원은 2 또는 3: {ndim}"
ERR_CONF_RANGE = "conf는 0 이상 1 이하여야 함: {conf}"
ERR_DEVICE_CPU_ONLY = "v1 device는 cpu만 허용: {device}"
ERR_MODEL_NAME_EMPTY = "model_name이 비어 있음"

LOG_DETECT = "detect_p1 model=%s device=%s conf=%.3f n=%d"
