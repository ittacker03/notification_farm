## 게임 소개

Notification Farm, 줄여서 Noti Farm은 서울과학기술대학교의 학사 공지, 생활관 공지, 컴퓨터공학과의 학부 공지를 읽음으로써 씨앗(noti_seed)를 얻고 그 씨앗을 잔디에 심어서 돈(Coin)을 벌어서 상점에서 블럭을 구입, 그 블럭으로 자신이 원하는 대로 농장을 꾸며가는 게임입니다.

## 게임 목적

이 게임의 목적은 대학교의 공지사항에 대한 접근성을 높이기 위함입니다. 대부분의 대학생들이 공지사항을 읽어야 하는 필요성은 느끼고 있으나, 그 생각이 행동으로 잘 이어지지 않는다고 생각했고 게임이 그 점을 개선할 수 있다고 생각했습니다.

## 요구 사항

- Python 3.13
- Python 패키지: `pygame`, `requests`, `beautifulsoup4`
- 인터넷 연결 (공지사항을 가져올 때 필요)

## 설치 및 실행

저장소를 내려받거나 복제한 다음, 저장소 루트 디렉터리에서 실행합니다. 게임이 이미지와 폰트를 상대 경로로 불러오므로 `main.py`를 저장소 루트에서 실행해야 합니다.

