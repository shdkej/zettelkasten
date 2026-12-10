# 노트 지도 배포

노트 정본은 이 비공개 저장소의 wiki와 catalog다. 개념 카드와 문헌 메모, 종합·탐구·비교 글을 읽고 편집된 링크의 방향과 설명을 추출한다. 개념 카드의 역링크는 출발 카드의 연결에서 계산한다. 출처 연결은 출처 대장의 cards를 따른다. 전체 지도는 출처 주제에 따라 초기 위치를 잡고 실제 링크가 이어진 점을 당겨 배치한다. 두 점 사이 거리는 탐색을 위한 근사치다. 같은 방향의 같은 종류 연결은 한 번만 센다.

운영 주소는 [노트 지도](https://sam-pc.taile5637.ts.net:8444/)다. Space의 Tailscale Serve가 전용 HTTPS 포트를 WSL의 127.0.0.1:19247로 전달한다. 이 호스트의 사용자가 소유한 Tailscale 기기만 노트와 검색 데이터를 받을 수 있다. Windows Tailscale 프록시가 제공하는 로그인 이름을 서버에서 대조한다. 기기 소유자 값은 배포 호스트에만 보관한다. 방문자 데이터나 원문을 외부 서비스에 보내지 않는다.

## 화면 디자인

다섯 보기 모두 [Sam Samuel 디자인 시스템](https://github.com/shdkej/prompt-archive/blob/main/DESIGN_SYSTEM.md)의 라이트 팔레트를 쓴다. 흰 바탕에 검정과 중성 회색으로 정보를 읽고, Sky와 Butter는 선택된 노트와 경로 양 끝의 작은 표식에만 사용한다. 카드 유형은 원·마름모·사각형·빈 원으로 구별한다. SVG와 Canvas도 화면의 공통 색상 토큰을 따른다. Pretendard Variable은 같은 서버에서 제공하며 오프라인 파일에는 서체와 라이선스를 함께 넣는다.

## 보기와 다운로드

[화면 비교와 참고 사례](gallery.md)에서 다섯 보기를 확인한다. 원문별 카드는 문헌을 인용한 고유 카드를 센다. 주제별 분포는 출처 폴더와 카드 유형별로 중복을 제거한다. 연결 경로는 원래 방향을 따른 최단 경로 한 개를 보여 주며 경로가 없는 경우도 표시한다. 기존 개인 지도와 같은 그래프에서 브라우저가 계산한다.

내려받는 HTML에는 해당 비공개 리비전의 카드와 검색 데이터가 함께 들어 있다. 저장소의 비공개 릴리스에 올리고, 파일을 열어 네트워크 없이 작동하는지 확인한다. 링크를 눌러 여는 GitHub 원문에는 별도 네트워크 연결과 해당 저장소 권한이 필요하다.

## 배포 순서

저장소 루트에서 다음 명령으로 검사한다. 로컬 미리보기가 필요하면 web/build.py에 임시 출력 폴더와 --revision을 지정하고 그 폴더를 loopback에서 연다.

```sh
python3 -m unittest discover -s web
node --check web/app.js
node --test web/test_views.cjs
python3 scripts/check.py --source ../knowledge-lab
```

최초 설치에서는 Windows Tailscale Serve의 8444 포트가 비어 있고 Funnel이 비활성인지 먼저 확인한 뒤 해당 포트의 루트만 127.0.0.1:19247로 연결한다. 공유 정적 사이트의 AWS 업로드 경로는 사용하지 않는다. Space 저장소에는 서비스 종류와 배포 방식만 기록한다. 노트와 빌드한 JSON은 비공개 작업 공간에 둔다.

```sh
python3 web/release.py "$(git rev-parse HEAD)"
```

배포기는 GitHub main의 커밋에서 사이트를 새로 빌드하고 로컬 패키지를 원자적으로 교체한다. systemd 사용자 서비스가 실행되면 인증 없는 요청의 403과 실제 HTTPS의 화면·그래프·서체 파일을 원본 바이트와 비교한다. 실패 시 직전 릴리스로 복구한다. 운영자의 브라우저에서 검색, 카드 선택, 전체·주변 지도 전환과 모바일 화면도 확인한다. 이전에 검증한 버전으로 돌아갈 때는 아래 명령을 쓴다.

```sh
python3 web/release.py previous
```


같은 리비전의 다운로드 파일은 다음 명령으로 생성한다. 출력 위치는 비공개 임시 폴더를 사용한다.

```sh
private_dir=$(mktemp -d)
python3 -B web/build.py "$private_dir/dist" --revision "$(git rev-parse HEAD)" --offline-html "$private_dir/note-atlas.html"
```
