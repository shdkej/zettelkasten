# 바뀔 가능성이 큰 결정은 교체할 자리를 남긴다

Z-401 · 기술과 운영

아키텍처 노트는 한 부분을 바꾸려 할 때 그 부분만 고칠 수 있는지를 설계 목표로 삼는다. 정책에 지금의 구현 세부를 너무 일찍 박아 두면 다음 요구가 들어와도 여러 곳을 함께 바꿔야 한다.

제품 노트에도 다음 변경 비용이 큰 것을 미리 처리했는지 묻는 질문이 있다. 첫 버전에서는 무엇을 쓸지 전부 맞히려 하기보다 나중에 바꾸기 힘든 경계를 한 곳 골라 본다.

## 이어 읽기

- [오래 쓰는 물건은 다음 집에도 자리를 찾는다](portable-shelf.md) — 재배치를 허용하는 선반은 변경 비용을 낮춘 구조를 손에 잡히는 사례로 보여준다.

## 근거

- [Architecture.md · 9–25행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Architecture.md#L9-L25) · [출처 대장](../sources/personal-fundamental.md#s-9a4bf19709cc1d)
- [Product.md · 529–539행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Deep%20Knowledge/Product.md#L529-L539) · [출처 대장](../sources/personal-deep-knowledge.md#s-142a9aa0e2d572)

- `Deep Knowledge/Product.md` · [341–355행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Deep%20Knowledge/Product.md#L341-L355) · [출처 대장](../sources/personal-deep-knowledge.md#s-142a9aa0e2d572)
- `Fundamental/Architecture.md` · [72–80행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Architecture.md#L72-L80) · [출처 대장](../sources/personal-fundamental.md#s-9a4bf19709cc1d)

## 이 카드를 인용한 글

- [좋은 문서는 다음 수정자가 고칠 곳을 찾게 한다](working-document.md)
- [티지오와 606에서 ‘쓰기 쉽다’는 말은 어떻게 다를까?](../syntheses/design-for-change.md)

- [환경에 유리한 제품이 사용자가 먼저 고를 만큼 좋아질 수 있을까?](z-1245.md)
- [장애가 터진 뒤에만 설명할 수 있는 구조는 운영하기 어렵다](z-1253.md)

## 같은 질문으로 찾아볼 문헌

각 자료의 독서 메모로 이어진다. 추가 사례나 다른 조건을 찾을 때 사용할 수 있다.

- [Infra](../sources/personal-fundamental.md#s-7db91f378bea0a)
- [Software](../sources/personal-fundamental.md#s-8b5ce44b53f1d3)
- [EKS_with_terraform](../sources/personal-blog.md#s-de3f120cf43ee7)
- [My_space](../sources/personal-blog.md#s-bd8475d32ddfd1)

## 인용한 자료의 문헌 메모

- [맞는 렌치를 찾는 수고를 제품이 덜어 줄 수 있을까](../sources/personal-deep-knowledge-product.md)
- [변경 범위를 줄이는 설계는 어디에서 막힐까](../sources/personal-fundamental-architecture.md)

## 이 생각을 다시 쓴 사례와 질문

인스턴스 사양을 바꾸는 일과 다른 팀이 이미 호출하는 인터페이스를 바꾸는 일의 비용은 다르다. 결정 시점은 바뀔 가능성과 영향을 함께 보고 정한다. [9–21행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Architecture.md#L9-L21) · [72–80행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Architecture.md#L72-L80)

건물을 지은 뒤 옮기는 일을 비유로 들었다. 로그인을 나중에 붙일 수 있는 경우와 초기 사용 행태를 놓치기 전에 측정을 붙여야 하는 경우를 구별한다. [341–355행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Deep%20Knowledge/Product.md#L341-L355) · [529–539행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Deep%20Knowledge/Product.md#L529-L539)
