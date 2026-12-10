# 다섯 가지 노트 보기

[운영 웹](https://shdkej.com/zettelkasten-pages/)의 다섯 보기에서 같은 노트 1,537개를 탐색할 수 있다. 아래 화면은 현재 디자인으로 촬영했다. [인터랙티브 HTML 다운로드](https://github.com/shdkej/zettelkasten/releases/download/note-views-2026-12-10/note-atlas.html)를 열면 GitHub에서 받은 사본으로 검색하거나 보기를 바꿀 수 있다. 이 다운로드는 해당 릴리스 시점의 디자인을 담고 있다.

## 원문별 카드

어느 문헌에서 얼마나 많은 생각을 꺼냈을까? 도구 노트에 98장, 인프라 노트에 88장이 연결돼 있다. 한 행을 누르면 원문 요약과 그 문헌을 인용한 카드 목록이 열린다. 카드가 없는 문헌도 0으로 표시한다. 한 카드가 여러 문헌을 인용하면 각 문헌의 막대에 한 번씩 들어간다. 이름과 정확한 수치를 한 줄에 두고 길이를 비교하는 방식은 Datawrapper의 표 안 막대를 참고했다. [Datawrapper 사례](https://www.datawrapper.de/docs/how-to-add-bar-charts-line-charts-to-tables)

![문헌 제목·파일명과 인용 카드 수를 함께 표시한 가로 막대](previews/sources.png)

## 주제별 분포

어떤 분야에 질문이 많이 모였을까? 원문 폴더를 행에, 판단·질문·사례·개념을 열에 놓았다. 예를 들어 아이디어 분야의 질문 96장을 숫자 한 번으로 펼칠 수 있다. 같은 주제에서 중복되는 카드는 한 번만 센다. 두 범주가 만나는 칸에 색과 값을 겹쳐 놓는 방식은 Observable Plot의 히트맵 사례에서 가져왔다. [Observable Plot 셀과 히트맵](https://observablehq.github.io/plot/marks/cell)

![열 개 주제와 네 카드 유형을 색의 농도와 고유 카드 수로 표시한 표](previews/topics.png)

## 연결 경로

‘있다는 사실까지 잊은 노트’에서 ‘에이전트의 작업 이력’까지 어떻게 이어질까? 예시의 두 노트 사이에는 실제 링크 세 단계가 있다. 출발과 도착을 검색해 바꾸거나 두 끝점을 맞바꿀 수 있다. 각 단계에서 링크의 종류와 기록된 이유를 읽을 수 있다. Gephi의 두 점 간 최단 경로 도구를 참고했다. 여기서는 링크 한 번을 한 단계로 계산한다. [Gephi 시각화 튜토리얼](https://gephi.org/tutorials/gephi-tutorial-visualization.pdf#page=19)

![선택한 두 노트 사이의 네 카드와 세 단계의 실제 링크](previews/path.png)

## 주변 지도

한 생각에서 바로 이어지는 카드를 찾는다. 화살표는 원래 링크 방향, 점선은 출처를 가리킨다. Obsidian 로컬 그래프처럼 한 노트의 이웃을 좁혀 보고, 노트를 누르면 그 노트가 중심이 된다. [Obsidian 그래프 보기](https://obsidian.md/help/plugins/graph)

![질문 카드 한 장을 중심으로 이웃과 출처를 표시한 지도](previews/near.png)

## 전체 지도

어느 주제로 건너갈지 정하기 전에 노트 전체의 위치와 연결을 훑는다. 확대하거나 점을 눌러 해당 노트의 주변으로 들어간다. 선은 기록된 연결이며 점의 위치는 배치를 위한 근사값이다. 전체와 로컬 그래프를 오가는 Obsidian의 탐색 방식을 참고했다. [Obsidian 그래프 보기](https://obsidian.md/help/plugins/graph)

![노트 전체와 주제 이름, 선택한 점의 이웃이 보이는 전체 지도](previews/all.png)
