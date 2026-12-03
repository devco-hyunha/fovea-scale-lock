"""실험 기본값 상수."""

# 논리 그리드 칸 수
GRID_ROWS = 8
GRID_COLS = 8

# 한 영역에 묶는 칸 수 (행, 열)
REGION_CELL_ROWS = 3
REGION_CELL_COLS = 3

# 영역 이동 간격(칸)
STRIDE_CELLS = 2

# 영역 짧은 변 대비 선명 원 반지름 비율
SHARP_RADIUS_RATIO = 0.35

# 외곽 가우시안 시그마(px, 영역 좌표)
BLUR_SIGMA = 5.0

# Ultralytics 가중치 파일명(로컬 캐시)
MODEL_NAME = "yolov8n.pt"

# 추론 장치
DEVICE = "cpu"

# 탐지 신뢰도 임계
CONF = 0.25
