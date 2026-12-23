# 죠죠의 기묘한 던전 세이브 에디터

Shattered Pixel Dungeon 모드 ‘죠죠의 기묘한 던전(죠기던)’의 `game.dat`를 고치는 비공식 Windows용 에디터입니다. BlueStacks 사용을 기준으로 설명합니다.

![에디터 화면](docs/screenshot.png)

## 할 수 있는 것
- 체력, 힘, 레벨, 골드, 연금 에너지 수정
- 장비와 가방 아이템의 강화, 개수, 저주, 인챈트·상형문자 수정
- 아이템 검색·추가·삭제, 가방 만들기, JSON 직접 편집

## 준비물
- Python 3 ([python.org](https://www.python.org/downloads/)). 설치할 때 PATH 추가 항목이 보이면 선택하세요.
- 루트 권한을 켠 BlueStacks와 루트 지원 파일 관리자(예: MT Manager)

## 사용법
1. 게임을 **완전히 종료**합니다.
2. 아래 폴더에서 `game.dat`를 BlueStacks 공유 폴더로 복사합니다. 원본은 PC에 따로 보관하세요.
   `/data/data/com.shatteredpixel.shatteredpixeldungeon7/files/game1/`
3. 이 저장소에서 **Code → Download ZIP**으로 받아 압축을 풉니다.
4. `spd_editor.pyw`를 더블클릭합니다.
5. **세이브 열기 → 수정 → 저장**합니다. 원본은 `game.dat.bak`으로 남습니다.
6. 수정한 파일을 공유 폴더에 넣고 터미널에서 실행합니다.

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
| 게임이 세이브를 못 읽음 | `game.dat.old`로 복구한 뒤 파일 이름, 권한, 같은 게임의 파일인지 확인 |
| 수정이 반영되지 않음 | 게임을 종료했는지, 슬롯 번호가 맞는지 확인 |

## 주의
- 항상 백업하세요. 모든 아이템과 값이 게임에서 검증된 것은 아닙니다.
- 지나치게 큰 값은 게임 오류를 일으킬 수 있습니다.
- 아이템 목록과 아이콘은 특정 버전의 APK에서 추출했으므로 다른 버전과 다를 수 있습니다.

## 출처와 라이선스
[Shattered Pixel Dungeon](https://github.com/00-Evan/shattered-pixel-dungeon)은 GPL-3.0 프로젝트입니다. UI 구성은 [SPUD](https://github.com/Infinixius/spud)를 참고했습니다. 아이템 이름과 아이콘의 권리는 각 원저작자에게 있으며, 이 프로젝트는 게임 제작자와 관계없는 비공식 도구입니다.
