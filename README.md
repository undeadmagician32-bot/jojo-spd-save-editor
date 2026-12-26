**English** | [한국어](#korean)

# JoJo's Bizarre Dungeon Save Editor (죠기던 세이브 에디터)

An unofficial Windows editor for `game.dat` from JoJo’s Bizarre Dungeon (죠기던), a Shattered Pixel Dungeon mod. The steps below assume BlueStacks. Run `spd_editor_en.pyw` for the English interface or `spd_editor.pyw` for Korean.

![Editor screen](docs/screenshot.png)

## Features
- Edit health, strength, level, gold and alchemical energy
- Edit upgrade level, quantity, curse and enchantment/glyph of equipment and bag items
- Search, add and delete items, create bags, edit item JSON
- Shows used and maximum slots for each bag and blocks adding to a full one

## New to GitHub? Download here
You do not need an account for a public repository.

1. Open the [latest release](../../releases/latest).
2. Under **Assets**, click `SPD_Editor_v1.6.1.zip`. (“Source code” is not what you need.)
3. In your Downloads folder, right-click the ZIP and choose **Extract All**.
4. Open the extracted folder and follow the steps below.

## Requirements
- Python 3 ([python.org](https://www.python.org/downloads/)). If the installer offers to add it to PATH, select that.
- BlueStacks with root access and a root-capable file manager (such as MT Manager)

## Usage
1. **Close the game completely.**
2. Copy `game.dat` from the folder below to the BlueStacks shared folder. Keep an original copy on your PC.
   `/data/data/com.shatteredpixel.shatteredpixeldungeon7/files/game1/`
3. Download and extract the program (see “New to GitHub?” above).
4. Double-click `spd_editor_en.pyw`.
5. Click **Open save**, make your changes, then click **Save**. The original is kept as `game.dat.bak`.
6. With the game still closed, copy the edited `game.dat` over the existing one. **Overwrite it; do not delete the old file first.**
7. Start the game and check that the save loads and saves normally. If it does, you are done.

### If the game cannot read the save
The file’s owner or permissions may have changed. In the file manager, make the owner, group and permissions of `game.dat` match `depth1.dat`. Or put the edited file in the shared folder and run this in a terminal:

```sh
su
F=/data/data/com.shatteredpixel.shatteredpixeldungeon7/files/game1
cp $F/game.dat $F/game.dat.old
cat /sdcard/Windows/BstSharedFolder/game.dat > $F/game.dat
chown $(stat -c %u:%g $F/depth1.dat) $F/game.dat
chmod $(stat -c %a $F/depth1.dat) $F/game.dat
restorecon $F/game.dat
```

Change `game1` for other slots. The shared folder path may differ on your setup.

## Build an exe (optional)
Run `make_exe.py` while connected to the internet. It creates `dist/SPD_Editor.exe`.

## Troubleshooting
| Problem | What to check |
|---|---|
| Double-clicking does nothing | Python is installed. Run `python spd_editor_en.pyw` in Command Prompt |
| The game cannot read the save | Restore your backup, then check the file name, permissions and that the files belong to the same run |
| Changes do not appear | The game was closed and the slot number is right |

## Caution
- Always back up. Not every item and value has been tested in the game.
- Very large values can cause game errors.
- Item names and icons were extracted from one APK version and may differ in others. The English version shows the internal class name followed by the mod’s Korean name.

## Credits and license
[Shattered Pixel Dungeon](https://github.com/00-Evan/shattered-pixel-dungeon) is a GPL-3.0 project. The UI layout follows [SPUD](https://github.com/Infinixius/spud). Rights to item names and icons belong to their respective creators. This tool is not affiliated with the game’s makers.

---

<a id="korean"></a>

# 죠기던 세이브 에디터 (죠죠의 기묘한 던전)

Shattered Pixel Dungeon 모드 ‘죠죠의 기묘한 던전(죠기던)’의 `game.dat`를 고치는 비공식 Windows용 에디터입니다. BlueStacks 사용을 기준으로 설명합니다.

![에디터 화면](docs/screenshot.png)

## 할 수 있는 것
- 체력, 힘, 레벨, 골드, 연금 에너지 수정
- 장비와 가방 아이템의 강화, 개수, 저주, 인챈트·상형문자 수정
- 아이템 검색·추가·삭제, 가방 만들기, JSON 직접 편집
- 가방별 사용 칸과 최대 칸 표시, 가득 차면 추가 차단

## GitHub가 처음이라면 여기서 내려받기
공개 저장소라면 계정이 없어도 됩니다.

1. [최신 릴리스](../../releases/latest)를 엽니다.
2. **Assets** 아래의 `SPD_Editor_v1.6.1.zip`을 누릅니다. (“Source code”는 받지 않아도 됩니다.)
3. 다운로드 폴더에서 ZIP을 마우스 오른쪽 버튼으로 누르고 **압축 풀기**를 선택합니다.
4. 압축을 푼 폴더를 열고 아래 순서를 따릅니다.

## 준비물
- Python 3 ([python.org](https://www.python.org/downloads/)). 설치할 때 PATH 추가 항목이 보이면 선택하세요.
- 루트 권한을 켠 BlueStacks와 루트 지원 파일 관리자(예: MT Manager)

## 사용법
1. 게임을 **완전히 종료**합니다.
2. 아래 폴더에서 `game.dat`를 BlueStacks 공유 폴더로 복사합니다. 원본은 PC에 따로 보관하세요.
   `/data/data/com.shatteredpixel.shatteredpixeldungeon7/files/game1/`
3. 프로그램을 내려받아 압축을 풉니다(위의 “GitHub가 처음이라면” 참고).
4. `spd_editor.pyw`를 더블클릭합니다.
5. **세이브 열기 → 수정 → 저장**합니다. 원본은 `game.dat.bak`으로 남습니다.
6. 게임이 종료된 상태에서 수정한 `game.dat`를 기존 파일에 덮어씁니다. **기존 파일을 먼저 지우지 말고 덮어쓰세요.**
7. 게임을 켜서 세이브가 정상으로 열리고 저장되는지 확인합니다. 문제없으면 끝입니다.

### 게임이 세이브를 못 읽을 때
파일의 소유자나 권한이 바뀌었을 수 있습니다. 파일 관리자에서 `game.dat`의 소유자, 그룹, 권한을 `depth1.dat`와 똑같이 맞추세요. 또는 수정한 파일을 공유 폴더에 넣고 터미널에서 실행합니다.

```sh
su
F=/data/data/com.shatteredpixel.shatteredpixeldungeon7/files/game1
cp $F/game.dat $F/game.dat.old
cat /sdcard/Windows/BstSharedFolder/game.dat > $F/game.dat
chown $(stat -c %u:%g $F/depth1.dat) $F/game.dat
chmod $(stat -c %a $F/depth1.dat) $F/game.dat
restorecon $F/game.dat
```

`game2` 등 다른 슬롯을 쓰면 경로를 바꾸세요. 공유 폴더 경로도 환경에 따라 다를 수 있습니다.

## exe 만들기 (선택)
인터넷에 연결한 상태에서 `make_exe.py`를 실행하면 `dist/SPD_Editor.exe`가 만들어집니다.

## 문제 해결
| 증상 | 확인할 것 |
|---|---|
| 더블클릭해도 안 열림 | Python 설치 여부. 명령 프롬프트에서 `python spd_editor.pyw` 실행 |
| 게임이 세이브를 못 읽음 | 백업한 원본으로 복구한 뒤 파일 이름, 권한, 같은 게임의 파일인지 확인 |
| 수정이 반영되지 않음 | 게임을 종료했는지, 슬롯 번호가 맞는지 확인 |

## 주의
- 항상 백업하세요. 모든 아이템과 값이 게임에서 검증된 것은 아닙니다.
- 지나치게 큰 값은 게임 오류를 일으킬 수 있습니다.
- 아이템 목록과 아이콘은 특정 버전의 APK에서 추출했으므로 다른 버전과 다를 수 있습니다.

## 출처와 라이선스
[Shattered Pixel Dungeon](https://github.com/00-Evan/shattered-pixel-dungeon)은 GPL-3.0 프로젝트입니다. UI 구성은 [SPUD](https://github.com/Infinixius/spud)를 참고했습니다. 아이템 이름과 아이콘의 권리는 각 원저작자에게 있으며, 이 프로젝트는 게임 제작자와 관계없는 비공식 도구입니다.
