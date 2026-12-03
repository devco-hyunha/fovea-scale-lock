# 001 — PoC: 공간 Fovea 영역 스캔 (CPU)

상태: done  
제품: [docs/product/main.md](../product/main.md)  
리서치: [docs/research/001-spatial-fovea-region-scan.md](../research/001-spatial-fovea-region-scan.md)  
구조 점검: [001-poc-spatial-fovea-region-scan-structure.md](001-poc-spatial-fovea-region-scan-structure.md)

## 착수 전 점검 항목 표

| 확인한 출처 | 확인한 항목 | 나온 추가 점검점 | 사용자 확인 여부 | 비고 |
|-------------|-------------|------------------|------------------|------|
| `docs/product/main.md` | 공간 Fovea·P1·CPU·Out(스케일·2패스·P2/P3) | — | 확인 | 코드 반입·검수·보정 진행 |
| `docs/research/001-spatial-fovea-region-scan.md` | P1·선명 반경·우선 스캔 ON/OFF·스케일 Out | 문헌 수치≠우리 PC | 확인 | 코드 반입·검수·보정 진행 |
| `docs/PROJECT_RULES.md` | 리서치 필수·SRP·구조 점검·문서 연쇄 | 계획 끝=구조 점검 표 | 확인 | 구조 점검·보정 반영 |
| `AGENTS.md` 오버레이 | `feature/<성격>`·`-c`/`tests/` | §6.1 폴더 적용 | 확인 | `feature/spatial-fovea-region-scan` |

## 목적

그리드 영역을 옮기며 중심 선명·외곽 흐림을 적용한 뒤 Ultralytics nano(미수정)로 탐지하고, 균일 입력 대비 동작·탐지·선명 방향 우선 스캔 ON/OFF를 비교한다.

## 리서치 및 설계 근거

- [research/001](../research/001-spatial-fovea-region-scan.md): FOVEA식 입력 래핑·좌표 역산, 블러형 foveate, FOD식 영역 이동.
- P1 채택. 스케일 버킷·최소 2패스·P2/P3·듀얼 토폴로지 Out.
- 선명 반경 In. 우선 스캔은 ON/OFF 비교.

## 범위 (In)

1. 그리드 + 영역(여러 칸) + 이동 간격
2. 영역 안 중심 선명 / 외곽 흐림 + 선명 반경
3. 스캔: 기본(래스터) vs 선명 방향 우선
4. Ultralytics nano, `device=cpu`, 미수정
5. 영역·박스 → 원본 좌표 역산
6. 균일 / Fovea·OFF / Fovea·ON 비교 표·시각화

## 비범위 (Out)

스케일 버킷 Probe/Lock, 최소 2패스, 듀얼 그리드 토폴로지, P2, P3, Rust/ONNX, SAHI-main, CUDA 필수, 웹 UI

## 실험 기본값 (튜닝 가능)

| 키 | 초깃값 | 설명 |
|----|--------|------|
| `grid_rows` × `grid_cols` | `8` × `8` | 논리 그리드 |
| `region_cells` | `3` × `3` | 영역 칸 수 |
| `stride_cells` | `2` | 이동 간격(칸) |
| `sharp_radius_ratio` | `0.35` | 선명 원 반지름 비율 |
| `blur_sigma` | `5.0` | 외곽 가우시안 시그마 |
| `model` | `yolov8n.pt` | 가중치(gitignore) |
| `device` | `cpu` | 고정 |
| `conf` | `0.25` | 신뢰도 임계 |

설정·CLI로 덮어쓴다. 초깃값이 로그에 남고 변경 가능하면 AC 충족.

## 설계 요약

### 선명 방향 (AC3)

- **관심점**: 선명 마스크 가중 중심. 탐지 박스가 있으면 박스 중심의 신뢰도 가중 평균으로 갱신.
- **OFF**: 좌→우, 상→하 래스터.
- **ON**: 프레임 중앙에 가까운 영역부터, 미방문 중 관심점에 가장 가까운 영역. 동률이면 래스터 인덱스가 작은 쪽.

### 작업 A — 그리드·Fovea 전처리

- 범위: 그리드·영역, 선명 원+외곽 블러, `sharp_radius_ratio`, 디버그 오버레이
- 금지: 모델 개조, GPU 필수, `_verify*.py`, 전처리·스캔·탐지 한 파일 몰아넣기
- 산출물: `region_grid.py`, `fovea_region.py`, (선택) `visualize.py`, `locale/`
- 검증: shape·반경 로그 (`python -I -c` 또는 `tests/`)

### 작업 B — 스캔 정책

- 범위: OFF 래스터, ON 관심점 우선, `scan_order` 로그
- 금지: 듀얼 토폴로지, 최소 2패스
- 산출물: `interest_point.py`, `scan/common.py`, `scan/off.py`, `scan/on.py`, `locale/`
- 검증: 동일 입력·시드에서 ON/OFF `scan_order` 상이

### 작업 C — 기하·역산

