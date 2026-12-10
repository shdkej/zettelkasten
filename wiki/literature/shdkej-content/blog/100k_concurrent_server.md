---
type: literature
source_id: s-25a8ef8c0aaf3c
source_blob: ce87456978056789d808fe82fe3d36dfea6cef1e
---

# 10만 명이 접속했다는 말로는 알 수 없는 것

축구 중계의 동시 시청자 수를 보고, 한 대의 PC에서 에코 서버 연결 10만 개를 유지할 수 있는지 묻기 시작했다. [원문 14–19행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/100k_concurrent_server.md#L14-L19)

웹소켓 실험에서 약 4만 9천 개의 실제 소켓을 확인했다. 더 늘렸을 때 클라이언트의 주소 할당 오류를 만났으므로, 이 수치를 서버의 처리 한계로 단정하기 어렵다. [원문 320–335행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/100k_concurrent_server.md#L320-L335)

연결을 몇 개 유지했는지와 초당 얼마나 빨리 처리하는지는 별도로 재야 한다. 1만 접속 시험에서는 서버 구현을 바꿔도 약 0.7초였고 CPU 사용률은 달라졌다. [원문 482–494행](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/100k_concurrent_server.md#L482-L494)

## 함께 읽기

- [프로그램이 실행되고 질서 있게 끝나기까지](../Fundamental/Computer_Science.md) — 프로세스의 자원을 생각한 뒤 연결을 많이 유지하는 실험에서 실제로 무엇을 쟀는지 살펴볼 수 있다.
- 이 자료를 인용한 카드 · [부하 시험의 숫자에는 어떤 일을 시켰는지 붙인다](../../../concepts/workload-shape.md)

[원본 blog/100k_concurrent_server.md](https://github.com/shdkej/knowledge-lab/blob/5f023aa358bb73332f08915902c486fe82ed3eee/source/shdkej-content/blog/100k_concurrent_server.md) · [출처 대장](../../../sources/personal-blog.md#s-25a8ef8c0aaf3c) · [문헌 메모 목차](../index.md)
