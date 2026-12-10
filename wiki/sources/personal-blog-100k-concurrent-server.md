---
type: literature
source_id: s-25a8ef8c0aaf3c
source_blob: ce87456978056789d808fe82fe3d36dfea6cef1e
---

# 10만 명이 접속했다는 말로는 알 수 없는 것

축구 중계의 동시 시청자 수를 보고, 한 대의 PC에서 에코 서버 연결 10만 개를 유지할 수 있는지 묻기 시작했다. [원문 14–19행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/100k_concurrent_server.md#L14-L19)

웹소켓 실험에서 약 4만 9천 개의 실제 소켓을 확인했다. 더 늘렸을 때 클라이언트의 주소 할당 오류를 만났으므로, 이 수치를 서버의 처리 한계로 단정하기 어렵다. [원문 320–335행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/100k_concurrent_server.md#L320-L335)

연결을 몇 개 유지했는지와 초당 얼마나 빨리 처리하는지는 별도로 재야 한다. 1만 접속 시험에서는 서버 구현을 바꿔도 약 0.7초였고 CPU 사용률은 달라졌다. [원문 482–494행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/100k_concurrent_server.md#L482-L494)

<a id="ideas"></a>

## 이 글에서 꺼낸 생각 13개

- [축구 중계의 시청자 10만 명을 에코 서버로 어떻게 옮겨 시험할까?](../concepts/z-2295.md) · 질문 · 14행부터
- [서버의 포트 번호 개수는 동시 연결 수의 상한이 아니다](../concepts/z-2296.md) · 판단 · 26행부터
- [HTTP 요청 수로 실제 연결 수를 셀 수 없는 경우가 있다](../concepts/z-2297.md) · 판단 · 54행부터
- [같은 메모리로 연결당 버퍼와 동시 연결 수를 모두 늘릴 수 있을까?](../concepts/z-2298.md) · 질문 · 80행부터
- [사용자가 웹페이지를 보고 있는 동안 TCP 연결은 계속 살아 있을까?](../concepts/z-2299.md) · 질문 · 119행부터
- [같은 접속 수라도 한꺼번에 열 때와 나눠 열 때의 결과가 달랐다](../concepts/z-2300.md) · 사례 · 225행부터
- [클라이언트 오류만으로는 연결이 어디서 멎었는지 알기 어려웠다](../concepts/z-2301.md) · 사례 · 295행부터
- [웹소켓 시험에서는 클라이언트도 먼저 한계에 닿았다](../concepts/z-2302.md) · 사례 · 320행부터
- [연결 제한을 조사하려면 PC와 프로세스를 구별해야 한다](../concepts/z-2303.md) · 사례 · 375행부터
- [부하 시험의 숫자에는 어떤 일을 시켰는지 붙인다](../concepts/workload-shape.md) · 개념 · 398행부터
- [다른 서버의 벤치마크를 내 실험과 비교하려면 어떤 조건을 맞춰야 할까?](../concepts/z-2304.md) · 질문 · 413행부터
- [자동으로 서버를 늘릴 수 있어도 한 대의 최대치는 중요한가?](../concepts/z-2305.md) · 질문 · 469행부터
- [서버 구현을 바꿨을 때 응답 시간보다 CPU에서 차이가 보였다](../concepts/z-2306.md) · 사례 · 493행부터

## 함께 읽기

- [프로그램이 실행되고 질서 있게 끝나기까지](personal-fundamental-computer-science.md) — 프로세스의 자원을 생각한 뒤 연결을 많이 유지하는 실험에서 실제로 무엇을 쟀는지 살펴볼 수 있다.

[원본 blog/100k_concurrent_server.md](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/100k_concurrent_server.md) · [출처 대장](personal-blog.md#s-25a8ef8c0aaf3c) · [개인 노트와 첨부](index.md#personal)
