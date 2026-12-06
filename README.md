## 게임 소개

Notification Farm, 줄여서 Noti Farm은 서울과학기술대학교의 학사 공지, 생활관 공지, 컴퓨터공학과의 학부 공지를 읽음으로써 씨앗(noti_seed)를 얻고 그 씨앗을 잔디에 심어서 돈(Coin)을 벌어서 상점에서 블럭을 구입, 그 블럭으로 자신이 원하는 대로 농장을 꾸며가는 게임입니다.

이 게임을 목적 이유는 대학교의 공지사항에 대한 접근성을 높이기 위함입니다. 대부분의 대학생들이 공지사항을 읽어야 하는 필요성은 느끼고 있으나, 그 생각이 행동으로 잘 이어지지 않는다고 생각했고 게임이 그 점을 개선할 수 있다고 생각했습니다.

## 데모 영상

[![Notification Farm 데모 영상](https://img.youtube.com/vi/CJodcO0dOfI/0.jpg)](https://www.youtube.com/watch?v=CJodcO0dOfI)
클릭하여 시청

## 데모 스크린샷
초기 화면
![초기 화면](./demo_screenshot/1_initial.png)

상점 블럭 좌클릭하여 상점 창 열기
![상점 블럭 좌클릭하여 상점 창 열기](./demo_screenshot/2_open_store.png)

키보드 `I`를 눌러 유저 아이템 창 열기
![키보드 I를 눌러 유저 아이템 창 열기](./demo_screenshot/3_open_useritem.png)

상점 창에서 블럭을 좌클릭하여 공지 블럭 구매
![상점 창에서 블럭을 좌클릭하여 블럭 구매](./demo_screenshot/4_buy_item.png)

유저 아이템 창에서 블럭을 좌클릭하여 설치할 블럭 선택 (파란 외곽선으로 표시됨)
![유저 아이템 창에서 블럭을 좌클릭하여 설치할 블럭 선택](./demo_screenshot/5_select_item.png)

스페이스바를 눌러 선택한 블럭 설치 (설치한 블럭은 학사 공지 블럭)
![스페이스바를 눌러 선택한 블럭 설치](./demo_screenshot/6_set_block.png)

학사 공지 블럭을 좌클릭하여 학사 공지 창 열기
![학사 공지 블럭을 좌클릭하여 학사 공지 창 열기](./demo_screenshot/7_open_notice.png)

학사 공지 창의 공지 타이틀을 클릭하여 브라우저에서 공지 원문 열기 -> noti_seed 5개 획득
![학사 공지 창의 공지 타이틀을 클릭하여 브라우저에서 공지 원문 열기](./demo_screenshot/8_click_notice.png)

키보드 `P`를 눌러 잔디 블럭에 noti_seed 심기 (발 밑에 씨앗이 심어짐)
![키보드 P를 눌러 잔디 블럭에 noti_seed 심기](./demo_screenshot/9_plant_seed.png)

기다리면 noti_seed가 성장하여 coin이 됨
![기다리면 noti_seed가 성장하여 coin이 됨](./demo_screenshot/10_waiting.png)

코인을 클릭하여 획득
![코인을 클릭하여 획득](./demo_screenshot/11_reaping.png)

얻은 코인을 이용하여 유료 블럭을 상점에서 구매
![얻은 코인을 이용하여 유료 블럭을 상점에서 구매](./demo_screenshot/12_buy_item2.png)

구매한 블록으로 농장을 꾸미기
![구매한 블록으로 농장을 꾸미기](./demo_screenshot/13_set_block2.png)


## 주요 기능

- **탐험과 블록 건축**: 블록을 선택해 맵에 설치하고, 제거 가능한 블록을 회수해 인벤토리에 넣습니다. 게임 시작 시 생성되는 5x5 초기 블록은 파괴할 수 없습니다.
- **씨앗 재배와 보상**: 잔디 블록에 씨앗을 심으면 성장 단계가 자동으로 진행됩니다. 다 자란 씨앗 블록을 클릭하면 코인을 얻고 잔디로 돌아갑니다.
- **아이템 상점**: 코인을 사용해 장식·건축 블록과 공지 창을 여는 메소드 블록을 구매합니다.
- **공지사항 확인**: 대학 본부, 생활관, 컴퓨터공학과 공지를 목록으로 보고, 항목을 클릭해 원문 페이지를 엽니다.
- **게임 상태 저장**: 플레이어, 맵 블록, 인벤토리와 공지 읽음 상태를 `data/`의 JSON 파일에 저장합니다.
- **창 조작**: 인벤토리와 상점, 공지 창을 이동하고 페이지를 넘길 수 있습니다.

## 요구 사항

- Python 3.13
- 인터넷 연결 (공지사항을 가져올 때 필요)
- Python 패키지: `pygame`, `requests`, `beautifulsoup4`

## 설치 및 실행

저장소를 내려받거나 복제한 다음, 저장소 루트 디렉터리에서 실행합니다. 게임이 이미지와 폰트를 상대 경로로 불러오므로 `main.py`를 저장소 루트에서 실행해야 합니다.

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install pygame requests beautifulsoup4
.\.venv\Scripts\python.exe main.py
```

### macOS / Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install pygame requests beautifulsoup4
.venv/bin/python main.py
```

게임 창을 닫으면 저장된 게임 상태가 `data/`의 JSON 파일에 기록됩니다. 다음 실행 때 이 파일들을 불러와 이어서 플레이합니다.

## 조작 방법

| 입력 | 동작 |
| --- | --- |
| `W` / `A` / `S` / `D` | 위 / 왼쪽 / 아래 / 오른쪽으로 이동 |
| `Space` | 선택한 아이템 블록을 플레이어가 바라보는 인접 위치에 설치 |
| `P` | 플레이어가 서 있는 칸의 잔디 블록에 씨앗 심기 (씨앗 1개 사용) |
| `R` | 플레이어 앞의 제거 가능한 블록 회수 |
| `I` | 사용자 인벤토리 열기 |
| `M` | 열린 창을 화면 중앙으로 이동 |
| 마우스 왼쪽 클릭 | 메소드 블록 실행 시키기, 창·아이템 선택, 공지 열기 |

인벤토리나 상점 창에서는 좌우 화살표 버튼으로 페이지를 변경합니다. 창 내부에서 마우스 왼쪽 버튼을 누른 채 드래그하면 창을 이동할 수 있습니다.

## 게임 진행

1. `I`를 눌러 인벤토리를 열고 블록을 선택합니다.
2. `W`, `A`, `S`, `D`로 이동한 뒤 `Space`를 눌러 선택한 블록을 설치합니다. 블록은 인접한 위치에 설치되며, 메소드 블록은 레이어 0 블록 위에 설치할 수 있습니다.
3. 잔디 위에서 `P`를 눌러 씨앗을 심습니다. 씨앗은 일정 시간이 지나면 성장하며, 다 자란 씨앗 블록을 클릭하면 코인 5개를 얻습니다.
4. 상점에서 코인을 사용해 블록을 구매합니다. 공지 블록을 맵에 설치한 뒤 클릭하면 해당 공지 창을 열 수 있습니다.
5. 처음 읽는 서울과기대 학사 공지를 클릭하면 알림 씨앗 5개를 얻습니다. 공지 제목을 클릭하면 기본 브라우저에서 원문이 열립니다.

## 공지사항 출처

공지 목록은 실행 중 해당 웹사이트에서 실시간으로 가져옵니다.

- [서울과학기술대학교 학사 공지](https://www.seoultech.ac.kr/service/info/matters/)
- [서울과학기술대학교 생활관 공지](https://housing.seoultech.ac.kr/community/notice)
- [서울과학기술대학교 컴퓨터공학과 공지](https://computer.seoultech.ac.kr/info/notice)

## 프로젝트 구조

```text
notification_farm/
├── main.py                 # 게임 초기화, 입력 처리, 메인 루프
├── blocks.py               # 블록·메소드 블록과 블록 저장/불러오기
├── player.py               # 플레이어, 재화와 플레이어 저장/불러오기
├── window.py               # 인벤토리·상점·공지 창과 창 상태 저장/불러오기
├── web_crawler.py           # 공지사항 크롤러
├── data/                    # 플레이어·블록·창 상태 JSON
├── pictures/                # 게임 배경, 플레이어와 블록 이미지
└── font/                    # 게임에서 사용하는 글꼴
```

## 저장 데이터

게임 상태는 종료할 때 다음 파일에 저장됩니다.

- `data/player_data.json`: 플레이어 위치, 방향, 알림 씨앗과 코인
- `data/block_data.json`: 맵에 설치된 일반 블록과 메소드 블록
- `data/useritem_window_data.json`: 사용자 인벤토리와 아이템 수량
- `data/*notice_window_data.json`: 공지 창의 페이지 및 읽음 상태

게임 진행 상황을 초기화하려면 게임을 종료한 뒤 해당 JSON 파일을 백업하고 초기화해야 합니다. 파일을 직접 수정할 경우 JSON 형식을 유지하세요.

## 라이선스 및 저작권

이 저장소의 **프로젝트 소스 코드**는 [MIT License](./LICENSE)에 따라 배포됩니다. 저장소에 포함된 이미지, 글꼴 및 기타 제3자 자료는 MIT License에 자동으로 포함되지 않으며, 각 저작권자와 원래 라이선스의 조건을 따라야 합니다.

`pictures/sky.jpg`의 출처 정보는 [pictures/copyright.txt](./pictures/copyright.txt)에 기록되어 있습니다. 제3자 에셋을 사용하거나 재배포하기 전에 해당 에셋의 이용 조건을 확인하세요.
