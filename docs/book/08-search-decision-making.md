<a id="ch08"></a>

# 8장 탐색과 순차적 의사결정

나중의 선택을 바꾸는 행동은 당장의 보상만으로 비교하기 어렵습니다. 경로 탐색에서는 누적 비용을, 불확실한 환경에서는 행동 뒤에 가능한 상태와 보상을 따집니다.

선택의 가치는 당장 받는 보상에 이후의 기대 보상을 더해 계산합니다. 미래에 받을 보상에 할인 계수 γ를 매 단계 곱하면, 두 단계 뒤의 1점은 지금 기준으로 γ²점입니다. 같은 경로라도 시간에 부여하는 가치에 따라 순위가 바뀝니다.

<a id="s8-1"></a>

## 8.1 자료구조와 탐색 비용

그래프를 인접 목록으로 표현하고 큐와 방문 기록을 사용해 같은 상태의 반복 탐색을 막습니다.

**더 읽기**　[Algorithms & Data Structures](../foundations/F1-ai-computational/F1.2-algorithms-artificial-intelligence.md#tech-algorithms)

<a id="ex8-1"></a>

### 8.1 연습 문제

A에서 B와 C로, B와 C에서 각각 D로 가는 간선이 있습니다. 큐에 넣을 때 방문을 기록한다면 D는 몇 번 들어갈까요?

<details>
<summary>풀이</summary>

한 번입니다. 먼저 D를 발견한 시점에 표시하므로 다른 경로에서 다시 발견해도 큐에 넣지 않습니다.

</details>

<a id="s8-2"></a>

## 8.2 상태 공간과 최단 경로

너비 우선 탐색(BFS)은 출발점에서 한 번에 갈 수 있는 곳을 먼저 살핀 뒤 두 번, 세 번 이동하는 경로로 넓혀 갑니다. 모든 간선의 비용이 같으면 이동 횟수가 가장 적은 경로가 비용도 가장 낮습니다. 버스 노선에서 환승 횟수와 이동 시간을 각각 최소화할 때 같은 경로가 나올까요?

[UC Berkeley CS188 교재 1.3.2절](https://inst.eecs.berkeley.edu/~cs188/textbook/search/uninformed.html)에서 큐에 남는 노드 수와 최적 경로를 보장하는 조건을 확인하세요.

**더 읽기**　[Artificial Intelligence & Search](../foundations/F1-ai-computational/F1.2-algorithms-artificial-intelligence.md#tech-ai-search)

<a id="ex8-2"></a>

### 8.2 연습 문제

방향 간선 A→B, A→C, B→D, C→E, E→D를 그리세요. A부터 깊이별로 방문한 정점과 부모를 적어 D까지의 최단 경로를 복원하세요. B→D를 지우면 거리가 어떻게 바뀌나요?

**관련 실습**　[BFS 방문 순서와 최단 경로](../foundations/F1-ai-computational.md#너비-우선-탐색bfs)

<a id="s8-3"></a>

## 8.3 상태, 보상과 순차 의사결정

한 번의 이익과 여러 단계 뒤의 결과가 다를 때 어떤 행동을 고를지 계산합니다.

**더 읽기**　[상태, 보상과 순차 의사결정](../foundations/F1-ai-computational/F1.2-algorithms-artificial-intelligence.md#sequential-decisions)

<a id="ex8-3"></a>

### 8.3 연습 문제

지금 4점을 받는 선택과 한 단계 뒤에 8점을 받는 선택이 있습니다. 두 선택이 동점이 되는 할인 계수는 얼마인가요?

<details>
<summary>풀이</summary>

4와 8의 할인 가치를 같게 두면 할인 계수는 0.5입니다.

</details>

<a id="q08"></a>

## 8장 확인 문제

한 경로는 지금 5점을 받고 끝납니다. 다른 경로는 지금 1점, 다음 단계에서 확실히 6점을 받습니다. 할인 계수가 1일 때와 0.5일 때 선택을 비교하세요.

<details>
<summary>풀이</summary>

미래 보상에 곱하는 계수 γ가 1이면 두 번째 경로가 7점으로 이깁니다. γ가 0.5면 두 번째 경로는 4점이므로 첫 번째 경로가 유리합니다.

</details>
