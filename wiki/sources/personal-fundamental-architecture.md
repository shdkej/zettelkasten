---
type: literature
source_id: s-9a4bf19709cc1d
source_blob: 1b6f76f94d11bc695d1a60541cfba55f075fed70
---

# 변경 범위를 줄이는 설계는 어디에서 막힐까

새 기능 하나를 넣을 때 손댈 부분이 적은지를 설계 기준으로 삼는다. 바뀔 세부 기술을 일찍 확정하면 이 선택의 폭이 좁아진다. [원문 9–21행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Architecture.md#L9-L21)

서비스를 나누면 데이터가 오가는 길뿐 아니라 팀 사이에 빠진 소식도 챙겨야 한다. 필자는 서비스를 몇 개로 나눌지에 앞서 한 사람이 실제로 돌볼 범위를 묻는다. [원문 534–550행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Architecture.md#L534-L550)

모듈은 작은 수정 때문에 기다리는 시간을 줄이지만 개별 모듈을 이해했다고 전체의 행동을 예측할 수는 없다. 개인의 경제활동만으로 시장을 설명하기 어려운 경우에 빗댄다. [원문 892–906행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Architecture.md#L892-L906)

## 글에 나온 이미지

- [배포 절차·팀 구성·서비스 구조를 잇는 삼각형](personal-img-successtriangle.png.md) · [원문 670행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Architecture.md#L670) · 원문 경로 일치
- [마이크로서비스마다 다른 데이터 저장소를 붙인 도식](personal-img-msa.png.md) · [원문 1364행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Architecture.md#L1364) · 파일명 일치 후보

<a id="ideas"></a>

## 이 글에서 꺼낸 생각 40개

- [에이전트 하나의 실패를 따라갈 수 있어야 역할을 더 나눌 수 있다](../concepts/single-loop.md) · 기존 근거 카드
- [바뀔 가능성이 큰 결정은 교체할 자리를 남긴다](../concepts/late-binding.md) · 개념 · 9행부터
- [장애가 터진 뒤에만 설명할 수 있는 구조는 운영하기 어렵다](../concepts/z-1253.md) · 판단 · 23행부터
- [배포 이미지를 덧칠해서 만들면 이전 상태가 새로운 결과의 숨은 입력이 된다](../concepts/z-1254.md) · 판단 · 42행부터
- [프로젝트의 구조를 정하기 전에 어떤 서비스를 감당해야 하는가?](../concepts/z-1255.md) · 질문 · 82행부터
- [첫 인프라에서 사용자 관리는 공통 기능인가 서비스별 책임인가?](../concepts/z-1256.md) · 질문 · 128행부터
- [팀의 구조가 일관되면 새 구성원이 기능의 위치를 예측할 수 있다](../concepts/z-1257.md) · 판단 · 139행부터
- [서비스를 쪼갠 뒤에는 서비스 사이의 통신을 어떤 모델로 관리할까?](../concepts/z-1258.md) · 질문 · 180행부터
- [설계 규칙은 오래 지킬 정책과 바꿔도 되는 안내를 구분한다](../concepts/z-1259.md) · 판단 · 188행부터
- [요청의 흐름을 따라가면 계층마다 맡을 일을 정하기 쉽다](../concepts/z-1260.md) · 판단 · 228행부터
- [일괄 자동화가 처리하지 못한 항목은 성공한 항목과 구별해야 한다](../concepts/z-1261.md) · 판단 · 239행부터
- [최소 아키텍처에는 다음 구성 요소를 붙일 조건이 있어야 한다](../concepts/z-1262.md) · 판단 · 286행부터
- [통신 내용을 숨기는 일과 상대가 맞는지 확인하는 일은 어떻게 다른가?](../concepts/z-1263.md) · 질문 · 344행부터
- [통신 상대의 신원 확인과 사용자 권한 위임은 어떤 문제를 각각 푸는가?](../concepts/z-1264.md) · 질문 · 426행부터
- [서버를 한 대 더 두면 어느 쪽이 사용자의 세션을 아는가?](../concepts/z-1265.md) · 질문 · 468행부터
- [호출을 서비스 밖으로 빼면 함수 호출에는 없던 장애가 생긴다](../concepts/z-1266.md) · 판단 · 501행부터
- [서비스는 한 사람이 책임질 수 있는 단위로 나누되 팀 사이의 소식도 설계한다](../concepts/z-1267.md) · 판단 · 542행부터
- [둘 이상의 서비스에 흩어진 데이터를 누가 합칠까?](../concepts/z-1268.md) · 질문 · 552행부터
- [모놀리스의 수정 부담을 줄였더라도 서비스 관리 지점이 끝없이 늘면 다시 복잡해진다](../concepts/z-1269.md) · 판단 · 595행부터
- [코드 배포와 사용자에게 새 동작을 열어 주는 시점은 분리할 수 있다](../concepts/z-1270.md) · 판단 · 618행부터
- [조회와 변경의 빈도가 다르면 같은 모델로 둘 이유를 다시 묻는다](../concepts/z-1271.md) · 판단 · 625행부터
- [결제 장애가 결제 밖으로 번지지 않게 서비스 경계를 잡았다](../concepts/z-1272.md) · 사례 · 640행부터
- [서비스마다 반복하는 운영 기능은 공통 기반이 될 수 있다](../concepts/z-1273.md) · 판단 · 678행부터
- [특정 제품의 내부를 고치기 전에 어댑터로 바꿀 자리를 만들 수 있다](../concepts/z-1274.md) · 판단 · 709행부터
- [영원히 변하지 않을 요소 대신 다른 속도로 변하는 요소를 가른다](../concepts/z-1275.md) · 판단 · 752행부터
- [새 기술로 옮기는 비용에는 이전 기술을 이해하는 시간도 포함된다](../concepts/z-1276.md) · 판단 · 791행부터
- [외부 도구 수를 줄이는 일이 언제 더 좋은 선택을 막는가?](../concepts/z-1277.md) · 질문 · 828행부터
- [모듈의 자유는 서로 맞아 들어갈 제한에서 생긴다](../concepts/z-1278.md) · 판단 · 878행부터
- [부분을 따로 교체할 수 있게 하면 관리 대상 수도 늘어난다](../concepts/z-1279.md) · 판단 · 899행부터
- [공통 CRUD 모델에 확장 필드를 두면 도메인 차이를 어디까지 표현할 수 있을까?](../concepts/z-1280.md) · 질문 · 919행부터
- [모듈을 더 작게 나누면 전체 구조를 정말 더 쉽게 볼 수 있을까?](../concepts/z-1281.md) · 질문 · 947행부터
- [분산 서비스의 통합에서 분산 개발의 CI가 해 온 일을 빌릴 수 있을까?](../concepts/z-1282.md) · 질문 · 979행부터
- [폴더를 한 단계 더 중첩하는 일이 복잡성을 줄이는가?](../concepts/z-1283.md) · 질문 · 1018행부터
- [첫 실행을 그린 뒤 늘어나는 요구에 맞춰 경계를 다시 짠다](../concepts/z-1284.md) · 판단 · 1052행부터
- [교체할 수 있게 하려고 모든 라이브러리에 어댑터를 만들 필요가 있을까?](../concepts/z-1285.md) · 질문 · 1125행부터
- [스테이징에는 운영 전체보다 검증할 조건을 재현한 데이터가 유용할 수 있다](../concepts/z-1286.md) · 판단 · 1225행부터
- [상태 전이가 복잡해지면 입력과 출력 사이의 상태를 이름 붙인다](../concepts/z-1287.md) · 판단 · 1233행부터
- [라이브러리를 네트워크 API처럼 보이게 하면 무엇을 얻고 잃을까?](../concepts/z-1288.md) · 질문 · 1321행부터
- [설계의 범위가 불어나면 한 가지 실행 예제로 돌아간다](../concepts/z-1289.md) · 판단 · 1366행부터
- [모델별로 나눈 쓰기를 읽을 때마다 다시 합쳐야 할까?](../concepts/z-1290.md) · 질문 · 1469행부터

## 함께 읽기

- [일의 균형은 어느 순간에 다시 잡아야 할까](personal-human-balance.md) — 역할을 나누고 다시 협력하게 할 때 시스템과 팀 사이에서 생기는 문제를 다른 규모에서 본다.
- [문자열에서 무엇을 감추고 설계에서 무엇을 드러낼까](personal-human-reality.md) — 내부 동작을 감추는 추상화가 다음 변경을 쉽게 또는 어렵게 하는 순간을 비교할 수 있다.

[원본 Fundamental/Architecture.md](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Architecture.md) · [출처 대장](personal-fundamental.md#s-9a4bf19709cc1d) · [개인 노트와 첨부](index.md#personal)
