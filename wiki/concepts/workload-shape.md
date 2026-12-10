# 부하 시험의 숫자에는 어떤 일을 시켰는지 붙인다

Z-408 · 기술과 운영

동시 접속 실험 글은 에코 서버에서 연결을 유지하는 문제와 스트리밍 서버에서 실제 일을 하는 문제를 나누어 적었다. 스트리밍 시험은 글 속에서 아직 할 일로 남아 있다.

접속자 수를 다른 서비스에 적용하기 전, 연결만 유지했는지 요청과 응답을 계속 주고받았는지 확인한다. 처리량과 지연도 각각 다른 질문에 답한다.

## 이어 읽기

- [검증 결과에는 실제로 도달한 끝점을 적는다](observed-endpoint.md) — 시도한 시나리오와 결과를 실제로 확인한 시나리오를 구분해야 다음 사람이 숫자를 쓸 수 있다.

## 근거

- [100k_concurrent_server.md · 14–23행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/100k_concurrent_server.md#L14-L23) · [출처 대장](../sources/personal-blog.md#s-25a8ef8c0aaf3c)
- [100k_concurrent_server.md · 398–409행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/100k_concurrent_server.md#L398-L409) · [출처 대장](../sources/personal-blog.md#s-25a8ef8c0aaf3c)
- [Monitoring.md · 151–164행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Deep%20Knowledge/Monitoring.md#L151-L164) · [출처 대장](../sources/personal-deep-knowledge.md#s-99b2f65d3bd92c)

- `Deep Knowledge/Monitoring.md` · [335–356행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Deep%20Knowledge/Monitoring.md#L335-L356) · [출처 대장](../sources/personal-deep-knowledge.md#s-99b2f65d3bd92c)
- `blog/100k_concurrent_server.md` · [482–491행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/100k_concurrent_server.md#L482-L491) · [출처 대장](../sources/personal-blog.md#s-25a8ef8c0aaf3c)

## 이 카드를 인용한 글

- [기술과 운영 주제 색인](../index.md)

- [수집기를 붙인 뒤 쌓이는 지표는 어떻게 유지할까?](z-1225.md)
- [스트리밍이 끊기면 인코딩 부하와 업로드 대역폭을 따로 살핀다](z-2212.md)
- [축구 중계의 시청자 10만 명을 에코 서버로 어떻게 옮겨 시험할까?](z-2295.md)
- [연결 제한을 조사하려면 PC와 프로세스를 구별해야 한다](z-2303.md)

## 같은 질문으로 찾아볼 문헌

각 자료의 독서 메모로 이어진다. 추가 사례나 다른 조건을 찾을 때 사용할 수 있다.

- [Network](../sources/personal-fundamental.md#s-7df86d2101f72d)

## 인용한 자료의 문헌 메모

- [10만 명이 접속했다는 말로는 알 수 없는 것](../sources/personal-blog-100k-concurrent-server.md)
- [느린 응답을 발견하고 중요한 알림을 남기는 법](../sources/personal-deep-knowledge-monitoring.md)

## 이 생각을 다시 쓴 사례와 질문

열린 상태를 유지하는 시험은 동시 접속 가능성을 보여준다. 영상 재생, 초당 처리량, 응답 지연까지 알고 싶으면 연결마다 할 일을 정해 새로 측정해야 한다. [398–409행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/100k_concurrent_server.md#L398-L409) · [482–491행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/100k_concurrent_server.md#L482-L491)

작은 자원 한도를 둔 컨테이너가 목표 접속 수보다 먼저 멈춘 기록과 다른 환경의 수치를 나란히 보았다. 서버 조건·응답 시간·오류 비율을 함께 읽어야 한다. [335–356행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Deep%20Knowledge/Monitoring.md#L335-L356)
