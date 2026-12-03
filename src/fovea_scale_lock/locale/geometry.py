"""geometry 사람 문구(에러·로그)."""

# 입력 검증
ERR_BBOX_LEN = "bbox는 길이 4(x0,y0,x1,y1): {n}"
ERR_BBOX_ORDER = "bbox는 x0<=x1, y0<=y1: ({x0},{y0},{x1},{y1})"
ERR_REGION_SIZE_MIN = "영역 크기는 1 이상: {h}, {w}"

# 역산 로그
LOG_LOCAL_TO_ORIG = "local_bbox=(%.3f,%.3f,%.3f,%.3f) → orig=(%d,%d,%d,%d) region=(%d,%d)"