### Windows (PowerShell)

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install pygame requests beautifulsoup4
.\.venv\Scripts\python.exe main.py
```

### macOS / Linux

```bash
python3.13 -m venv .venv
.venv/bin/python -m pip install pygame requests beautifulsoup4
.venv/bin/python main.py
```

## 데모 영상

유튜브 영상 : https://youtu.be/k7bpcEhdMKQ
(영상의 fps이 매우 낮게 녹화되어 실제 게임 플레이보다 느리게 보입니다. 실제 게임은 60fps로 부드럽게 동작합니다.)

## 게임 플레이 흐름

**초기 화면**

![초기 화면](./demo_screenshot/1_initial.png)

**상점 블록을 좌클릭해 상점 창 열기**

![상점 블럭 좌클릭하여 상점 창 열기](./demo_screenshot/2_open_store.png)

**`I`를 눌러 인벤토리 열기**

![키보드 I를 눌러 유저 아이템 창 열기](./demo_screenshot/3_open_useritem.png)

**상점에서 공지 블록 구매**

![상점 창에서 블럭을 좌클릭하여 블럭 구매](./demo_screenshot/4_buy_item.png)

**인벤토리에서 설치할 블록을 좌클릭하여 선택 (파란 외곽선으로 표시됨)**

![유저 아이템 창에서 블럭을 좌클릭하여 설치할 블럭 선택](./demo_screenshot/5_select_item.png)

**`Space`를 눌러 학사 공지 블록 설치**

![스페이스바를 눌러 선택한 블럭 설치](./demo_screenshot/6_set_block.png)

**학사 공지 블록을 좌클릭해 공지 창 열기**

![학사 공지 블럭을 좌클릭하여 학사 공지 창 열기](./demo_screenshot/7_open_notice.png)

**공지 제목을 클릭해 원문을 열고 `noti_seed` 5개 획득**

![학사 공지 창의 공지 타이틀을 클릭하여 브라우저에서 공지 원문 열기](./demo_screenshot/8_click_notice.png)

**`P`를 눌러 잔디 블록에 `noti_seed` 심기**

![키보드 P를 눌러 잔디 블럭에 noti_seed 심기](./demo_screenshot/9_plant_seed.png)

**시간이 지나면 `noti_seed`가 자라 코인이 됨**

![기다리면 noti_seed가 성장하여 coin이 됨](./demo_screenshot/10_waiting.png)

**코인을 클릭해 획득**

![코인을 클릭하여 획득](./demo_screenshot/11_reaping.png)

**획득한 코인으로 상점에서 유료 블록 구매**

![얻은 코인을 이용하여 유료 블럭을 상점에서 구매](./demo_screenshot/12_buy_item2.png)

**구매한 블록으로 농장 꾸미기**

![구매한 블록으로 농장을 꾸미기](./demo_screenshot/13_set_block2.png)


## 주요 기능

**블록 건축**: 블록을 선택해 맵에 설치하고, 제거 가능한 블록을 회수해 인벤토리에 넣습니다. 게임 시작 시 생성되는 5x5 초기 블록은 파괴할 수 없습니다.

![블록 건축](./demo_screenshot/main_func1.gif)

**씨앗 심기와 재배**: 잔디 블록에 씨앗(noti_seed)을 심으면 성장 단계가 자동으로 진행됩니다. 다 자란 씨앗 블록을 클릭하면 코인을 얻고 잔디로 돌아갑니다.

![씨앗 심기와 재배](./demo_screenshot/main_func2.gif)

**아이템 상점**: 코인을 사용해 장식·건축 블록과 공지 창을 여는 메소드 블록을 구매합니다.

![아이템 상점](./demo_screenshot/main_func3.gif)

**공지사항 확인**: 학사 공지, 생활관 공지, 컴퓨터공학과 학부 공지를 목록으로 보고, 항목을 클릭해 원문 페이지를 엽니다. 한 번 읽은 공지는 다시 읽어도 씨앗을 얻을 수 없습니다.

![공지사항 확인](./demo_screenshot/main_func4.gif)

**게임 상태 저장**: 플레이어, 맵 블록, 인벤토리와 공지 읽음 상태를 `data/`의 JSON 파일에 저장합니다.

![게임 상태 저장](./demo_screenshot/main_func5.gif)

**창 조작**: 유저 아이템 창과 상점 창, 공지 창을 클릭하고 드래그하여 이동시키고 화살표 버튼을 눌러 페이지를 넘길 수 있습니다.

![창 조작](./demo_screenshot/main_func6.gif)

## 조작 방법

| 입력 | 동작 |
| --- | --- |
| `W` / `A` / `S` / `D` | 캐릭터를 위 / 왼쪽 / 아래 / 오른쪽으로 이동 |
| `Space` | 선택한 아이템 블록을 플레이어가 바라보는 인접 위치에 설치 |
| `P` | 플레이어가 서 있는 칸의 잔디 블록에 씨앗 심기 (씨앗 1개 사용) |
| `R` | 플레이어 앞의 제거 가능한 블록 회수 |
| `I` | 사용자 인벤토리 열기 |
| `M` | 열린 창을 화면 중앙으로 이동 |
| 마우스 왼쪽 클릭 | 메소드 블록 (ex. 공지 블록) 실행 시키기, 창·아이템 선택 |
| 마우스 왼쪽 클릭 후 드래그 | 창 이동 |

## 블록 종류
| 이미지 | 블록 이름 | 종류 | 설명 |
| --- | --- | --- | --- |
| <img src="./pictures/grass_block.png" width="48" alt="잔디 블록"> | 잔디 블록 | 일반 블록 | noti_seed를 심을 수 있음 |
| <img src="./pictures/stone_block.png" width="48" alt="돌 블록"> | 돌 블록 | 일반 블록 | - |
| <img src="./pictures/wood_block.png" width="48" alt="나무 블록"> | 나무 블록 | 일반 블록 | - |
| <img src="./pictures/wood_planks_block.png" width="48" alt="나무 판자 블록"> | 나무 판자 블록 | 일반 블록 | - |
| <img src="./pictures/sand_block.png" width="48" alt="모래 블록"> | 모래 블록 | 일반 블록 | - |
| <img src="./pictures/brick_block.png" width="48" alt="벽돌 블록"> | 벽돌 블록 | 일반 블록 | - |
| <img src="./pictures/concrete_blue_block.png" width="48" alt="파란 콘크리트 블록"> | 파란 콘크리트 블록 | 일반 블록 | - |
| <img src="./pictures/concrete_green_block.png" width="48" alt="초록 콘크리트 블록"> | 초록 콘크리트 블록 | 일반 블록 | - |
| <img src="./pictures/concrete_red_block.png" width="48" alt="빨간 콘크리트 블록"> | 빨간 콘크리트 블록 | 일반 블록 | - |
| <img src="./pictures/concrete_yellow_block.png" width="48" alt="노란 콘크리트 블록"> | 노란 콘크리트 블록 | 일반 블록 | - |
| <img src="./pictures/mystic_amethyst_block.png" width="48" alt="신비한 자수정 블록"> | 신비한 자수정 블록 | 일반 블록 | - |
| <img src="./pictures/mystic_rune_block.png" width="48" alt="신비한 룬 블록"> | 신비한 룬 블록 | 일반 블록 | - |
| <img src="./pictures/mystic_starlit_block.png" width="48" alt="신비한 별빛 블록"> | 신비한 별빛 블록 | 일반 블록 | - |
| <img src="./pictures/noti_block.png" width="48" alt="학사 공지 블록"> | 학사 공지 블록 | 메소드 블록 | 클릭하면 서울과학기술대학교 학사 공지 창을 엽니다. |
| <img src="./pictures/dormitory_block.png" width="48" alt="생활관 공지 블록"> | 생활관 공지 블록 | 메소드 블록 | 클릭하면 서울과학기술대학교 생활관 공지 창을 엽니다. |
| <img src="./pictures/csnotice_block.png" width="48" alt="컴퓨터공학과 공지 블록"> | 컴퓨터공학과 공지 블록 | 메소드 블록 | 클릭하면 컴퓨터공학과 공지 창을 엽니다. |
| <img src="./pictures/store_block.png" width="48" alt="상점 블록"> | 상점 블록 | 메소드 블록 | 클릭하면 아이템 상점을 엽니다. |
| <img src="./pictures/noti_seed_planted.png" width="48" alt="심은 씨앗 블록"> | 심은 씨앗 블록 | 메소드 블록 | 3초 후 성장 중인 씨앗 블록으로 바뀝니다. |
| <img src="./pictures/noti_seed_growing.png" width="48" alt="성장 중인 씨앗 블록"> | 성장 중인 씨앗 블록 | 메소드 블록 | 3초 후 다 자란 씨앗 블록으로 바뀝니다. |
| <img src="./pictures/noti_seed_grown.png" width="48" alt="다 자란 씨앗 블록"> | 다 자란 씨앗 블록 | 메소드 블록 | 클릭하면 코인 5개를 얻고 잔디 블록으로 돌아갑니다. |

## 블록 설치/제거 규칙
**한 칸 앞 설치/제거**: 플레이어가 바라보는 방향으로 한 칸 앞의 위치에만 블록을 설치할 수 있습니다.

**블록 쌓기**: 블록을 위로 쌓을 수 있습니다. 단 메소드 블럭 (공지 블록, 상점 블록, 씨앗 블록 등)은 오직 지면 위에만 설치할 수 있습니다. (지면을 layer=0이라고 할 때 오직 layer=1에만 설치 가능)

![블록 쌓기](./demo_screenshot/block_rule1.gif)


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

## 클래스별 역할

- `Block`: 게임 맵에 배치되는 블록의 위치, 이미지, 레이어와 파괴 가능 여부를 관리합니다.
- `Method_Block`: 실행할 동작을 호출하거나 설정된 시간 뒤 자동 실행합니다.
- `BlockManager`: 블록 목록을 관리하고, 블록 정렬·그리기·갱신을 담당합니다.
- `Player`: 게임 캐릭터의 위치, 방향과 이미지를 관리하고 화면에 그립니다.
- `User`: 플레이어의 `noti_seed`와 `coin` 수량을 관리합니다.
- `Window`: 제목과 닫기 버튼이 있는 기본 창을 그립니다.
- `Item_Window`: 창 안에 아이템을 배치하고 페이지 단위로 표시합니다.
- `User_Item_Window`: 창에서 사용자 인벤토리의 아이템 수량과 선택 상태를 관리합니다.
- `Store_Item_Window`: 창에서 상점 아이템과 가격을 표시합니다.
- `STnotice_Window`: 서울과학기술대학교 학사 공지를 표시합니다.
- `Dormitory_Window`: 서울과학기술대학교 생활관 공지를 표시합니다.
- `CSnotice_Window`: 컴퓨터공학과 공지를 표시합니다.
- `WindowManager`: 열린 창 목록을 관리하고, 창을 그리거나 이동·정렬합니다.
- `Web_Crawler`: 공지 페이지의 HTML을 가져와 파싱하는 크롤러의 기본 클래스입니다.
- `STnotice_Crawler`: 학사 공지를 가져와 목록으로 정리합니다.
- `Dormitory_Crawler`: 생활관 공지를 가져와 목록으로 정리합니다.
- `CSnotice_Crawler`: 컴퓨터공학과 공지를 가져와 목록으로 정리합니다.

## 클래스 상속 관계

```mermaid
classDiagram
    direction TB

    Player <|-- User
    Block <|-- Method_Block

    Window <|-- Item_Window
    Item_Window <|-- User_Item_Window
    Item_Window <|-- Store_Item_Window
    Window <|-- STnotice_Window
    Window <|-- Dormitory_Window
    Window <|-- CSnotice_Window

    Web_Crawler <|-- STnotice_Crawler
    Web_Crawler <|-- Dormitory_Crawler
    Web_Crawler <|-- CSnotice_Crawler
