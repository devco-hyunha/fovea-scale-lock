# 001 구조 점검 표 (작업 E)

본 문서: [001-poc-spatial-fovea-region-scan.md](001-poc-spatial-fovea-region-scan.md)  
이유: 작업 본문 ≥201줄 방지·§6.3 표 이관

## 미커밋 작업 파일 목록 (`git status`, 미추적 포함)

`src/fovea_scale_lock/__init__.py`, `defaults.py`, `region_grid.py`, `fovea_region.py`, `visualize.py`, `interest_point.py`, `scan/__init__.py`, `scan/common.py`, `scan/off.py`, `scan/on.py`, `geometry.py`, `detect_p1.py`, `nms.py`, `path_metrics.py`, `bench/__init__.py`, `bench/image_io.py`, `bench/visit.py`, `bench/paths.py`, `bench/fovea/__init__.py`, `bench/fovea/off.py`, `bench/fovea/on.py`, `bench/fovea/path.py`, `bench/compare.py`, `compare_table.py`, `draw_detections.py`, `example_images.py`, `locale/__init__.py`, `locale/bench.py`, `locale/detect_p1.py`, `locale/fovea_region.py`, `locale/geometry.py`, `locale/interest_point.py`, `locale/region_grid.py`, `locale/scan.py`, `locale/visualize.py`, `scripts/poc.py`, `tests/smoke.py`, `tests/test_smoke.py`(삭제→`tests/smoke.py`), `tests/region_grid.py`, `tests/fovea_region.py`, `tests/visualize.py`, `tests/interest_point.py`, `tests/scan/__init__.py`, `tests/scan/off.py`, `tests/scan/on.py`, `tests/geometry.py`, `tests/detect_p1.py`, `tests/nms.py`, `tests/path_metrics.py`, `tests/bench/__init__.py`, `tests/bench/compare.py`, `tests/bench/fovea/__init__.py`, `tests/bench/fovea/off.py`, `tests/bench/fovea/on.py`, `.github/workflows/ci.yml`, `docs/tasks/001-poc-spatial-fovea-region-scan.md`, `docs/tasks/001-poc-spatial-fovea-region-scan-structure.md`, `docs/product/main.md`, `README.md`

## 구조 점검 표 (§6.3)

