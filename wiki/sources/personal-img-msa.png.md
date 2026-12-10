---
type: literature
source_id: s-493d61d6fd4905
source_blob: b6652a57cefff31e8dfdf20a6b260862712f6493
---

# 마이크로서비스마다 다른 데이터 저장소를 붙인 도식

왼쪽 게이트웨이와 집계기 옆에서 네 마이크로서비스로 선이 갈라진다. 오른쪽에는 Redis, 관계형 데이터베이스, Elasticsearch가 따로 놓여 서비스와 저장소의 대응을 읽을 수 있다.

![마이크로서비스마다 다른 데이터 저장소를 붙인 도식](https://raw.githubusercontent.com/shdkej/shdkej.github.io/0e03feebb03f787a78a1f9516e7434dd86d9f910/content/img/msa.png)

## 이 그림을 가리키는 글

- [변경 범위를 줄이는 설계는 어디에서 막힐까](personal-fundamental-architecture.md) · [원문 1364행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Architecture.md#L1364) · 파일명 일치 후보

## 함께 읽기

- [채팅 메시지의 전달과 저장을 분리한 구성도](personal-img-chatdiagram.jpg.md) — 요청이 여러 데이터 저장소에 도달하는 방식을 두 구성도에서 비교할 수 있다.

[원본 img/msa.png](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/img/msa.png) · [출처 대장](personal-img.md#s-493d61d6fd4905) · [개인 노트와 첨부](index.md#personal)
