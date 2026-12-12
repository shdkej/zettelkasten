# 노트 지도 배포

노트 정본은 이 비공개 저장소의 wiki와 catalog다. 개념 카드와 문헌 메모, 종합·탐구·비교 글을 읽고 편집된 링크의 방향과 설명을 추출한다. 개념 카드의 역링크는 출발 카드의 연결에서 계산한다. 출처 연결은 출처 대장의 cards를 따른다. 전체 지도는 출처 주제에 따라 초기 위치를 잡고 실제 링크가 이어진 점을 당겨 배치한다. 두 점 사이 거리는 탐색을 위한 근사치다. 같은 방향의 같은 종류 연결은 한 번만 센다.

공개 주소는 [제텔카스텐 노트 지도](https://shdkej.com/zettelkasten-pages/)다. [공개 배포 저장소](https://github.com/shdkej/zettelkasten-pages)의 main 루트를 GitHub Pages가 제공한다. 노트 지도에 실린 모든 카드와 문헌 메모의 전문은 로그인 없이 읽을 수 있다. 별도 권한이 필요한 원자료는 링크에 표시한다.

[개인 기기용 사본](https://sam-pc.taile5637.ts.net:8444/)은 Windows Tailscale Serve에서 WSL 서비스로 연결한다. 이 주소의 서버는 접속 기기 소유자를 확인한다.

## 화면 디자인

다섯 보기 모두 [Sam Samuel 디자인 시스템](https://github.com/shdkej/prompt-archive/blob/main/DESIGN_SYSTEM.md)의 라이트 바탕과 흑백 타이포그래피를 기본으로 두고, 지도·카드·원문별 카드·주제별 분포에는 노트 유형별 시맨틱 색상을 적용한다. 생각·판단은 스카이 블루, 질문은 버터 오커, 사례는 테라코타, 문헌·글은 세이지 그린, 개념은 슬레이트 인디고로 구분하며 원·마름모·사각형·빈 원 형태를 함께 유지한다. 원문별 카드는 문헌당 카드 유형 비율을 누적 막대로, 주제별 분포는 열별 카드 유형 색 계열의 6단계 농도 히트맵으로 표현한다. SVG와 Canvas도 `style.css` `:root`의 공통 색상 토큰을 따른다. Pretendard Variable은 같은 서버에서 제공하며 오프라인 파일에는 서체와 라이선스를 함께 넣는다.

## 보기와 다운로드

[화면 비교와 참고 사례](gallery.md)에서 다섯 보기를 확인한다. 원문별 카드는 문헌을 인용한 고유 카드를 센다. 주제별 분포는 출처 폴더와 카드 유형별로 중복을 제거한다. 연결 경로는 원래 방향을 따른 최단 경로 한 개를 보여 주며 경로가 없는 경우도 표시한다. 기존 개인 지도와 같은 그래프에서 브라우저가 계산한다.

내려받는 HTML에는 해당 비공개 리비전의 카드와 검색 데이터가 함께 들어 있다. 저장소의 비공개 릴리스에 올리고, 파일을 열어 네트워크 없이 작동하는지 확인한다. 링크를 눌러 여는 GitHub 원문에는 별도 네트워크 연결과 해당 저장소 권한이 필요하다.

## 공통 검사

저장소 루트에서 다음 명령으로 검사한다. 로컬 미리보기가 필요하면 web/build.py에 임시 출력 폴더와 --revision을 지정하고 그 폴더를 loopback에서 연다.

```sh
python3 -m unittest discover -s web
node --check web/app.js
node --test web/test_views.cjs
python3 scripts/check.py --source ../knowledge-lab
```

## GitHub Pages 게시

공개판 전문 렌더링에는 Python의 `markdown-it-py` 3.x가 필요하다. 비어 있는 임시 폴더에 이 저장소의 원격 main 리비전으로 빌드한다. 아래 예시의 배포본은 `../zettelkasten-pages`에 체크아웃한다.

```sh
git pull --ff-only
rev=$(git rev-parse HEAD)
stage=$(mktemp -d)
git archive "$rev" wiki catalog web | tar -x -C "$stage"
python3 -B "$stage/web/build.py" "$stage/site" --revision "$rev" --pages
git -C ../zettelkasten-pages pull --ff-only
test "$(git -C ../zettelkasten-pages remote get-url origin)" = https://github.com/shdkej/zettelkasten-pages.git &&
  rsync -a --delete --exclude=/.git --exclude=/README.md "$stage/site/" ../zettelkasten-pages/
git -C ../zettelkasten-pages status --short
```

빌드한 파일과 공개 저장소 README만 커밋해 main에 푸시한다. Pages 설정은 main 브랜치의 루트(/)다. GitHub 배포가 끝나면 공개 HTTPS에서 graph.json의 revision과 노트·연결 수를 대조하고, 검색·다섯 보기·전문 읽기·지도 복귀와 서체 응답을 확인한다. 이전 버전으로 돌릴 때는 공개 저장소에서 해당 배포 커밋을 revert하고 같은 방법으로 검증한다.

## 개인 기기용 사본 배포

최초 설치에서는 Windows Tailscale Serve의 8444 포트가 비어 있고 Funnel이 비활성인지 먼저 확인한 뒤 해당 포트의 루트만 127.0.0.1:19247로 연결한다. 공유 정적 사이트의 AWS 업로드 경로는 사용하지 않는다. Space 저장소에는 서비스 종류와 배포 방식만 기록한다. 기기 소유자 설정은 해당 운영 호스트에 둔다.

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
