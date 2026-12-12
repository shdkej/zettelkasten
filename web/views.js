"use strict";

const cardKinds = ["판단", "질문", "사례", "개념"];
const kindKey = { 판단: "idea", 질문: "question", 사례: "case", 개념: "concept" };
const folderNames = {
  Idea: "아이디어",
  Integration: "일과 도구",
  Fundamental: "기술 기초",
  Health: "생활과 건강",
  Human: "사람과 판단",
  "Deep Knowledge": "깊이 읽기",
  Communication: "소통",
  blog: "블로그",
  img: "그림 자료",
  "/": "루트 문헌",
};

function sourceGroups(allNotes, edges) {
  const byId = new Map(allNotes.map((n) => [n.id, n]));
  const rows = new Map(),
    topics = new Map();
  for (const note of allNotes.filter((n) => n.type === "문헌")) {
    const topic = note.group.includes("/") ? note.group.split("/")[0] : "/";
    rows.set(note.id, { note, topic, ids: new Set() });
    if (!topics.has(topic))
      topics.set(topic, new Map(cardKinds.map((k) => [k, new Set()])));
  }
  for (const [start, end, kind] of edges) {
    if (kind !== "출처") continue;
    const row = rows.get(end),
      note = byId.get(start);
    if (!row || !cardKinds.includes(note?.type)) continue;
    row.ids.add(start);
    topics.get(row.topic).get(note.type).add(start);
  }
  const sources = [...rows.values()].sort(
    (a, b) =>
      b.ids.size - a.ids.size || a.note.title.localeCompare(b.note.title, "ko"),
  );
  return { sources, topics };
}

function shortestPath(out, start, end) {
  if (!out.has(start) || !out.has(end)) return null;
  const previous = new Map([[start, null]]),
    queue = [start];
  for (let i = 0; i < queue.length && !previous.has(end); i++) {
    for (const edge of out.get(queue[i])) {
      const next = edge[1];
      if (previous.has(next)) continue;
      previous.set(next, edge);
      queue.push(next);
    }
  }
  if (!previous.has(end)) return null;
  const path = [];
  for (let id = end; id !== start; id = previous.get(id)[0])
    path.push(previous.get(id));
  return path.reverse();
}

function exampleDestination(start) {
  // Prefer a short editorial chain with several independently readable cards.
  const seen = new Set([start]),
    queue = [[start, 0]];
  let candidate = null;
  for (let i = 0; i < queue.length; i++) {
    const [id, depth] = queue[i];
    if (depth === 3) return id;
    for (const edge of outgoing.get(id)) {
      if (edge[2] !== "이어 읽기" || seen.has(edge[1])) continue;
      seen.add(edge[1]);
      candidate = edge[1];
      queue.push([edge[1], depth + 1]);
    }
  }
  return candidate || outgoing.get(start)[0]?.[1] || "";
}

function subheading(title, help) {
  const head = create("header", "lens-head");
  head.append(create("h2", "", title), create("p", "", help));
  return head;
}
function readFromView(id, extras = {}) {
  const params = Object.fromEntries(
    new URLSearchParams(location.hash.slice(1)),
  );
  delete params.note;
  delete params.map;
  go(id, mode, { ...params, ...extras });
  if (matchMedia("(max-width:820px)").matches) {
    requestAnimationFrame(() => $("reader").scrollIntoView({ block: "start" }));
  }
}
function sourceView(host) {
  const { sources } = distribution;
  const heading = subheading(
    "어느 원문에서 카드가 많이 나왔을까?",
    "막대는 각 문헌을 인용한 카드 수와 유형 비율입니다. 같은 카드가 여러 문헌을 인용할 수 있습니다. 문헌을 눌러 카드를 보세요.",
  );
  const label = create("label", "lens-filter", "문헌 찾기");
  const input = create("input");
  input.type = "search";
  input.placeholder = "제목 또는 파일명";
  input.value = sourceFilter;
  label.append(input);
  const rows = create("div", "source-rows");
  const count = create("span", "lens-counter");
  count.setAttribute("role", "status");
  const tools = create("div", "lens-tools");
  tools.append(label, count);
  const legend = create("div", "source-legend");
  legend.setAttribute("aria-hidden", "true");
  for (const k of cardKinds) {
    const item = create("span");
    item.append(create("i", kindKey[k]), document.createTextNode(k));
    legend.append(item);
  }
  host.append(heading, tools, legend, rows);
  function update() {
    const query = input.value.toLocaleLowerCase().trim();
    sourceFilter = input.value;
    const visible = sources.filter(({ note: n, topic }) =>
      (n.title + " " + n.group + " " + (folderNames[topic] || ""))
        .toLocaleLowerCase()
        .includes(query),
    );
    count.textContent = fmt(visible.length) + "개 문헌";
    rows.replaceChildren();
    const maxCount = Math.max(1, sources[0].ids.size);
    for (const { note, topic, ids } of visible) {
      const b = create("button", "source-row");
      b.setAttribute("aria-pressed", String(selected.id === note.id));
      const heading = create("span", "source-name");
      const folder = folderNames[topic] || topic;
      heading.append(
        create("strong", "", note.title),
        create("small", "", folder + " · " + note.group),
      );
      const track = create("span", "bar-track");
      const byKind = new Map(cardKinds.map((k) => [k, 0]));
      for (const id of ids) {
        const t = notes.get(id)?.type;
        if (byKind.has(t)) byKind.set(t, byKind.get(t) + 1);
      }
      if (ids.size) {
        const stack = create("span", "bar-stack");
        stack.style.width = (100 * ids.size) / maxCount + "%";
        for (const k of cardKinds) {
          const n = byKind.get(k);
          if (!n) continue;
          const seg = create("span", "bar-seg");
          seg.dataset.kind = kindKey[k];
          seg.style.flexGrow = String(n);
          stack.append(seg);
        }
        track.append(stack);
      }
      const breakdown = cardKinds
        .filter((k) => byKind.get(k))
        .map((k) => k + " " + byKind.get(k))
        .join(" · ");
      if (breakdown) track.title = breakdown;
      b.append(heading, track, create("span", "count", ids.size + "장"));
      b.onclick = () => readFromView(note.id);
      rows.append(b);
    }
    if (!visible.length)
      rows.append(create("p", "lens-empty", "일치하는 문헌이 없습니다."));
  }
  input.oninput = update;
  update();
}

