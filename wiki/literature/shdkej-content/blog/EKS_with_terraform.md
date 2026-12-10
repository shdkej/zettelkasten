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

- [파드 수의 변화를 터미널에서 확인한 순간](../img/hpa.png.md) · [원문 262행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/EKS_with_terraform.md#L262) · 원문 경로 일치

## 함께 읽기

- [다시 만들 수 있는 서버를 운영의 기준으로 삼기](../Fundamental/Infra.md) — 인프라를 재현하려는 목표와 관리형 클러스터 실험에서 직접 검증한 범위를 대조할 수 있다.
- 같은 주제를 다룬 카드 · [바뀔 가능성이 큰 결정은 교체할 자리를 남긴다](../../../concepts/late-binding.md)

[원본 blog/EKS_with_terraform.md](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/EKS_with_terraform.md) · [출처 대장](../../../sources/personal-blog.md#s-de3f120cf43ee7) · [문헌 메모 목차](../index.md)
