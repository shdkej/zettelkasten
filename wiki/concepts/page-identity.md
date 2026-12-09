# 다음 페이지를 읽었다는 증거는 그 안의 항목에 있다

Z-406 · 기술과 운영

수집 사례에서는 주소의 페이지 번호가 바뀌어도 같은 목록이 돌아왔다. 목록이 끝났는지 확인하려면 받은 항목의 식별자와 다음 페이지 단서를 대조해야 한다. 테스트에도 같은 목록이 되풀이된 응답을 새 페이지로 세지 않는 예가 있다.

파일 목록을 위키로 읽을 때는 경로와 내용 지문을 함께 둔다. 같은 내용의 두 경로는 두 항목으로 추적할 수 있지만 두 개의 독립된 증언으로 세기 어렵다.

## 이어 읽기

- [검색 결과에는 다시 읽을 원문 위치가 필요하다](return-to-source.md) — 검색된 경로가 다르다는 사실만으로 새로운 근거를 확보했다고 볼 수 없는 이유다.
- [목록 화면에서 한 번에 읽는 양을 제한한다](bounded-query.md) — 분할해서 읽을 때는 다음 조각이 새로운 내용을 담았는지 확인해야 한다.

## 근거

- [acquisition-pagination.md · 3–15행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/openclaw-system/docs/research/acquisition-pagination.md#L3-L15) · [출처 대장](../sources/operations-docs.md#s-61f4b4a1d64b91) · 원본 원장 검토 대기 · 이 판에서 해당 구간 대조
- [test_acquisition_pagination.py · 12–18행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/openclaw-system/tests/test_acquisition_pagination.py#L12-L18) · [출처 대장](../sources/operations-tests.md#s-e4c7b5a8c16685)

## 이 카드를 인용한 글

- [검색 결과에는 다시 읽을 원문 위치가 필요하다](return-to-source.md)
- [에이전트가 끝냈다는 일을 어디까지 믿을 수 있을까?](../syntheses/finish-and-prove.md)
- [이미지나 실패 로그도 생각의 근거가 될까?](../queries/what-counts-as-evidence.md)
