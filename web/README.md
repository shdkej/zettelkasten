# 노트 지도 배포

노트 정본은 이 비공개 저장소의 wiki와 catalog다. 개념 카드와 문헌 메모, 종합·탐구·비교 글을 읽고 편집된 링크의 방향과 설명을 추출한다. 개념 카드의 역링크는 출발 카드의 연결에서 계산한다. 출처 연결은 출처 대장의 cards를 따른다. 전체 지도는 출처 주제에 따라 초기 위치를 잡고 실제 링크가 이어진 점을 당겨 배치한다. 두 점 사이 거리는 탐색을 위한 근사치다. 같은 방향의 같은 종류 연결은 한 번만 센다.

운영 주소는 [노트 지도](https://sam-pc.taile5637.ts.net:8444/)다. Space의 Tailscale Serve가 전용 HTTPS 포트를 WSL의 127.0.0.1:19247로 전달한다. 이 호스트의 사용자가 소유한 Tailscale 기기만 노트와 검색 데이터를 받을 수 있다. Windows Tailscale 프록시가 제공하는 로그인 이름을 서버에서 대조한다. 기기 소유자 값은 배포 호스트에만 보관한다. 방문자 데이터나 원문을 외부 서비스에 보내지 않는다.

## 배포 순서

저장소 루트에서 다음 명령으로 검사한다. 로컬 미리보기가 필요하면 web/build.py에 임시 출력 폴더와 --revision을 지정하고 그 폴더를 loopback에서 연다.

```sh
python3 -m unittest discover -s web
node --check web/app.js
python3 scripts/check.py --source ../knowledge-lab
```

최초 설치에서는 Windows Tailscale Serve의 8444 포트가 비어 있고 Funnel이 비활성인지 먼저 확인한 뒤 해당 포트의 루트만 127.0.0.1:19247로 연결한다. 공유 정적 사이트의 AWS 업로드 경로는 사용하지 않는다. Space 저장소에는 서비스 종류와 배포 방식만 기록한다. 노트와 빌드한 JSON은 비공개 작업 공간에 둔다.

```sh
python3 web/release.py "$(git rev-parse HEAD)"
```

배포기는 GitHub main의 커밋에서 사이트를 새로 빌드하고 로컬 패키지를 원자적으로 교체한다. systemd 사용자 서비스가 실행되면 인증 없는 요청의 403과 실제 HTTPS의 네 파일을 원본 바이트와 비교한다. 실패 시 직전 릴리스로 복구한다. 운영자의 브라우저에서 검색, 카드 선택, 전체·주변 지도 전환과 모바일 화면도 확인한다. 이전에 검증한 버전으로 돌아갈 때는 아래 명령을 쓴다.

```sh
python3 web/release.py previous
```
