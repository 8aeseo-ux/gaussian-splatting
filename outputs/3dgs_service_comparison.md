# Gaussian Splatting Service Comparison

작성일: 2026-07-09

## 핵심 결론

Polycam, Splatica, 4DV.ai는 모두 "촬영 데이터를 3D/공간 미디어로 바꾼다"는 점에서는 겹치지만, 제품의 중심은 다릅니다.

- Polycam: 개인/크리에이터/현장 기록용 범용 3D 캡처 서비스
- Splatica: 360 카메라 영상 기반의 공간 디지털 트윈 및 웹/VR/시뮬레이션 서비스
- 4DV.ai: 공개 정보 기준으로는 아직 구체 기능이 거의 공개되지 않은 비공개/초기 접근형 visual media 회사
- 현재 프로젝트: 상용 캡처 서비스보다 "웹에서 감각적으로 빨려 들어가는 카메라 경험을 설계하는 실험 도구"에 가깝게 발전시키는 것이 좋음

## 비교표

| 항목 | Polycam | Splatica | 4DV.ai | 현재 프로젝트 |
|---|---|---|---|---|
| 입력 방식 | 사진 세트 또는 영상 업로드. 공식 페이지는 PNG/JPG 20-200장, mp4 영상을 언급하고, Help 문서는 Basic 기준 Gaussian Splat 300장/5분 제한을 안내함 | Insta360/Antigravity 등 360 카메라 원본 영상, 특히 .INSV 업로드를 중심으로 설명 | 공개 웹에는 "future of visual media"와 Contact/Discord 정도만 있음. 입력 포맷 공개 부족 | mp4/MOV -> FFmpeg 프레임 추출 -> COLMAP -> gsplat/3DGS -> Spark/Three.js 웹 뷰어 |
| 촬영 방식 | 물체/공간을 여러 각도에서 선명하게 촬영. 완전한 루프, 70-75% 오버랩, 여러 높이, 균일한 조명 권장 | 360 카메라로 약 5분 내외 워크스루. 한 번 걸으며 360도 공간 커버리지 확보 | 확인 불가 | 일반 스마트폰 영상도 가능하지만, 카메라 이동/시차/정적 장면 품질에 크게 의존 |
| 결과물 | Polycam 웹/앱 뷰어, 편집, 공유, 다운로드. Gaussian Splat뿐 아니라 mesh 다운로드도 언급 | 웹 뷰어, 임베드, 프리셋 카메라 영상 렌더, .ply export, Isaac Sim/Omniverse/Unity/Unreal 연계 | 확인 불가 | 웹 브라우저에서 splat 파일 로드, 스크롤/슬라이더/자동 경로 등 커스텀 카메라 무빙 |
| 핵심 사용자 | 크리에이터, 3D 스캔 입문자, 아티스트, 부동산/AEC/리테일 등 현장 기록 사용자 | 360 카메라 사용자, 부동산/공간 투어, 산업 디지털 트윈, 로보틱스/Physical AI 데이터 사용자 | 미디어/영상 관련 B2B 또는 초기 사용자로 추정되지만 공개 정보 부족 | 작가/디자이너/미디어아트 프로토타입 제작자 |
| 사용 목적 | 빠른 3D 캡처, 공유, 포토리얼 재현, 간단한 편집 | 큰 공간을 자동으로 디지털 트윈화하고 웹/VR/시뮬레이션으로 활용 | 확인 불가 | "현실적인 3D 복원"보다 "비현실적인 카메라 체험/공간 감각" 실험 |
| 장점 | 접근성 좋음. 스마트폰 영상/사진으로 시작 가능. 결과 확인과 공유가 쉬움 | 360 영상에 특화되어 공간 전체 커버리지 강함. 자동 처리와 웹 공유/시뮬레이션 export 방향이 명확 | 공개 정보가 적지만, visual media 특화 회사로 보임 | 파이프라인과 렌더러를 직접 제어 가능. 실패/왜곡도 미학적으로 사용할 수 있음 |
| 단점 | 촬영 실패 시 뭉개짐, floaters, 긴 streak, shell 형태가 나올 수 있음. 세부 학습 파라미터 제어 어려움 | 360 카메라 의존도가 높고 상용 비용/플랫폼 의존성이 큼. 스마트폰 단일 영상에는 덜 맞음 | 비교 판단할 공개 자료가 부족함 | GPU 학습, COLMAP 실패, 촬영 가이드, 포맷 변환, 웹 최적화를 직접 해결해야 함 |

## 서비스와 현재 프로젝트의 겹치는 부분

