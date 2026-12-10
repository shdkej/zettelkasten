# 에이전트 하나의 실패를 따라갈 수 있어야 역할을 더 나눌 수 있다

Z-409 · 기술과 운영

에이전트와 마이크로서비스를 비교한 자료는 단일 작업의 입력, 상태, 도구 사용, 종료 조건이 흐린 채로 역할을 늘리면 장애 지점도 늘어난다고 지적한다. 어디서 결과가 달라졌는지 모르면 작업을 더 나눠도 원인을 찾기 어렵다.

역할을 나누기 전 대표 요청 하나가 시작해서 끝나는 경로를 그려 본다. 나눈 뒤에는 그 그림에 새로 생긴 인계와 확인 책임을 표시한다. 어느 쪽이 적합한지는 실제 작업의 복잡도에 달려 있다.

## 이어 읽기

- [인계에는 마지막으로 재현해 본 상태를 남긴다](resumable-work.md) — 역할을 나누기로 했다면 다음 담당자가 상태를 복원할 수 있게 인계한다.

## 근거

- [2026-08-31-ai-agent-architecture-microservices.md · 38–57행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/external-links/ai-agents/2026-08-31-ai-agent-architecture-microservices.md#L38-L57) · [출처 대장](../sources/external-ai-agents.md#s-670664376c3d46)
- [Architecture.md · 23–26행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Architecture.md#L23-L26) · [출처 대장](../sources/personal-fundamental.md#s-9a4bf19709cc1d)

## 이 카드를 인용한 글

- [기술과 운영 주제 색인](../index.md)

## 같은 질문으로 찾아볼 문헌

각 자료의 독서 메모로 이어진다. 추가 사례나 다른 조건을 찾을 때 사용할 수 있다.

- [2026-06-08-agent-led-growth-boundary](../sources/marketing-2026-06.md#s-c6c37fe24f49e8)
- [AI](../sources/personal-deep-knowledge.md#s-9155e64d96aae1)

## 인용한 자료의 문헌 메모

- [변경 범위를 줄이는 설계는 어디에서 막힐까](../literature/shdkej-content/Fundamental/Architecture.md)
