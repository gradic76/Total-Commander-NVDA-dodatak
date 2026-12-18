# Blind Commander by Nemoviz

Total Commander용 JAWS 스크립트와 NVDA 추가 기능.

## 무엇인가

JAWS용 스크립트와 NVDA용 추가 기능으로, 화면 낭독기로 Total Commander를 완전히 사용할 수 있게 해 줍니다. Total Commander의 모든 인터페이스 언어와 기본 설정에서 작동하며, Total Commander의 설정을 바꾸지 않습니다.

스크립트와 추가 기능은 똑같이 작동하고 같은 키를 씁니다. 키가 다른 곳은 설명서에 화면 낭독기별로 따로 적혀 있습니다.

## 무엇을 제공하는가

- 파일 패널: 화살표 키는 항목 이름만 읽고, 나머지 정보는 Alt+1부터 Alt+9에 있습니다. 선택은 항상 들립니다.
- 폴더 탭, 탭 목록, 폴더 기록: 어느 탭에 있는지, 어디에 있는지 항상 알 수 있습니다.
- Total Commander 대화 상자: 질문과 확인은 열리자마자 들리며, 대화 상자 전체를 단축키 하나로 읽을 수 있습니다.
- 복사, 이동, 삭제: 요청할 때와 25초마다 진행 상황을 알려 주며, 퍼센트를 계속 읽지 않습니다.
- Lister (F3): 보기 모드, 검색, 파일 안의 위치.
- 내용으로 비교, 폴더 동기화, 일괄 이름변경: 읽을 수 있으며, 각각 결과 전체의 개요를 가상 창(Alt+Shift+V)에서 볼 수 있습니다.
- 이름이 없던 컨트롤에 이제 몇 가지 예외를 빼고 제 이름이 있습니다.

## 필요한 것

- Total Commander 11, 64비트. 스크립트와 추가 기능은 이 버전에서 만들어졌으며, 이전 버전은 사용자 책임입니다.
- JAWS: JAWS 2025 이상.
- NVDA: NVDA 2026.1 이상, 이전 버전은 사용자 책임입니다. 추가 기능은 32비트 Total Commander에서도 작동합니다.

## 설치

설치 프로그램은 JAWS, NVDA, Total Commander 권장 설정의 세 가지 체크 상자를 제공하며, 하나나 둘 또는 모두를 설치합니다. JAWS의 경우 설치된 JAWS 2025 이상 버전을 찾아 각 버전에 스크립트를 넣습니다. NVDA의 경우 추가 기능을 NVDA에 넘기고, NVDA가 일반적인 방법으로 설치합니다. 권장 설정은 선택 사항입니다. 먼저 변경 사항 목록을 보여 주며, 기존 설정 파일은 사본으로 저장됩니다.

NVDA: 이 추가 기능은 Total Commander용 다른 추가 기능과 함께 작동할 수 없습니다. 설치 전에 그것들을 끄거나 제거하십시오.

## 언어

화면 낭독기가 Total Commander에서 가져와 읽는 내용은 Total Commander의 언어를 따릅니다. 스크립트와 추가 기능 자체의 메시지는 21개 언어로 제공됩니다. Total Commander에 포함된 19개 언어와 크로아티아어, 세르비아어입니다.

- JAWS: 메시지 언어는 Quick Settings(Insert+V)에서 고릅니다.
- NVDA: 메시지는 NVDA의 언어를 따릅니다.

## 도움말

- JAWS: Insert+F1은 현재 위치에 대한 도움말, Insert+H는 스크립트 키 목록을 주고, Insert+F1을 빠르게 두 번 누르면 설명서 전체가 열립니다.
- NVDA: 추가 기능의 도움말은 추가 기능 관리에 있고, 키는 NVDA의 설정, 제스처 설정, Total Commander 범주에서 바꿉니다.

설명서 전체: [manual-ko.md](manual-ko.md).

## 연락하기

Total Commander 플러그인의 대화 상자는 대개 화면 낭독기가 스스로 읽는 일반 Windows 창입니다. 읽히지 않는 Total Commander나 플러그인의 부분을 발견하면 [연락해 주십시오](mailto:support@nemoviz.org).

## 만든 사람과 라이선스

디자인 및 프로젝트: Nemoguća vizija. 프로그래밍: Claude (Anthropic).

JAWS 스크립트: MIT 라이선스. NVDA 추가 기능: GPL-2.0 라이선스.
