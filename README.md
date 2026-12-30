# 프랑스길찾기

파리 지하철을 처음 타는 사람이 겁내지 않고 타게 돕는 앱. 일본길찾기 · KORA(한국길찾기)와 같은 시리즈다.
길을 찾아 주는 앱은 많다. 이 앱은 눈앞의 일이 맞는지 답한다: 비추면 맞다, 아니다.

- 번들 ID: `com.leeo.francetransit`
- 아이콘: 삼색기의 파랑(#0055A4), 표시판은 빨강(#EF4135). `python3 scripts/make_app_icon.py` 로 다시 만든다
- 프로젝트: `xcodegen generate` (설정은 `project.yml` 에서 고친다)

## 앱이 답할 질문

1. 이 입구, 이 승강장이 맞나?
2. 이 열차를 타도 되나?
3. 여기서 내려도 되나? 갈아타야 하나, 그대로 가도 되나?
4. 잘못 탔으면 어떻게 돌아오나?

## 파리에서 헷갈리는 것 (확인 전)

- RER은 열차마다 서는 역이 달라요
- 같은 노선이 중간에 갈라져요
- 표는 나갈 때까지 갖고 있어야 해요
- 시내와 공항은 표가 달라요

위 목록은 조사로 확인하기 전의 가정이다. 만들기 전에 여행자 후기와 공식 안내로 확인한다.

## 지금 있는 것

- 길찾기: 출발 · 도착역을 고르면 가장 빠른 길과 덜 갈아타는 길. 구간마다 타도 되는 열차의 행선지를 말한다
- 노선: 노선마다 행선지 갈래를 골라 그 열차가 서는 역을 본다
- 지도: 실제 자리에 그은 노선도. 노선을 누르면 그 노선의 역이 보인다
- 정보: 앞으로 만들 기능, 의견 보내기, 자료 출처

시간은 역 사이 거리로 어림한 값이다. 요금, 카메라 확인, 실시간 운행은 아직 없다.

## 자료

`FranceTransit/Resources/network.json`. 출처: OpenStreetMap (ODbL). 메트로와 RER. 이름이 다른 환승역 묶음은 손으로 적었다: 확인 필요.
다시 만들기: `python3 scripts/make_network.py <받은 자료 폴더>` (스크립트 머리말에 받는 법이 있다).
화면 코드(`Data/` · `Features/`)는 세 나라 앱이 같고 `Data/City.swift` 만 다르다.

## 자료 이용 조건

- `FranceTransit/Resources/network.json` 은 OpenStreetMap 자료에서 뽑은 것입니다. © OpenStreetMap contributors.
- 이 파일은 [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 으로 제공합니다. 고쳐서 나누어 줄 때도 같은 조건을 따라 주세요. 자세한 것은 https://www.openstreetmap.org/copyright
- 앱과 소개 페이지에 OpenStreetMap 출처를 보입니다.
