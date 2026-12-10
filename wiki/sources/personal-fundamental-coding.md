---
type: literature
source_id: s-e5fa13607ea050
source_blob: f792080e1632c7b5da2230036974f1c5562b898a
---

# 코드를 고칠 때 무엇을 먼저 붙잡을까

함수 옆에 입력과 기대 출력을 적는 테스트를 구상한다. 덧셈에는 잘 맞지만 실행 전부터 객체 상태를 준비해야 하는 함수에서는 간결함이 사라진다. [원문 151–170행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Coding.md#L151-L170)

고루틴을 띄우기 전에 끝낼 시점을 정하고, 성능이 의심되면 벤치마크로 확인하라는 Go 원칙을 채집했다. [원문 793–799행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Coding.md#L793-L799)

코드를 읽는 일은 독서에, 리팩터링은 퇴고에 비긴다. 완결되는 일기와 달리 프로그램은 사용 중에도 계속 고칠 수 있다는 점을 장점으로 본다. [원문 1861–1879행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Coding.md#L1861-L1879)

## 글에 나온 이미지

- [ServeHTTP가 받는 두 객체를 나타낸 벡터 도식](personal-img-http.svg.md) · [원문 840행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Coding.md#L840) · 원문 경로 일치

## 함께 읽기

- [사용자가 의존할 약속을 구현에서 분리하기](personal-fundamental-software.md) — 기존 코드를 고칠 때 호출하는 사람이 의존하는 약속을 어떻게 확인하는지 다룬다.
- 같은 주제를 다룬 카드 · [코드 리뷰에는 읽을 순서가 필요하다](../concepts/review-order.md)

[원본 Fundamental/Coding.md](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Coding.md) · [출처 대장](personal-fundamental.md#s-e5fa13607ea050) · [개인 노트와 첨부](index.md#personal)
