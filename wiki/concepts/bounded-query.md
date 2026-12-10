# 목록 화면에서 한 번에 읽는 양을 제한한다

Z-407 · 기술과 운영

데이터 노트는 큰 결과를 한 번에 메모리에 올리는 문제를 다룬다. 최근 구간을 기본으로 보여 주고 나머지는 나누어 읽으면 첫 화면을 열 때 감당해야 할 일이 줄어든다.

이 위키에서도 전체 출처 목록을 자료 묶음별로 나누고, 개별 카드에서는 직접 쓴 원문으로 바로 간다. 전체 입력을 확인하는 과정과 독자가 한 번에 읽는 양을 따로 설계한 예다.

## 이어 읽기

- [종합 글은 카드 사이에서 생긴 질문에 답한다](argument-map.md) — 독자의 질문을 먼저 받는 종합 글은 한 번에 열어야 할 카드 수를 줄인다.

## 근거

- [Computer_Science.md · 289–293행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Computer_Science.md#L289-L293) · [출처 대장](../sources/personal-fundamental.md#s-8b7fc4a227da3f) · 원본 원장 검토 대기 · 이 판에서 해당 구간 대조
- [Data.md · 22–32행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Data.md#L22-L32) · [출처 대장](../sources/personal-fundamental.md#s-a246b012dfcbd7) · 원본 원장 검토 대기 · 이 판에서 해당 구간 대조

- `Fundamental/Computer_Science.md` · [253–293행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Computer_Science.md#L253-L293) · [출처 대장](../sources/personal-fundamental.md#s-8b7fc4a227da3f)
- `Fundamental/Data.md` · [27–34행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Data.md#L27-L34) · [출처 대장](../sources/personal-fundamental.md#s-a246b012dfcbd7)

## 이 카드를 인용한 글

- [종합 글은 카드 사이에서 생긴 질문에 답한다](argument-map.md)
- [다음 페이지를 읽었다는 증거는 그 안의 항목에 있다](page-identity.md)

- [공유 메모리를 쓸 때는 데이터 전달과 접근 순서를 별도로 정한다](z-1357.md)
- [배치 결과의 빈 시간은 최근 데이터로 메울 수 있다](z-1367.md)

## 인용한 자료의 문헌 메모

- [프로그램이 실행되고 질서 있게 끝나기까지](../sources/personal-fundamental-computer-science.md)
- [쌓인 기록을 다시 찾을 수 있는 구조](../sources/personal-fundamental-data.md)

## 이 생각을 다시 쓴 사례와 질문

평소에는 전체 개수와 필터가 탐색을 돕지만 대용량에서는 카운트 자체가 비용이다. 기간을 좁히거나 한꺼번에 필요한 결과를 배치로 나누는 대안을 둔다. [253–293행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Computer_Science.md#L253-L293)

비동기 요청이 몰릴 때는 동시 처리량을 제한하고 조회 기간이나 페이지 이동 방식을 조정할 수 있다. 이 기록에서는 2차 캐시를 끈 뒤 메모리 사용량도 줄었다. [27–34행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Data.md#L27-L34)