1. 영상 또는 이미지에서 카메라 포즈/공간 구조를 추정한다.
2. Gaussian Splatting 계열 표현으로 포토리얼한 장면을 만든다.
3. 웹 브라우저에서 결과를 탐색하거나 공유한다.
4. 좋은 결과를 얻으려면 촬영 방식이 매우 중요하다.

즉, "영상 업로드 -> 3DGS 생성 -> 웹에서 보기"만 목표라면 Polycam/Splatica와 상당히 겹칩니다. 이 방향만으로는 상용 서비스가 이미 더 편합니다.

## 새롭게 발전시킬 수 있는 부분

### 1. 일반 3D 뷰어가 아니라 카메라 무빙 악기 만들기

상용 서비스는 대부분 "공간을 잘 보여주는 뷰어"입니다. 현재 프로젝트는 반대로 "공간을 이상하게 통과하는 카메라 경험"에 집중할 수 있습니다.

발전 방향:

- 스크롤/드래그/타임라인으로 빨려 들어가는 깊이감 제어
- 원본 카메라 경로와 가상의 터널 경로를 섞기
- 속도, FOV, roll, 왜곡, 잔상, motion blur를 UI로 조절
- 좋은 복원보다 "빨려 들어가는 영상성"을 우선하는 프리셋

### 2. 촬영 실패를 진단하고 예술적으로 재사용하기

Polycam 결과가 무너졌을 때 보통은 실패입니다. 하지만 이 프로젝트에서는 실패 원인을 시각화하고, 실패한 splat을 추상적 공간으로 사용할 수 있습니다.

발전 방향:

- COLMAP 등록률, 포인트 수, reprojection error를 자동 리포트
- "이 영상은 3D 복원용 / 추상 효과용 / 재촬영 권장"으로 분류
- shell, streak, floaters를 제거하거나 일부러 강조하는 모드

### 3. 스마트폰 영상 친화 파이프라인

Splatica는 360 카메라에 강하고, Polycam은 플랫폼 내부 처리에 강합니다. 현재 프로젝트는 iPhone MOV 같은 일반 영상에서 "어디까지 가능한지"를 실험하는 쪽으로 차별화할 수 있습니다.

발전 방향:

- FFmpeg 프레임 추출 FPS/해상도 자동 추천
- blur frame 제거
- portrait/rotation metadata 정리
- COLMAP 전처리 preset 제공
- RunPod 학습용 zip 자동 생성

### 4. 웹 작품 배포 포맷

상용 서비스의 결과물은 서비스 안에서 보기 좋지만, 작품 웹페이지로 섬세하게 연출하려면 제약이 생깁니다. Spark/Three.js 기반이면 화면 구성, 사운드, 인터랙션, 카메라 path를 전부 작품에 맞출 수 있습니다.

발전 방향:

- splat + 영상 + 사운드 + 텍스트 레이어 결합
- 자동 재생 영상 모드와 수동 스크롤 모드 전환
- 전시/포트폴리오용 단일 HTML export
- 모바일 브라우저용 저용량 splat 압축

## 추천 포지셔닝

"Polycam 대체 서비스"로 만들기보다는, 다음처럼 잡는 것이 더 강합니다.

> 스마트폰 영상으로 만든 Gaussian Splat 공간을 웹에서 비현실적인 카메라 무빙으로 재연출하는 미디어아트 프로토타입 도구

이 포지션이면 상용 서비스와 정면 경쟁하지 않고, 상용 서비스가 잘 만든 splat도 가져와서 더 실험적인 웹 경험으로 바꿀 수 있습니다.

## 다음 실험 순서

1. Polycam에서 가장 잘 나온 결과물을 .ply 또는 지원 포맷으로 export
2. Spark.js 뷰어에 로드
3. "원본 탐색" 모드와 "빨려 들어가기" 모드 분리
4. COLMAP/gsplat/RunPod 파이프라인은 같은 영상으로 별도 학습해 비교
5. 결과를 세 갈래로 비교: Polycam 결과, gsplat 결과, 웹 연출 결과

## 참고한 주요 출처

- Polycam Gaussian Splatting: https://poly.cam/tools/gaussian-splatting
- Polycam Object Mode Help: https://learn.poly.cam/hc/en-us/articles/27425185907348-How-to-Use-Object-Mode
- Splatica official site: https://splatica.com/
- 4DV.ai official site: https://www.4dv.ai/
- gsplat GitHub: https://github.com/nerfstudio-project/gsplat
- Spark GitHub: https://github.com/sparkjsdev/spark
- COLMAP docs: https://colmap.github.io/
