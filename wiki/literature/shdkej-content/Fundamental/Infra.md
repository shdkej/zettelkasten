---
type: literature
source_id: s-7db91f378bea0a
source_blob: 8dfe8db7d589249cacf75b9a5e00d5a989c4e9d7
---

# 다시 만들 수 있는 서버를 운영의 기준으로 삼기

작은 팀이 직접 빌드하고 운영과 비슷한 환경에서 검증할 수 있어야 배포 때마다 다른 팀을 기다리는 일을 줄일 수 있다. [원문 10–34행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Infra.md#L10-L34)

배포 빈도와 소요 시간 외에 장애 복구 시간과 변경 실패율을 함께 살핀다. 로그 폭증과 네트워크 혼잡도 운영에서 맞닥뜨릴 사례로 든다. [원문 774–786행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Infra.md#L774-L786)

개인 서버에서는 흐트러진 환경을 코드로 다시 만들 수 있는지가 요구사항이었다. 관리형 쿠버네티스 후보를 검토하면서 월 비용과 낮은 사양이 각각 제약이 됐다. [원문 2885–2902행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Infra.md#L2885-L2902)

## 글에 나온 이미지

- [개발에서 운영을 거쳐 계획으로 돌아오는 고리](../img/devops.png.md) · [원문 12행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Infra.md#L12) · 원문 경로 일치
- `Pasted image 20260410105910.png` · [원문 2120행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Infra.md#L2120) · 원자료에 첨부 없음

## 함께 읽기

- [파드가 늘었다는 관찰과 노드 자동 확장 검증](../blog/EKS_with_terraform.md) — 인프라를 재현하려는 목표와 관리형 클러스터 실험에서 직접 검증한 범위를 대조할 수 있다.
- 같은 주제를 다룬 카드 · [바뀔 가능성이 큰 결정은 교체할 자리를 남긴다](../../../concepts/late-binding.md)

[원본 Fundamental/Infra.md](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Infra.md) · [출처 대장](../../../sources/personal-fundamental.md#s-7db91f378bea0a) · [문헌 메모 목차](../index.md)
