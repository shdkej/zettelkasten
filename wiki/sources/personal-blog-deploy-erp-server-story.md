---
type: literature
source_id: s-332949cdce5785
source_blob: 29ab1a4f493cfff67311f9a74dcda13105dad27c
---

# ERP 컨테이너를 지웠다 다시 띄워 본 이유

사내 데이터를 모으고 변경 이력을 추적하기 위해 업무 앱, 데이터베이스, 앞단 서버, 모니터링을 한 Compose 구성으로 관리하려 했다. [원문 9–20행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/Deploy_ERP_server_story.md#L9-L20)

Odoo의 화면을 고친 뒤 컨테이너를 다시 띄웠다. 외부 폴더에 둔 수정은 적용하기 쉬웠지만 컨테이너 안에서 직접 바꾼 설정은 초기화돼 설정 과정도 자동화해야 했다. [원문 129–148행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/Deploy_ERP_server_story.md#L129-L148)

가볍고 모듈과 문서가 많은 Nagios를 모니터링에 골랐다. 테스트 코드와 CI/CD, 이미지 빌드 및 업데이트 공지는 다음 개선으로 남겼다. [원문 220–258행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/Deploy_ERP_server_story.md#L220-L258)

## 글에 나온 이미지

- [배포한 ERP에 처음 접속했을 때 만나는 화면](personal-img-erp-first-page.png.md) · [원문 98행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/Deploy_ERP_server_story.md#L98) · 원문 경로 일치
- [Odoo 보기 파일을 고치기 전의 기준 화면](personal-img-before-update.png.md) · [원문 117행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/Deploy_ERP_server_story.md#L117) · 원문 경로 일치
- [Odoo 보기 수정 뒤에 다시 연 프로젝트 보드](personal-img-after-update.png.md) · [원문 133행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/Deploy_ERP_server_story.md#L133) · 원문 경로 일치
- [컨테이너 밖에서 데이터가 남는 위치를 찾은 화면](personal-img-docker-volume.png.md) · [원문 187행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/Deploy_ERP_server_story.md#L187) · 원문 경로 일치

<a id="ideas"></a>

## 이 글에서 꺼낸 생각 4개

- [ERP 한 벌을 다시 띄우려면 서비스 사이의 관계도 저장해야 한다](../concepts/z-2312.md) · 판단 · 9행부터
- [컨테이너를 지웠다 다시 띄워 보니 남는 수정과 사라지는 수정이 갈렸다](../concepts/z-2313.md) · 사례 · 111행부터
- [이미지 빌드와 서비스 조합은 서로 다른 변경을 맡길 수 있다](../concepts/z-2314.md) · 판단 · 150행부터
- [상태 감시를 붙인 뒤에도 ERP의 배포 작업은 남아 있었다](../concepts/z-2315.md) · 사례 · 220행부터

## 함께 읽기

- [작은 개인 클러스터에서 먼저 잡아먹은 메모리](personal-blog-my-space.md) — 시스템을 다시 띄운 뒤에도 무엇이 남아야 하는지 개인 인프라와 업무 앱에서 각각 시험한다.
- 같은 주제를 다룬 카드 · [검증 결과에는 실제로 도달한 끝점을 적는다](../concepts/observed-endpoint.md)

[원본 blog/Deploy_ERP_server_story.md](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/Deploy_ERP_server_story.md) · [출처 대장](personal-blog.md#s-332949cdce5785) · [개인 노트와 첨부](index.md#personal)
