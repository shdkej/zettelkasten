---
type: literature
source_id: s-8b7fc4a227da3f
source_blob: ed2fa1be489849e1e3ceceb511c7bd860cf68fbe
---

# 프로그램이 실행되고 질서 있게 끝나기까지

디스크의 코드와 데이터를 메모리에 올리고 스택과 힙을 할당하는 과정을 따라가며, 저장된 프로그램과 실행 중인 프로세스를 구분한다. [원문 29–34행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Computer_Science.md#L29-L34)

C의 힙에 할당한 공간을 가리키는 주소를 잃으면 회수할 길이 사라진다. 이 설명의 적용 범위는 언어별 메모리 관리 방식에 따라 달라진다. [원문 48–59행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Computer_Science.md#L48-L59)

즉시 종료하는 신호와 종료 요청을 받아 뒷정리할 수 있는 신호의 차이를 서비스의 정상 종료에 연결한다. [원문 201–207행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Computer_Science.md#L201-L207)

<a id="ideas"></a>

## 이 글에서 꺼낸 생각 15개

- [실행 중인 프로그램에는 디스크에 없던 작업 공간이 생긴다](../concepts/z-1353.md) · 판단 · 9행부터
- [할당 주소를 잃는 것과 메모리를 돌려주는 것은 다르다](../concepts/z-1354.md) · 판단 · 48행부터
- [메모리의 남은 총량과 할당할 수 있는 연속 공간은 다르다](../concepts/z-1355.md) · 판단 · 63행부터
- [CPU 캐시와 쓰기를 모아 두는 캐시는 다른 병목을 다룬다](../concepts/z-1356.md) · 판단 · 72행부터
- [공유 메모리를 쓸 때는 데이터 전달과 접근 순서를 별도로 정한다](../concepts/z-1357.md) · 판단 · 90행부터
- [커널 구조는 기능 사이의 경계를 어디에 두느냐의 선택이다](../concepts/z-1358.md) · 판단 · 123행부터
- [프로세서의 소비 전력과 성능을 명령어 집합만으로 설명할 수 있을까?](../concepts/z-1359.md) · 질문 · 134행부터
- [리눅스에서 파일의 목적을 알면 어디서 찾고 얼마나 보존할지 판단하기 쉽다](../concepts/z-1360.md) · 판단 · 157행부터
- [증설을 예상하면 물리 디스크와 사용 공간의 경계를 분리할 수 있다](../concepts/z-1361.md) · 판단 · 181행부터
- [정상 종료에는 종료 신호를 받고 정리할 시간이 필요하다](../concepts/z-1362.md) · 판단 · 201행부터
- [디지털 기록의 수정·검색 편의는 화면과 서비스 이동의 비용을 동반한다](../concepts/z-1363.md) · 판단 · 210행부터
- [여러 변경이 함께 성공해야 한다면 트랜잭션의 경계를 정한다](../concepts/z-1364.md) · 판단 · 235행부터
- [동적 응답을 캐시에 둘 수 있는지는 요청 주소만 보고 정하기 어렵다](../concepts/z-1365.md) · 판단 · 239행부터
- [이전 버전 사용을 끝내야 한다면 만료 시점을 이용자에게 알려야 한다](../concepts/z-1366.md) · 판단 · 245행부터
- [목록 화면에서 한 번에 읽는 양을 제한한다](../concepts/bounded-query.md) · 개념 · 253행부터

## 함께 읽기

- [10만 명이 접속했다는 말로는 알 수 없는 것](personal-blog-100k-concurrent-server.md) — 프로세스의 자원을 생각한 뒤 연결을 많이 유지하는 실험에서 실제로 무엇을 쟀는지 살펴볼 수 있다.

[원본 Fundamental/Computer_Science.md](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/Fundamental/Computer_Science.md) · [출처 대장](personal-fundamental.md#s-8b7fc4a227da3f) · [개인 노트와 첨부](index.md#personal)
