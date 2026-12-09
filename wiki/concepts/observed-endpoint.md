# 검증 결과에는 실제로 도달한 끝점을 적는다

Z-404 · 기술과 운영

장기 실행 에이전트 사례는 단위 테스트가 통과한 뒤에도 화면 이동이나 결과 표시에서 실패할 수 있음을 지적한다. 크론 관측 문서는 이 문제를 발송에 적용해 실행 성공, 발송 시도, 수신 서비스의 영수증을 따로 기록한다.

“성공” 한 단어를 마지막으로 확인한 동작으로 바꿔 본다. 메시지를 보내려 한 기록만 있으면 발송 시도까지, 수신 서비스가 발급한 영수증이 있으면 그 지점까지 말할 수 있다. 상대가 실제로 읽었는지는 또 다른 관찰이다.

## 이어 읽기

- [첫 가치를 본 다음에 다시 얻을 가치가 따로 있다](second-value.md) — 결과가 화면에 뜬 것과 사용자가 다음번에 그 결과를 다시 쓴 것을 구분할 때도 같은 기준이 필요하다.

## 근거

- [2026-09-16-anthropic-effective-harnesses-long-running-agents.md · 113–119행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/external-links/ai-agents/2026-09-16-anthropic-effective-harnesses-long-running-agents.md#L113-L119) · [출처 대장](../sources/external-ai-agents.md#s-fe3104959d0174)
- [CRON_OBSERVABILITY.md · 12–17행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/openclaw-system/docs/runtime/CRON_OBSERVABILITY.md#L12-L17) · [출처 대장](../sources/operations-docs.md#s-552cfa8427296d)
- [infinity-trace-contract-01.md · 12–16행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/infinity/archive/upstream/infinity-trace-contract-01.md#L12-L16) · [출처 대장](../sources/infinity-other.md#s-bdd09ad44d9d1e) · 원본 원장 검토 대기 · 이 판에서 해당 구간 대조

## 이 카드를 인용한 글

- [검색 결과에는 다시 읽을 원문 위치가 필요하다](return-to-source.md)
- [인계에는 마지막으로 재현해 본 상태를 남긴다](resumable-work.md)
- [부하 시험의 숫자에는 어떤 일을 시켰는지 붙인다](workload-shape.md)
- [같은 실패가 돌아오면 작업 방법을 고친다](repeat-failure.md)
- [에이전트가 끝냈다는 일을 어디까지 믿을 수 있을까?](../syntheses/finish-and-prove.md)
- [이미지나 실패 로그도 생각의 근거가 될까?](../queries/what-counts-as-evidence.md)

## 같은 질문으로 찾아볼 문헌

각 자료의 독서 메모로 이어진다. 추가 사례나 다른 조건을 찾을 때 사용할 수 있다.

- [Open_Source](../sources/personal-communication.md#s-abc1bbd220e229)
- [Deploy_ERP_server_story](../sources/personal-blog.md#s-332949cdce5785)