| 파일 경로 | 나열한 항목 (함수·클래스·상수·시험) | 책임 묶음 | 책임 개수 | 전체 줄 수 | 100줄 초과 | 위반 여부 | 비고 (분리 계획 / 항목별 같은 이유 / 예외 승인) |
|-----------|--------------------------------------|-----------|-----------|------------|------------|-----------|--------------------------------------------------|
| `src/.../__init__.py` | 재수출 | 패키지 공개면 | 1 | 23 | 아니오 | 없음 | — |
| `src/.../defaults.py` | GRID·REGION·MODEL 등 | 실험 기본값 | 1 | 27 | 아니오 | 없음 | — |
| `src/.../region_grid.py` | `RegionBox`, `cell_size`, `region_box_from_origin`, `list_region_origins` | 그리드·영역 박스 | 1 | 111 | 예 | 없음 | 항목 모두 칸·영역 기하 변경 시 같이 바뀜 |
| `src/.../fovea_region.py` | `FoveaResult`, `sharp_radius_px`, `_soft_circle_mask`, `apply_fovea_region` | 영역 Fovea 합성 | 1 | 123 | 예 | 없음 | 항목 모두 합성·반경 변경 시 같이 바뀜 |
| `src/.../visualize.py` | `draw_region_outline`, `draw_sharp_circle`, `draw_fovea_debug` | 디버그 오버레이 | 1 | 80 | 아니오 | 없음 | 항목 모두 오버레이 그리기 변경 시 같이 바뀜 |
| `src/.../interest_point.py` | `region_center_yx`, `interest_from_detections`, `update_interest_point` | 관심점 계산 | 1 | 58 | 아니오 | 없음 | — |
| `src/.../scan/__init__.py` | 패키지 표식 | 스캔 패키지 | 1 | 1 | 아니오 | 없음 | — |
| `src/.../scan/common.py` | `ScanPlan`, `MODE_*`, `origin_region`, `dist2`, `pick_nearest_origin`, `log_scan_order` | 스캔 공통(타입·선택·로그) | 1 | 98 | 아니오 | 없음 | — |
| `src/.../scan/off.py` | `scan_order_off` | OFF 래스터 순서 | 1 | 19 | 아니오 | 없음 | — |
| `src/.../scan/on.py` | `scan_order_on` | ON 관심점 순서 | 1 | 82 | 아니오 | 없음 | — |
| `src/.../geometry.py` | `round_px`, `local_xy_to_original`, `local_bbox_to_original` | 좌표 역산 | 1 | 70 | 아니오 | 없음 | — |
| `src/.../detect_p1.py` | `Detection`, `load_model`, `run_detect` | P1 Ultralytics 호출 | 1 | 121 | 예 | 없음 | Detection·load·run 모두 P1 어댑터 계약 변경 시 같이 바뀜 |
| `src/.../nms.py` | `nms_detections` | NMS | 1 | 42 | 아니오 | 없음 | — |
| `src/.../path_metrics.py` | `PathMetrics`, `metrics_from_detections`, `log_path_metrics` | 경로 지표 | 1 | 53 | 아니오 | 없음 | — |
| `src/.../bench/__init__.py` | 패키지 표식 | bench 패키지 | 1 | 1 | 아니오 | 없음 | — |
| `src/.../bench/image_io.py` | `make_synthetic_image`, `load_image` | 벤치 이미지 입출력 | 1 | 42 | 아니오 | 없음 | — |
| `src/.../bench/visit.py` | `center_in_region`, `origins_and_cells`, `visit_region` | 영역 1회 방문 | 1 | 74 | 아니오 | 없음 | — |
| `src/.../bench/paths.py` | `run_uniform_path` | 균일 경로 실행 | 1 | 37 | 아니오 | 없음 | — |
| `src/.../bench/fovea/__init__.py` | 패키지 표식 | Fovea 경로 패키지 | 1 | 1 | 아니오 | 없음 | — |
| `src/.../bench/fovea/off.py` | `run_fovea_off` | Fovea OFF 방문 | 1 | 57 | 아니오 | 없음 | — |
| `src/.../bench/fovea/on.py` | `run_fovea_on` | Fovea ON 방문 | 1 | 79 | 아니오 | 없음 | — |
| `src/.../bench/fovea/path.py` | `run_fovea_path` | Fovea 경로 진입 | 1 | 70 | 아니오 | 없음 | — |
| `src/.../bench/compare.py` | `CompareResult`, `compare_three_paths` | 3경로 비교 조율 | 1 | 103 | 예 | 없음 | 비교 조율·결과형만 |
| `src/.../compare_table.py` | `write_compare_table` | 비교 표 작성 | 1 | 59 | 아니오 | 없음 | — |
| `src/.../draw_detections.py` | `draw_detections` | 박스 그리기 | 1 | 36 | 아니오 | 없음 | — |
| `src/.../example_images.py` | `write_example_images` | 예시 이미지 저장 | 1 | 38 | 아니오 | 없음 | — |
| `src/.../locale/__init__.py` | 패키지 표식 | locale 패키지 | 1 | 1 | 아니오 | 없음 | — |
| `src/.../locale/bench.py` | CLI·표·경로 문구 | bench 사람 문구 | 1 | 33 | 아니오 | 없음 | — |
| `src/.../locale/detect_p1.py` | 탐지 에러·로그 | detect_p1 사람 문구 | 1 | 9 | 아니오 | 없음 | — |
| `src/.../locale/fovea_region.py` | 합성 에러·로그 | fovea_region 사람 문구 | 1 | 11 | 아니오 | 없음 | — |
| `src/.../locale/geometry.py` | 역산 에러·로그 | geometry 사람 문구 | 1 | 9 | 아니오 | 없음 | — |
| `src/.../locale/interest_point.py` | 관심점 에러 | interest_point 사람 문구 | 1 | 4 | 아니오 | 없음 | — |
| `src/.../locale/region_grid.py` | 그리드 에러 | region_grid 사람 문구 | 1 | 11 | 아니오 | 없음 | — |
| `src/.../locale/scan.py` | 스캔 에러·로그 | scan 사람 문구 | 1 | 8 | 아니오 | 없음 | — |
| `src/.../locale/visualize.py` | 오버레이 라벨 | visualize 사람 문구 | 1 | 4 | 아니오 | 없음 | — |
| `scripts/poc.py` | `main`, CLI 인자 | 벤치 CLI | 1 | 112 | 예 | 없음 | 인자·진입만 CLI 변경 시 같이 바뀜 |
| `tests/smoke.py` | 제품문서·import | 골격 스모크 | 1 | 26 | 아니오 | 없음 | `tests/test_smoke.py`에서 이관 |
| `tests/test_smoke.py` | (삭제) | 스모크 이관 원본 | 0 | 0 | 아니오 | 없음 | 삭제→`tests/smoke.py`(§6.1 접두 제거) |
| `tests/region_grid.py` | 그리드 형상 | 그리드 시험 | 1 | 51 | 아니오 | 없음 | — |
| `tests/fovea_region.py` | 합성·선명도 | Fovea 합성 시험 | 1 | 86 | 아니오 | 없음 | — |
| `tests/visualize.py` | `draw_fovea_debug` 형상 | 오버레이 시험 | 1 | 46 | 아니오 | 없음 | — |
| `tests/interest_point.py` | 가중 관심점 | 관심점 시험 | 1 | 43 | 아니오 | 없음 | — |
| `tests/scan/__init__.py` | 패키지 표식 | 스캔 시험 패키지 | 1 | 1 | 아니오 | 없음 | — |
| `tests/scan/off.py` | OFF 래스터·로그 | OFF 순서 시험 | 1 | 35 | 아니오 | 없음 | — |
| `tests/scan/on.py` | ON/OFF 차이·동률 | ON 순서 시험 | 1 | 72 | 아니오 | 없음 | — |
| `tests/geometry.py` | 역산·반올림 | 기하 시험 | 1 | 69 | 아니오 | 없음 | — |
| `tests/detect_p1.py` | load/run/Detection | P1 시험 | 1 | 107 | 예 | 없음 | 항목 모두 detect_p1 계약 |
| `tests/nms.py` | NMS 단언 | NMS 시험 | 1 | 30 | 아니오 | 없음 | — |
| `tests/path_metrics.py` | 지표 변환 | 지표 시험 | 1 | 29 | 아니오 | 없음 | — |
| `tests/bench/__init__.py` | 패키지 표식 | 벤치 시험 패키지 | 1 | 1 | 아니오 | 없음 | — |
| `tests/bench/compare.py` | 비교 표 | 비교 시험 | 1 | 71 | 아니오 | 없음 | — |
| `tests/bench/fovea/__init__.py` | 패키지 표식 | Fovea 벤치 시험 패키지 | 1 | 1 | 아니오 | 없음 | — |
| `tests/bench/fovea/off.py` | 모킹·OFF 고정 래스터 | Fovea OFF 시험 | 1 | 119 | 예 | 없음 | `_Fake*`·단언 모두 OFF 고정 방문 시험 변경 시 같이 바뀜 |
| `tests/bench/fovea/on.py` | 모킹·ON 관심점 갱신 | Fovea ON 시험 | 1 | 126 | 예 | 없음 | `_Fake*`·단언 모두 ON 갱신 시험 변경 시 같이 바뀜 |
| `.github/workflows/ci.yml` | unittest discover `-p` | CI 시험 실행 | 1 | 35 | 아니오 | 없음 | — |
| `docs/tasks/001-poc-...md` | 목적·AC·작업 A–E | 작업 본문 | 1 | 152 | 예 | 없음 | ≥201 방지로 구조 표 이관(책임1·표 분리) |
| `docs/tasks/001-...-structure.md` | 미커밋 목록·§6.3 표 | 구조 점검 | 1 | 86 | 아니오 | 없음 | 작업 본문에서 분리 |
| `docs/product/main.md` | 왜·무엇·하게 할지·환경·Out | 제품 방향 | 1 | 80 | 아니오 | 없음 | — |
| `README.md` | 한 줄·문서 표·CI | 저장소 안내 | 1 | 14 | 아니오 | 없음 | — |

## 잔여 이관

- 없음(`scan/off·on`·`tests/` 접두 제거·`locale` 개별·`scripts/poc.py` 반영).

## 삭제·이름변경 (이관)

| 대상 | 이유 | 근거 |
|------|------|------|
| `scripts/bench_fovea_poc.py` → `scripts/poc.py` | SyntaxError(개행) 보정·§6.1 접두 이름 | 작업 E 잔여 (1) |
| `scan/order_off.py`→`scan/off.py`, `order_on.py`→`on.py` | §6.1 접두 제거 | 작업 E 잔여 (3) |
| `locale/scan_policy.py`→`locale/scan.py` | 제품 `scan/`과 이름 맞춤 | 작업 E 잔여 (4) |
| `tests/test_*.py`→접두 제거·`tests/scan`·`tests/bench/fovea` | §6.1·시험 폴더화 | 작업 E 잔여 (2) |
| `tests/test_smoke.py` → `tests/smoke.py` | §6.1 접두 제거·스모크 이관 | 작업 E·`git status` 삭제 |
