---
type: literature
source_id: s-99b2f65d3bd92c
source_blob: e70f779c962032bd81b141950a1301ded38e333a
---

# 느린 응답을 발견하고 중요한 알림을 남기는 법

대시보드에 서버 수와 자원 사용량 외에 처리량과 시간을 함께 두고, 시간당 처리한 요청 수와 한 요청이 기다린 시간을 따로 살핀다. [원문 151–166행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Deep%20Knowledge/Monitoring.md#L151-L166)

95번째 백분위 응답 시간이 300밀리초라면 더 오래 기다린 요청이 약 5퍼센트 남는다는 예로 평균에서 보이지 않는 지연을 설명한다. [원문 168–177행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Deep%20Knowledge/Monitoring.md#L168-L177)

무시해도 되는 알림이 쌓이면 긴급한 메시지를 놓칠 수 있어, 알림방을 나누고 미리보기 한 줄만으로 상황이 드러나는 제목을 쓰자는 메모다. [원문 326–330행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Deep%20Knowledge/Monitoring.md#L326-L330)

## 글에 나온 이미지

- [관측 가능성 안에 모니터링을 그려 넣은 도표](personal-img-observability.jpg.md) · [원문 9행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Deep%20Knowledge/Monitoring.md#L9) · 원문 경로 일치

<a id="ideas"></a>

## 이 글에서 꺼낸 생각 14개

- [대시보드를 만들 때 서비스의 성공과 인프라의 정상 여부를 따로 묻는다](../concepts/z-1214.md) · 판단 · 24행부터
- [다음 결정을 바꾸는 지표부터 수집한다](../concepts/z-1215.md) · 판단 · 70행부터
- [웹이 느리다는 말은 접속 단계별 시간으로 풀어 본다](../concepts/z-1216.md) · 판단 · 119행부터
- [처리할 수 있는 요청 수와 한 요청의 대기 시간은 다르다](../concepts/z-1217.md) · 판단 · 151행부터
- [평균 응답 시간 밖에 남은 느린 요청을 백분위로 본다](../concepts/z-1218.md) · 판단 · 168행부터
- [아무 일도 안 한 서버가 시간이 지나 느려질 수 있다](../concepts/z-1219.md) · 사례 · 198행부터
- [계층·서비스·요청 흐름 중 어느 순서로 장애를 좁힐까?](../concepts/z-1220.md) · 질문 · 216행부터
- [미리 설정하지 않은 문제도 조사할 수 있게 출력을 남긴다](../concepts/z-1221.md) · 판단 · 249행부터
- [헬스체크가 15초라면 10초 부팅 목표는 복구 판단에 충분할까?](../concepts/z-1222.md) · 질문 · 288행부터
- [비용 규모가 다른 서비스는 평소 비용에 대한 변화율로 비교한다](../concepts/z-1223.md) · 판단 · 304행부터
- [무시할 수 있는 알림은 긴급한 알림을 묻는다](../concepts/z-1224.md) · 판단 · 326행부터
- [부하 시험의 숫자에는 어떤 일을 시켰는지 붙인다](../concepts/workload-shape.md) · 개념 · 335행부터
- [수집기를 붙인 뒤 쌓이는 지표는 어떻게 유지할까?](../concepts/z-1225.md) · 질문 · 363행부터
- [모니터링 대시보드를 다시 만들며 모의 지표를 발견했다](../concepts/z-1226.md) · 사례 · 413행부터

## 함께 읽기

- [운영 자동화의 전후를 보여 주는 두 장면](personal-index-portfolio.md) — 요청 하나를 다시 추적하는 화면은 어떤 대시보드가 운영자의 질문에 답하는지 보여 준다.

[원본 Deep Knowledge/Monitoring.md](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Deep%20Knowledge/Monitoring.md) · [출처 대장](personal-deep-knowledge.md#s-99b2f65d3bd92c) · [개인 노트와 첨부](index.md#personal)