```

## 저장 및 로드 데이터

게임 상태는 종료할 때 다음 파일에 저장되고, 종료 후 다시 실행하면 해당 파일을 불러와 이어서 플레이합니다.

- `data/player_data.json`: 플레이어 위치, 방향, noti_seed과 coin 수량
- `data/block_data.json`: 맵에 설치된 일반 블록과 메소드 블록
- `data/useritem_window_data.json`: 사용자 인벤토리와 아이템 수량
- `data/stnotice_window_data.json`: 학사 공지 창의 페이지 및 읽음 상태
- `data/dormitory_window_data.json`: 생활관 공지 창의 페이지 및 읽음 상태
- `data/csnotice_window_data.json`: 컴퓨터공학과 공지 창의 페이지 및 읽음 상태

게임 진행 상황을 초기화하려면 게임을 종료한 뒤 모든 JSON 파일의 내용들을 삭제하면 됩니다.

## 라이선스 및 저작권

이 저장소의 **프로젝트 소스 코드**는 [MIT License](./LICENSE)에 따라 배포됩니다. 저장소에 포함된 이미지, 글꼴 및 기타 제3자 자료는 MIT License에 자동으로 포함되지 않으며, 각 저작권자와 원래 라이선스의 조건을 따라야 합니다.

`pictures/sky.jpg`의 출처 정보는 [pictures/COPYRIGHT.md](./pictures/COPYRIGHT.md)에 기록되어 있습니다.

폰트는 네이버의 나눔글꼴을 사용하며, [font/COPYRIGHT.md](./font/COPYRIGHT.md)에 기록된 라이선스 조건을 따라야 합니다.

플레이어 및 블록 이미지는 Claude를 활용해 생성했습니다.