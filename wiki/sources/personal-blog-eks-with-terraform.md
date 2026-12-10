---
type: literature
source_id: s-de3f120cf43ee7
source_blob: 5abd6dee47d99d9483a17baf7603f2df68c8ba01
---

# 파드가 늘었다는 관찰과 노드 자동 확장 검증

쿠버네티스 관리를 클라우드에 넘겼을 때 무엇이 남는지 보려고 Terraform으로 클러스터, 워커, 네트워크, 권한의 관계를 따라갔다. [원문 11–28행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/EKS_with_terraform.md#L11-L28)

부하를 걸어 파드 확장을 시험했지만 예제의 노드 자동 탐색 구성은 올라오지 않았다. 노드 수를 수동으로 늘린 뒤 파드가 7개에서 23개로 늘어난 관찰까지 확인했다. [원문 248–290행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/EKS_with_terraform.md#L248-L290)

정리 단계에서 남은 네트워크와 따로 선언하지 않았던 리소스를 적었다. 직접 설치를 덜어 주는 관리형 서비스의 이익이 어느 정도인지는 후속 평가로 남긴다. [원문 298–314행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/EKS_with_terraform.md#L298-L314)

## 글에 나온 이미지

- [파드 수의 변화를 터미널에서 확인한 순간](personal-img-hpa.png.md) · [원문 262행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/EKS_with_terraform.md#L262) · 원문 경로 일치

<a id="ideas"></a>

## 이 글에서 꺼낸 생각 6개

- [관리형 클러스터를 만들었다고 작업을 실행할 노드까지 생기지는 않는다](../concepts/z-2322.md) · 판단 · 11행부터
- [콘솔과 선언 파일을 대조하면 기본으로 맡긴 설정이 보인다](../concepts/z-2323.md) · 사례 · 181행부터
- [노드 그룹 생성 실패는 실험 서브넷의 주소 할당 설정과 연결됐다](../concepts/z-2324.md) · 사례 · 195행부터
- [클러스터 생성·관리 도구의 연결·외부 서비스 노출은 각각 따로 확인한다](../concepts/z-2325.md) · 판단 · 218행부터
- [파드 자동 확장과 노드 자동 확장은 별도로 검증한다](../concepts/z-2326.md) · 판단 · 235행부터
- [클러스터를 지운 뒤 남은 자원까지 관리형 서비스의 비용에 넣었나?](../concepts/z-2327.md) · 질문 · 298행부터

## 함께 읽기

- [다시 만들 수 있는 서버를 운영의 기준으로 삼기](personal-fundamental-infra.md) — 인프라를 재현하려는 목표와 관리형 클러스터 실험에서 직접 검증한 범위를 대조할 수 있다.
- 같은 주제를 다룬 카드 · [바뀔 가능성이 큰 결정은 교체할 자리를 남긴다](../concepts/late-binding.md)

[원본 blog/EKS_with_terraform.md](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/EKS_with_terraform.md) · [출처 대장](personal-blog.md#s-de3f120cf43ee7) · [개인 노트와 첨부](index.md#personal)
