---
type: literature
source_id: s-7df86d2101f72d
source_blob: 4b1d7181c8ff7fbb9a6a64307951d5cbb4a9af47
---

# 브라우저와 가까운 곳에 이미지를 두면 무엇이 줄어들까

브라우저에 주소를 넣고 DNS로 IP를 찾은 뒤 연결을 맺고 응답을 받아 그리는 순서를 따라간다. TCP로 연결하는 설명에는 HTTP/2까지라는 조건이 붙는다. [원문 60–75행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Network.md#L60-L75)

캐시 서버의 장점이 저장장치 자체의 속도인지 물어본 뒤, 가까운 위치에서 응답해 네트워크 왕복을 줄인다는 답으로 좁힌다. 기기별 이미지 변환은 별개 작업이다. [원문 250–263행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Network.md#L250-L263)

페이지 한 번에 1MB를 보낸다고 가정하면 1TB를 약 백만 번의 페이지 로딩에 대응시킬 수 있다. 하루 전송량을 추정하려면 실제 세션당 페이지 수와 크기가 남는다. [원문 310–315행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Network.md#L310-L315)

<a id="ideas"></a>

## 이 글에서 꺼낸 생각 11개

- [대역폭이 같아도 왕복 지연이 길면 채워야 할 데이터 양이 달라진다](../concepts/z-1497.md) · 판단 · 31행부터
- [웹 주소를 여는 한 번의 동작은 서로 다른 약속을 통과한다](../concepts/z-1498.md) · 판단 · 56행부터
- [연결 재사용과 하나의 연결에서 요청을 섞는 일은 다르다](../concepts/z-1499.md) · 판단 · 82행부터
- [삭제 요청을 반복해도 같은 대상을 가리켜야 한다](../concepts/z-1500.md) · 판단 · 147행부터
- [로드밸런서가 판단할 수 있는 것은 어느 계층을 읽느냐에 달려 있다](../concepts/z-1501.md) · 판단 · 166행부터
- [초당 패킷 수를 모르면 대역폭 수치만으로 과부하를 설명하기 어렵다](../concepts/z-1502.md) · 판단 · 189행부터
- [스트리밍 API를 고를 때 어느 쪽이 연속해서 보낼지 정한다](../concepts/z-1503.md) · 판단 · 201행부터
- [CDN 캐시가 빠른 이유와 이미지 크기를 바꾸는 이유는 다르다](../concepts/z-1504.md) · 판단 · 250행부터
- [라우터가 있는데도 VLAN으로 네트워크를 나누는 이유는 무엇인가?](../concepts/z-1505.md) · 질문 · 279행부터
- [월 전송량을 페이지뷰로 바꾸려면 한 번 읽을 때의 크기를 가정한다](../concepts/z-1506.md) · 판단 · 304행부터
- [기가급 회선도 전송 경로 전체가 지원해야 속도를 낸다](../concepts/z-1487.md) · 판단 · 317행부터

## 함께 읽기

- [통신 기술을 고른 이유에서 물리와 수학을 읽기](personal-fundamental-math.md) — 통신 신호를 보내는 조건에서 출발해 전송 거리와 캐시가 체감 속도에 미치는 문제로 넘어간다.
- 같은 주제를 다룬 카드 · [부하 시험의 숫자에는 어떤 일을 시켰는지 붙인다](../concepts/workload-shape.md)

[원본 Fundamental/Network.md](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Network.md) · [출처 대장](personal-fundamental.md#s-7df86d2101f72d) · [개인 노트와 첨부](index.md#personal)
