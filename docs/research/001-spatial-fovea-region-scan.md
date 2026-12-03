# 리서치: 공간 Fovea 영역 스캔

상태: draft  
제품: [docs/product/main.md](../product/main.md)  
작업: [docs/tasks/001-poc-spatial-fovea-region-scan.md](../tasks/001-poc-spatial-fovea-region-scan.md)

## 한 줄

그리드 영역에 중심 선명·외곽 흐림을 넣고 영역을 옮겨 탐지한다. 탐지기는 Ultralytics를 수정하지 않고 입력만 foveate한다 (P1).

## 범위

- In: 그리드 → 영역 → 중심 선명/외곽 흐림 → 영역 이동 → 탐지·좌표 역산
- 목표: 동작·시각화 후 균일 대비 탐지 정확도 비교
- Out: 스케일 버킷·비용↓ 메인, 헤드 개조, SAHI 전타일 메인

## 갈래

| 갈래 | 대표 | 닮은 점 | 다른 점 | v1 |
|------|------|---------|---------|-----|
| 입력 래핑 | FOVEA ([arXiv:2108.12102](https://arxiv.org/abs/2108.12102), [ICCV 2021](https://openaccess.thecvf.com/content/ICCV2021/html/Thavamani_FOVEA_Foveated_Image_Magnification_for_Autonomous_Navigation_ICCV_2021_paper.html), [코드](https://github.com/tchittesh/fovea)) | 검출기 유지·좌표 복귀 | 워핑·saliency. 우리는 그리드+블러 | **채택(결합)** |
| 블러형 foveate | ICCE-Asia 2023 ([IEEE](https://doi.org/10.1109/icce-asia59966.2023.10326345)); ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7614542/)) | 중심 선명·외곽 흐림 | 주로 지연·오탐 | **채택(전처리)** |
| 로그 리샘플 + YOLO | [arXiv:1908.09000](https://arxiv.org/abs/1908.09000) | 중심 밀집 | 재학습 유리 보고 | 철학만 |
| 고정점 이동 | FOD ([arXiv:1408.0814](https://arxiv.org/abs/1408.0814)) | 시선 이동 | 구식 검출기 | **채택(스캔)** |
| 헤드·토큰 Fovea | FoveaDet ([arXiv:2611.15579](https://arxiv.org/abs/2611.15579)); FCL | 중심 집중 | 네트워크 개조 | **기각** |
| Coarse→Fine | AutoFocus ([arXiv:1812.01600](https://arxiv.org/abs/1812.01600)); QueryDet ([CVPR 2022](https://openaccess.thecvf.com/content/CVPR2022/html/Yang_QueryDet_Cascaded_Sparse_Query_for_Accelerating_High-Resolution_Small_Object_Detection_CVPR_2022_paper.html)) | 선택적 정밀 | crop/희소 피처 | 철학만 |
| 스케일·투패스 | DualRes / Two-Pass ([arXiv:2509.07928](https://arxiv.org/abs/2509.07928)) | 비용↓ | 프레임 해상도 정책 | **후속** |
| 전타일 | SAHI ([arXiv:2202.06934](https://arxiv.org/abs/2202.06934)) | 영역 이동 | 타일 안 균일 | **기각** |

## 수치 (논문 보고 · 우리 PC 재현 아님)

| 출처 | 요지 | 함의 |
|------|------|------|
| FOVEA | 소객체 AP 2× 이상, streaming AP 17.8→23.0, 연산 증가 거의 없음 | 전처리 래핑 |
| FoveaDet | FLOPs −65~92%, mAP +4.83p 예 | 헤드 개조 → 비채택 |
| arXiv:1908.09000 | 416→128 ~4× FPS, foveated 중심 recall ~92% vs 균일 축소 ~50% | 주변만 줄이면 중심 유지 |
| ICCE-Asia 2023 | 탐지 시간 최대 ~20%↓ | 블러+기성 YOLO |
| AutoFocus | 추론 ~2.5×, 픽셀 ~5×, mAP ~−1p | 선택적 정밀 |
| QueryDet | 고해상도 추론 ~3×(COCO) | Ultralytics 그대로와 거리 |
| FOD | 슬라이딩과 대등 정확도·연산 절감(구시대) | 영역 이동 |

## 탐지기

| 후보 | 내용 | v1 |
|------|------|-----|
| P1 | 마스크·블러 → predict → 좌표 역산 | **채택** |
| P2 | foveated 재학습 | 후속 |
| P3 | 헤드·백본 개조 | 기각 |

## 확장

| 항목 | v1 |
|------|-----|
| 선명 반경 | In |
| 선명 방향 우선 스캔 ON/OFF | In |
| 최소 2패스 | Out |
| 듀얼 그리드 토폴로지 | Out |
| 스케일 버킷·Lock | Out (이후) |

## 채택 / 기각 / 후속

- 채택: 그리드 영역 + 중심 선명·외곽 흐림 + 영역 이동, P1, 선명 반경, 우선 스캔 ON/OFF
- 기각: 헤드 개조, SAHI 전타일 메인, 스케일 버킷 메인, 최소 2패스
- 후속: 스케일·비용, P2, 듀얼 토폴로지, DirectML
