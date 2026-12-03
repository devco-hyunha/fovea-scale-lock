"""bench·CLI 사람 문구(표·로그·에러·인자 도움)."""

ERR_IMAGE_PATH = "이미지를 읽을 수 없음: {path}"
ERR_OUT_DIR = "출력 폴더를 만들 수 없음: {path}"
ERR_EMPTY_ORIGINS = "비교할 영역 시작 칸이 없음"
ERR_PATH_ESCAPE = "경로가 허용 범위 밖임: {path}"

PATH_UNIFORM = "균일"
PATH_FOVEA_OFF = "Fovea·OFF"
PATH_FOVEA_ON = "Fovea·ON"

GT_NONE = "GT 없음"
MEAN_CONF_EMPTY = "해당 없음"

LOG_PATH_DONE = "bench path=%s detections=%d mean_conf=%s"
LOG_TABLE_WRITTEN = "bench table written: %s"
LOG_EXAMPLE_WRITTEN = "bench example written: %s"

TABLE_HEADER = (
    "| 경로 | 탐지개수 | 평균신뢰도 | GT |\n"
    "|------|----------|------------|----|\n"
)
TABLE_ROW = "| {path} | {count} | {mean_conf} | {gt} |\n"

TITLE_COMPARE = "균일 / Fovea·OFF / Fovea·ON 비교 (v1)"
NOTE_DEVICE = "device=cpu · model={model} · conf={conf}"
NOTE_GT = "이 샘플에는 정답 상자가 없어 GT 일치 수는 계산하지 않음."
SECTION_SCAN_ORDER = "## scan_order"
NOTE_SCAN_ORDER = "- scan_order {path}: `{order}`"

CLI_DESCRIPTION = "균일 / Fovea·OFF / Fovea·ON 탐지 비교 (CPU·P1)"
CLI_HELP_IMAGE = "입력 이미지 경로(없으면 합성 스모크 이미지)"
CLI_HELP_OUT_DIR = "표·예시 이미지 출력 폴더"