- 범위: 영역 로컬 bbox → 원본, 라운딩 문서화
- 금지: 임의 스케일 버킷 경로
- 산출물: `geometry.py`, `locale/`
- 검증: 축별 오차 ≤ 1px
- 라운딩: 원본 = 로컬 + `(region.x0, region.y0)` 후 축별 `floor(v+0.5)` (음수 `ceil(v-0.5)`)

### 작업 D — 탐지·벤치

- 범위: P1 호출, 경로 3종 비교, 표·예시 이미지
- 금지: 학습, `.pt` 커밋, ultralytics 수정, 벤치·NMS·표·그리기 한 파일 몰아넣기
- 산출물: `detect_p1.py`, `nms.py`, `path_metrics.py`, `bench/`(`fovea/off.py`·`on.py`·`path.py` 포함), `compare_table.py`, `draw_detections.py`, `example_images.py`, `scripts/poc.py`, `locale/`, `artifacts/`(gitignore)
- 검증: 세 경로 지표 파일 · `tests/`·`tests/bench/`·`tests/bench/fovea/`
- 지표: 탐지 개수, 평균 신뢰도, (GT 있으면) 일치 수. mAP 전체 Out

### 작업 E — 구조 점검

- 범위: `docs/PROJECT_RULES.md` §6.3 표, 미커밋 전수
- 금지: 표 없이 PASS, 「시험이라서」「여기만 씀」, 201줄+ 한 책임 우기기
- 산출물: [구조 점검 표](001-poc-spatial-fovea-region-scan-structure.md)
- 검증: 책임≥2·201줄+ 위반 0 (또는 잔여 이관)
- 보정 반영: `scan/off·on`, `scripts/poc.py`, `tests/` 접두 제거·`tests/scan`·`tests/bench/fovea`, `locale` 개별( `scan.py` 포함), CI `discover -p "*.py"`, 작업 문서 ≥201 → 구조 표 분리
- `tests/smoke.py`: 골격 스모크(제품 문서·패키지 import). 복구 유지.
- 삭제(이관): `scripts/bench_fovea_poc.py`→`scripts/poc.py`, `scan/order_*`→`off`·`on`, `locale/scan_policy.py`→`locale/scan.py`, `tests/test_*`→접두 제거·폴더화

#### 구조·잔여

- 표·미커밋 목록·삭제 근거: [structure 문서](001-poc-spatial-fovea-region-scan-structure.md)
- 잔여 이관: 없음

#### 반영 목록

- 작업 E 잔여 보정: SyntaxError·§6.1 이름·시험 접두·locale 개별
- 구조 표 → `001-poc-spatial-fovea-region-scan-structure.md` 이관(본문 ≥201 방지)
- CI: `unittest discover -s tests -p "*.py"`
- 독립 리뷰 PASS · §6.3 전수
- 상태 `done` · `docs/product/main.md`·`README.md` 동기 · PR [#1](https://github.com/devco-hyunha/fovea-scale-lock/pull/1)

## AC

1. Given 샘플·기본 설정, When 영역 Fovea 적용, Then 디버그에 중심·외곽 차이가 보이고 `sharp_radius_ratio`가 로그에 남는다.
2. Given 그리드·stride, When OFF 스캔, Then `scan_order`가 래스터로 남는다.
3. Given 동일 샘플, When ON과 OFF, Then `scan_order`가 다르고 비교 표에 둘 다 남는다.
4. Given 영역 로컬 bbox, When 역산, Then 축별 오차 ≤ 1px.
5. Given 동일 샘플·nano·CPU, When 균일 / Fovea·OFF / Fovea·ON, Then 탐지 개수·평균 신뢰도(및 GT 일치)와 예시 이미지가 남는다.
6. Given 커밋 후보, When 검사, Then `.pt`·대용량 영상 없음, Ultralytics 트리 미수정.
7. Given 산출물, When 구조 점검 표, Then §6.2·6.3 위반 0 (또는 승인 잔여만).

## 시험 계획

- A·C: 전처리·역산 단위 시험
- B: ON/OFF 순서 assert
- D: 소량 스모크 + 비교 표
- E: 구조 점검 표
- 시험 파일도 SRP (요구 혼재 금지)
- 실행: `PYTHONPATH=src python -I -m unittest discover -s tests -p "*.py" -v`

## 문서 영향

README, product, 본 문서, structure 문서

## 리스크

- foveate 분포 갭 → 반경·시그마 튜닝, 후속 P2
- 관심점 근사 ≠ 연결 영역 확장 → 후속 정렬
- 영역 수↑ 시 CPU 느림 → 샘플·그리드 축소 (성공 축은 비용 아님)

## DoD

AC·검증·리뷰 PASS·문서 연쇄·구조 점검 표 → `done`

## 승인

상태: done  
브랜치: `main`  
PR: [#1](https://github.com/devco-hyunha/fovea-scale-lock/pull/1)  
병합: 완료 (2026-12-03)