function topicView(host, params) {
  const { topics } = distribution;
  const topic = params.get("topic"),
    kind = params.get("kind");
  host.append(
    subheading(
      "어느 주제에 어떤 생각이 쌓였을까?",
      "행은 원문의 폴더, 열은 카드 유형입니다. 진한 칸일수록 카드가 많습니다. 숫자를 누르면 해당 카드를 볼 수 있습니다.",
    ),
  );
  const table = create("table", "topic-table"),
    head = table.createTHead().insertRow(),
    body = table.createTBody();
  const topicHead = create("th", "", "원문 주제");
  topicHead.scope = "col";
  head.append(topicHead);
  for (const title of cardKinds) {
    const th = create("th");
    th.scope = "col";
    const span = create("span", "col-head");
    span.append(create("i", kindKey[title]), document.createTextNode(title));
    th.append(span);
    head.append(th);
  }
  const counts = [...topics]
    .map(([key, cols]) => ({
      key,
      cols,
      total: [...cols.values()].reduce((s, ids) => s + ids.size, 0),
    }))
    .sort((a, b) => b.total - a.total);
  const max = Math.max(
    1,
    ...counts.flatMap((r) => [...r.cols.values()].map((ids) => ids.size)),
  );
  for (const { key, cols } of counts) {
    const row = body.insertRow(),
      th = create("th", "", folderNames[key] || key);
    th.scope = "row";
    row.append(th);
    for (const k of cardKinds) {
      const v = cols.get(k).size,
        b = create("button", "heat-cell", String(v));
      const level = v ? Math.ceil(6 * Math.sqrt(v / max)) : 0;
      b.dataset.level = level;
      b.dataset.kind = kindKey[k];
      b.setAttribute(
        "aria-label",
        (folderNames[key] || key) + " " + k + " " + v + "장",
      );
      b.setAttribute("aria-pressed", String(topic === key && kind === k));
      b.onclick = () => {
        go(selected.id, "topics", { topic: key, kind: k });
        requestAnimationFrame(() => {
          const list = $("lens").querySelector(".cell-list");
          if (list) $("lens").scrollTo(0, list.offsetTop - 18);
        });
      };
      row.insertCell().append(b);
    }
  }
  host.append(
    table,
    create(
      "p",
      "method",
      "한 주제에서 여러 원문이 같은 카드를 인용해도 그 칸에서는 한 번만 셉니다.",
    ),
  );
  const ids = topics.get(topic)?.get(kind);
  if (!ids) return;
  const list = create("section", "cell-list");
  const listHead = create("h3");
  listHead.append(
    create("i", kindKey[kind]),
    document.createTextNode(
      (folderNames[topic] || topic) + " · " + kind + " " + fmt(ids.size) + "장",
    ),
  );
  list.append(listHead);
  if (!ids.size)
    list.append(create("p", "lens-empty", "이 칸에 해당하는 카드가 없습니다."));
  const back = create("button", "matrix-back", "분포표로 돌아가기 ↑");
  back.onclick = () => {
    $("lens").scrollTop = 0;
    table
      .querySelector('[aria-pressed="true"]')
      ?.focus({ preventScroll: true });
  };
  list.append(back);
  for (const id of ids) {
    const n = notes.get(id),
      button = create("button", "pick-note", n.title);
    button.append(create("small", "", id));
    button.onclick = () => readFromView(id);
    list.append(button);
  }
  host.append(list);
}

