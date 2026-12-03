# Fovea Scale Lock — 제품 방향

상태: planned  
리서치: [docs/research/001-spatial-fovea-region-scan.md](../research/001-spatial-fovea-region-scan.md)  
작업: [docs/tasks/001-poc-spatial-fovea-region-scan.md](../tasks/001-poc-spatial-fovea-region-scan.md)  
규칙: [docs/PROJECT_RULES.md](../PROJECT_RULES.md)

## 1. 왜

일반 객체 탐지는 화면 전체를 같은 선명도로 본다. 사람 시각은 보는 곳은 선명하고 주변은 흐리며, 관심이 옮기면 초점이 따라간다.

그리드로 영역을 나누고, 영역 안은 **중심 선명·외곽 흐림**, 그 영역을 **옮겨 가며** 확인·탐지한다.  
목표는 이 방식이 균일 해상도보다 **탐지가 나은지**를 숫자와 예시로 보는 것이다. 해상도 버킷으로 비용만 줄이는 길은 이후 트랙이다.

## 2. 무엇

저장소 이름 **Fovea Scale Lock**은 유지한다. v1 본체는 **공간 Fovea 영역 스캔**이다. Scale(이산 해상도 버킷·Resolution Lock)은 이름·후속 트랙만.

```text
입력 → 그리드 → 여러 칸을 한 영역으로 잡음
    → 영역 안: 중심 선명 / 외곽 흐림 (선명 반경)
    → 영역 이동 스캔 (기본 순서 / 선명 방향 우선)
    → Ultralytics nano 미수정 호출 (입력만 foveate) → 좌표 역산
```

## 3. 하게 할지 (v1)

- 동일 PC·CPU·동일 nano로 **균일 탐지**와 **Fovea 영역 스캔**을 비교한다.
- 동작·시각화(영역·선명/흐림·이동 경로)를 먼저 확인한다.
- 최종 축: 균일 대비 **탐지 지표·예시 이미지**.
- **선명 방향 우선 스캔 ON/OFF**를 같은 샘플에서 비교한다.
- 소량 샘플·짧은 클립으로 PoC한다.

## 4. 환경·제약

| 항목 | 값 |
|------|-----|
| OS | Windows 11 (빌드 26300) |
| CPU | AMD Ryzen AI MAX+ 395 (16C/32T) |
| RAM | 약 47.6 GB |
| GPU | AMD Radeon 8060S (공유 메모리 약 16 GB 보고) |
| CUDA | 없음 |
| Python | 3.12.10 |
| PyTorch | 2.15.0+cpu |
| 기타 | ultralytics, opencv-python |

1. 추론 `device=cpu`.
2. 탐지기: Ultralytics nano **미수정** + 입력 foveate (P1).
3. CUDA·TensorRT를 성공 조건으로 두지 않는다.
4. DirectML 등은 후속.
5. foveated 재학습(P2)·헤드 개조(P3)는 v1에서 하지 않는다.

## 5. 관련 기술

갈래·수치·채택 근거: [research/001](../research/001-spatial-fovea-region-scan.md).

한 줄: **공간 Fovea 영역 스캔 + P1**. Scale 버킷·최소 2패스·듀얼 그리드 토폴로지·SAHI 전타일·헤드 개조는 v1이 아니다.

## 6. 이번에 안 함 (Out)

- 이산 스케일 버킷 Probe / Resolution Lock (이후 비용 트랙)
- 최소 2패스(저해상도 전체 → foveate)
- 듀얼 그리드 토폴로지
- P2 재학습, P3 헤드·백본 개조
- Rust / ONNX / PyO3, SAHI 전타일 메인, CUDA/TensorRT 필수
- 악천후 강건성을 수치 없이 단정

## 7. 성공하면

1. 영역 이동 + 중심 선명/외곽 흐림 + 선명 반경이 시각·로그로 재현된다.
2. 균일 대비 탐지 지표·예시가 표로 남는다.
3. 선명 방향 우선 스캔 ON/OFF 비교가 남는다.

구체 조건: [tasks/001](../tasks/001-poc-spatial-fovea-region-scan.md) AC.

## 8. 가정

- OpenCV 전처리 + nano CPU로 비교가 가능하다.
- 실험 기본값·관심점·지표 정의는 작업 001에 둔다. 숫자는 튜닝 가능.