function endpoint(label, id, onSelect) {
  const box = create("details", "endpoint"),
    summary = create("summary"),
    node = notes.get(id);
  summary.append(
    create("small", "", label),
    create("strong", "", node?.title || "노트 선택"),
    create("span", "change-end", "변경"),
  );
  const search = create("input");
  search.type = "search";
  search.placeholder = "제목 또는 카드 번호";
  search.setAttribute("aria-label", label + " 검색");
  const choices = create("div", "endpoint-choices");
  function paint() {
    let matches = graph.notes.filter((n) =>
      n.search.includes(search.value.trim().toLocaleLowerCase()),
    );
    if (search.value.trim()) {
      const q = search.value.trim().toLocaleLowerCase();
      const score = (n) =>
        n.id.toLocaleLowerCase() === q
          ? 0
          : n.title.toLocaleLowerCase().includes(q)
            ? 1
            : 2;
      matches = matches.sort((a, b) => score(a) - score(b));
    }
    choices.replaceChildren();
    if (!matches.length)
      choices.append(create("p", "lens-empty", "검색 결과가 없습니다."));
    for (const n of matches.slice(0, 25)) {
      const b = create("button", "pick-note", n.title);
      b.append(create("small", "", n.id.startsWith("Z-") ? n.id : n.type));
      b.onclick = () => onSelect(n.id);
      choices.append(b);
    }
    if (matches.length > 25)
      choices.append(
        create(
          "p",
          "method",
          "앞의 25개를 표시합니다. 검색어로 범위를 좁힐 수 있습니다.",
        ),
      );
  }
  box.ontoggle = () => {
    if (box.open) {
      paint();
      search.focus({ preventScroll: true });
    }
  };
  search.oninput = paint;
  search.onkeydown = (e) => {
    if (e.key === "Enter") choices.querySelector("button")?.click();
  };
  box.append(summary, search, choices);
  return box;
}
function pathView(host, params) {
  const start = notes.has(params.get("from"))
    ? params.get("from")
    : selected.id;
  const requestedEnd = params.get("to");
  const end = requestedEnd
    ? notes.has(requestedEnd)
      ? requestedEnd
      : ""
    : exampleDestination(start);
  host.append(
    subheading(
      "두 노트는 어떤 경로로 이어질까?",
      "기록된 링크의 화살표를 따라 가장 적은 단계로 이어지는 경로 하나를 찾습니다.",
    ),
  );
  const form = create("div", "endpoints");
  const change = (from, to) => go(selected.id, "path", { from, to });
  form.append(endpoint("출발 노트", start, (id) => change(id, end)));
  const swap = create("button", "swap", "⇄");
  swap.setAttribute("aria-label", "출발과 도착 바꾸기");
  swap.title = "출발과 도착 바꾸기";
  swap.disabled = !end;
  swap.onclick = () => change(end, start);
  form.append(
    swap,
    endpoint("도착 노트", end, (id) => change(start, id)),
  );
  host.append(form);
  if (!end) {
    host.append(
      create("p", "lens-empty", "도착 노트를 골라 경로를 확인하세요."),
    );
    return;
  }
  const path = shortestPath(outgoing, start, end);
  if (!path) {
    host.append(
      create(
        "p",
        "lens-empty",
        "이 방향으로 이어지는 경로가 없습니다. 출발과 도착을 바꾸거나 다른 노트를 골라 보세요.",
      ),
    );
    return;
  }
  const result = create("section", "path-result");
  result.append(
    create(
      "h3",
      "",
      path.length ? "최단 경로 · " + path.length + "단계" : "같은 노트 · 0단계",
    ),
  );
  const track = create("ol", "journey");
  const ids = [start, ...path.map((e) => e[1])];
  for (let i = 0; i < ids.length; i++) {
    const n = notes.get(ids[i]),
      stop = create("li", "journey-stop");
    const b = create("button", "journey-card");
    const kind = bucket(n);
    b.dataset.kind = kind;
    const meta = create("span", "journey-meta");
    meta.append(
      create("i", kind),
      document.createTextNode(
        n.type + (n.id.startsWith("Z-") ? " · " + n.id : ""),
      ),
    );
    b.append(meta, create("strong", "", n.title));
    b.setAttribute("aria-pressed", String(n.id === selected.id));
    b.onclick = () => readFromView(n.id, { from: start, to: end });
    stop.append(b);
    if (i < path.length) {
      const e = path[i],
        rel = create("div", "step-reason");
      rel.append(create("b", "", e[2]));
      if (e[3]) rel.append(document.createTextNode(" " + e[3]));
      stop.append(rel);
    }
    track.append(stop);
  }
  result.append(track);
  host.append(result);
}
if (typeof module !== "undefined")
  module.exports = { sourceGroups, shortestPath };
