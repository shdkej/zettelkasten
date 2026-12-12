"use strict";
const $ = (id) => document.getElementById(id);
const style = getComputedStyle(document.documentElement);
const token = (name) => style.getPropertyValue("--" + name).trim();
const graphInk = {
  ink: token("ink"),
  secondary: token("ink-secondary"),
  muted: token("ink-muted"),
  canvas: token("canvas"),
  line: token("line-soft"),
  sky: token("accent-sky"),
  sourceSoft: token("type-source-soft"),
  types: {
    idea: token("type-idea"),
    question: token("type-question"),
    case: token("type-case"),
    source: token("type-source"),
  },
  labelFont: "600 12px " + token("sans"),
};
const fmt = (n) => n.toLocaleString("ko-KR");
const bucket = (n) =>
  ({ 질문: "question", 사례: "case", 판단: "idea", 개념: "idea" })[n.type] ||
  "source";
const create = (tag, cls, value) => {
  const item = document.createElement(tag);
  if (cls) item.className = cls;
  if (value !== undefined) item.textContent = value;
  return item;
};
let graph,
  notes,
  outgoing,
  incoming,
  selected,
  mode,
  distribution,
  sourceFilter = "",
  nearPage = 0,
  matches,
  limit,
  hover;
let view = { zoom: 1, x: 0, y: 0 };
const stage = $("stage"),
  canvas = $("sky");
const context = canvas.getContext("2d");
let drawFrame = 0;

function github(path) {
  return (
    "https://github.com/shdkej/zettelkasten/blob/" + graph.revision + "/" + path
  );
}
function external(label, href, cls) {
  const a = create("a", cls, label);
  a.href = href;
  a.target = "_blank";
  a.rel = "noopener noreferrer";
  return a;
}
function go(id, nextMode = "near", extras = {}) {
  $("results").hidden = true;
  const params = new URLSearchParams({ note: id });
  if (nextMode !== "near") params.set("map", nextMode);
  for (const [key, value] of Object.entries(extras))
    if (value) params.set(key, value);
  const next = "#" + params;
  if (location.hash !== next) location.hash = next;
  else route();
}
function route() {
  if (!graph) return;
  $("results").hidden = true;
  if (document.activeElement === $("search")) $("search").blur();
  const params = new URLSearchParams(location.hash.slice(1));
  const id = params.get("note");
  selected = notes.get(id) || notes.get("Z-2340") || graph.notes[0];
  const oldMode = mode;
  const requested = params.get("map");
  mode = ["near", "all", "sources", "topics", "path"].includes(requested)
    ? requested
    : "near";
  nearPage = 0;
  for (const b of document.querySelectorAll(".switch button"))
    b.setAttribute("aria-pressed", String(b.id === mode));
  canvas.hidden = mode !== "all";
  $("global-controls").hidden = mode !== "all";
  $("neighborhood").hidden = mode !== "near";
  const custom = mode !== "all" && mode !== "near";
  const panel = $("lens");
  panel.hidden = !custom;
  $("pagination").hidden = true;
  document.querySelector(".map-foot").hidden = custom;
  if (custom) {
    const savedScroll = oldMode === mode ? panel.scrollTop : 0;
    panel.replaceChildren();
    ({ sources: sourceView, topics: topicView, path: pathView })[mode](
      panel,
      params,
    );
    panel.scrollTop = savedScroll;
  }
  $("guide").textContent =
    mode === "all"
      ? "드래그로 이동 · 점을 눌러 읽기"
      : "화살표를 따라 노트 열기";
  renderDetail();
  renderMap();
  $("reader").scrollTop = 0;
  document.title = selected.title + " · 제텔카스텐";
}
function other(edge, id) {
  return notes.get(edge[0] === id ? edge[1] : edge[0]);
}
function section(title, count) {
  const box = create("section", "detail-section");
  box.append(create("h3", "", title + "  ·  " + fmt(count)));
  return box;
}
function connectionList(title, list) {
  if (!list.length) return;
  const block = section(title, list.length);
  for (const edge of list) {
    const peer = other(edge, selected.id);
    const b = create("button", "related");
    const head = create("span", "related-head");
    head.append(create("i", bucket(peer)), create("span", "", peer.title));
    b.append(head);
    b.append(create("small", "", edge[3] || edge[2]));
    b.onclick = () => go(peer.id);
    block.append(b);
  }
  $("detail").append(block);
}
function renderDetail() {
  const node = selected;
  const panel = $("detail");
  const kind = node.type === "개념" ? "concept" : bucket(node);
  const meta = create("div", "tag");
  const pill = create("span", "type-pill");
  pill.dataset.kind = kind;
  pill.append(create("i", kind), create("span", "", node.type));
  meta.append(pill, create("code", "", node.id.startsWith("Z-") ? node.id : ""));
  panel.replaceChildren(meta, create("h2", "", node.title));
  for (const paragraph of node.body) panel.append(create("p", "", paragraph));
  const actions = create("div", "reader-actions");
  if (graph.notePages) {
    const full = create("a", "link-out", "노트 전문 읽기");
    full.href = "./notes/" + encodeURIComponent(node.id) + ".html";
    actions.append(full);
  } else {
    actions.append(external("GitHub에서 읽기 ↗", github(node.path), "link-out"));
  }
  const mapLink = create("button", "back-map", "지도에서 보기 ↑");
  mapLink.onclick = () => {
    go(node.id);
    $("map-title").scrollIntoView({ block: "start" });
    $("near").focus({ preventScroll: true });
  };
  actions.append(mapLink);
  panel.append(actions);
  const out = outgoing.get(node.id),
    inc = incoming.get(node.id);
  connectionList(
    "이 노트가 연결한 노트",
    out.filter((e) => e[2] !== "출처"),
  );
  connectionList(
    "이 노트를 인용하거나 연결한 노트",
    inc.filter((e) => e[2] !== "출처"),
  );
  connectionList(
    "출처 문헌",
    out.filter((e) => e[2] === "출처"),
  );
  connectionList(
    "이 문헌에서 꺼낸 카드",
    inc.filter((e) => e[2] === "출처"),
  );
  if (out.length + inc.length === 0)
    panel.append(create("p", "", "기록된 연결이 없습니다."));
  if (node.refs.length) {
    const refs = create("details", "detail-section refs");
    const access = graph.notePages ? " · 저장소 권한 필요" : "";
    refs.append(create("summary", "", "원문 위치  ·  " + node.refs.length + access));
    for (const [label, url] of node.refs) refs.append(external(label, url));
    panel.append(refs);
  }
}
function peersOf(id) {
  const list = [...outgoing.get(id), ...incoming.get(id)];
  list.sort((a, b) => Number(a[2] === "출처") - Number(b[2] === "출처"));
  const peers = new Map();
  for (const edge of list) {
    const n = other(edge, id);
    if (!peers.has(n.id)) peers.set(n.id, { n, edges: [] });
    peers.get(n.id).edges.push(edge);
  }
  return [...peers.values()];
}

const NS = "http://www.w3.org/2000/svg";
function svg(tag, attrs) {
  const item = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) item.setAttribute(k, v);
  return item;
}
function nearMap() {
  const w = stage.clientWidth,
    h = stage.clientHeight;
  if (!w || !h) return;
  const narrow = w < 590;
  const perPage = narrow ? 4 : 6;
  const peers = peersOf(selected.id);
  const pages = Math.max(1, Math.ceil(peers.length / perPage));
  nearPage = Math.max(0, Math.min(nearPage, pages - 1));
  const visible = peers.slice(nearPage * perPage, (nearPage + 1) * perPage);
  const fieldHeight = pages > 1 ? h - 48 : h;
  const group = $("points"),
    wires = $("wires");
  group.replaceChildren();
  wires.replaceChildren();
  const defs = svg("defs", {});
  function arrowMarker(id, fill) {
    const marker = svg("marker", {
      id,
      viewBox: "0 0 8 8",
      refX: 7,
      refY: 4,
      markerWidth: 7,
      markerHeight: 7,
      orient: "auto-start-reverse",
    });
    marker.append(svg("path", { d: "M0,0 L8,4 L0,8 Z", fill }));
    return marker;
  }
  defs.append(
    arrowMarker("tip", "var(--ink-secondary)"),
    arrowMarker("tip-source", "var(--type-source)"),
  );
  wires.append(defs);
  const boxes = new Map();
  function point(n, x, y, center) {
    const kind = bucket(n);
    const el = create("button", "node" + (center ? " center" : ""));
    el.dataset.kind = kind;
    el.style.left = x + "px";
    el.style.top = y + "px";
    el.style.setProperty(
      "--width",
      Math.min(
        center ? 214 : 180,
        w * (narrow ? (center ? 0.57 : 0.443) : center ? 0.24 : 0.225),
      ) + "px",
    );
    const cap = create("span", "caption");
    cap.append(
      create("i", kind),
      document.createTextNode(
        (center ? "선택 · " : "") + (n.id.startsWith("Z-") ? n.id : n.type),
      ),
    );
    el.append(cap, create("strong", "", n.title));
    el.title = n.title;
    el.setAttribute(
      "aria-label",
      (center ? "본문 읽기 · " : "노트 열기 · ") + n.title,
    );
    el.onclick = () => {
      if (center) {
        $("reader").focus();
        $("reader").scrollIntoView({ block: "nearest" });
      } else go(n.id);
    };
    group.append(el);
    boxes.set(n.id, { x, y, w: el.offsetWidth / 2, h: el.offsetHeight / 2 });
  }
  point(selected, w * 0.5, fieldHeight * 0.49, true);
  visible.forEach(({ n }, i) => {
    const col = i % 2,
      row = Math.floor(i / 2);
    const totalRows = Math.ceil(visible.length / 2);
    const xpos = narrow ? (col ? 0.745 : 0.255) : col ? 0.812 : 0.188;
    let ypos;
    if (narrow) ypos = row === 0 ? 0.185 : 0.8;
    else if (totalRows === 1) ypos = col ? 0.69 : 0.29;
    else if (totalRows === 2) ypos = row === 0 ? 0.28 : 0.72;
    else ypos = [0.16, 0.495, 0.825][row];
    point(n, xpos * w, ypos * fieldHeight, false);
  });
  for (const { n, edges } of visible) {
    const a = boxes.get(selected.id),
      b = boxes.get(n.id);
    const dx = b.x - a.x,
      dy = b.y - a.y;
    function end(box, sign) {
      const t = Math.min(
        (box.w + 3) / Math.max(0.01, Math.abs(dx)),
        (box.h + 3) / Math.max(0.01, Math.abs(dy)),
      );
      return [box.x + sign * t * dx, box.y + sign * t * dy];
    }
    const [x1, y1] = end(a, 1),
      [x2, y2] = end(b, -1);
    const isSource = edges.every((e) => e[2] === "출처");
    const marker = isSource ? "url(#tip-source)" : "url(#tip)";
    const attr = {
      x1,
      y1,
      x2,
      y2,
      stroke: isSource ? "var(--type-source)" : "var(--ink-muted)",
      "stroke-width": 1.6,
    };
    if (edges.some((e) => e[0] === selected.id)) attr["marker-end"] = marker;
    if (edges.some((e) => e[1] === selected.id)) attr["marker-start"] = marker;
    if (isSource) attr["stroke-dasharray"] = "4 4";
    wires.append(svg("line", attr));
  }
  $("pagination").hidden = pages === 1;
  $("slice").textContent = nearPage + 1 + " / " + pages;
  $("prev-neighbors").disabled = nearPage === 0;
  $("next-neighbors").disabled = nearPage === pages - 1;
}
function transform() {
  const w = stage.clientWidth,
    h = stage.clientHeight,
    b = graph.bounds;
  const s =
    Math.min((w - 36) / (b.right - b.left), (h - 38) / (b.bottom - b.top)) *
    view.zoom;
  return {
    s,
    ox: w / 2 + view.x - (s * (b.right + b.left)) / 2,
    oy: h / 2 + view.y - (s * (b.bottom + b.top)) / 2,
  };
}
function drawAll() {
  drawFrame = 0;
  if (mode !== "all") return;
  const w = stage.clientWidth,
    h = stage.clientHeight,
    dpr = Math.min(window.devicePixelRatio || 1, 2);
  if (!w || !h) return;
  if (
    canvas.width !== Math.round(w * dpr) ||
    canvas.height !== Math.round(h * dpr)
  ) {
    canvas.width = Math.round(w * dpr);
    canvas.height = Math.round(h * dpr);
  }
  context.setTransform(dpr, 0, 0, dpr, 0, 0);
  context.clearRect(0, 0, w, h);
  const { s, ox, oy } = transform();
  const xy = (n) => [ox + n.xy[0] * s, oy + n.xy[1] * s];
  const focus = hover || selected;
  context.lineWidth = 0.6;
  context.beginPath();
  function segment(a, b) {
    context.moveTo(...xy(a));
    context.lineTo(...xy(b));
  }
  for (const [a, b] of graph.edges) segment(notes.get(a), notes.get(b));
  context.strokeStyle = graphInk.line;
  context.stroke();
  context.beginPath();
  const peers = new Set(peersOf(focus.id).map(({ n }) => n.id));
  for (const id of peers) segment(focus, notes.get(id));
  context.strokeStyle = graphInk.secondary;
  context.lineWidth = 1.35;
  context.stroke();
  function drawPoint(n, highlighted) {
    const [x, y] = xy(n);
    if (x < -10 || y < -10 || x > w + 10 || y > h + 10) return;
    const kind = bucket(n);
    const radius =
      Math.min(5, Math.max(2, s * 2.25)) +
      (kind === "source" ? 1 : 0) +
      (highlighted ? 0.9 : 0);
    const tone = graphInk.types[kind] || graphInk.muted;
    context.globalAlpha = highlighted ? 1 : 0.78;
    context.beginPath();
    if (kind === "case") {
      context.rect(x - radius, y - radius, radius * 2, radius * 2);
    } else if (kind === "question") {
      context.moveTo(x, y - radius * 1.25);
      context.lineTo(x + radius * 1.25, y);
      context.lineTo(x, y + radius * 1.25);
      context.lineTo(x - radius * 1.25, y);
      context.closePath();
    } else {
      context.arc(x, y, radius, 0, 2 * Math.PI);
    }
    context.fillStyle = kind === "source" ? graphInk.sourceSoft : tone;
    context.fill();
    if (kind === "source") {
      context.lineWidth = highlighted ? 1.8 : 1.35;
      context.strokeStyle = highlighted ? graphInk.ink : tone;
      context.stroke();
    } else if (highlighted) {
      context.lineWidth = 1.4;
      context.strokeStyle = graphInk.ink;
      context.stroke();
    }
  }
  for (const n of graph.notes) {
    if (!peers.has(n.id) && n.id !== focus.id) drawPoint(n, false);
  }
  for (const id of peers) {
    const peer = notes.get(id);
    if (peer) drawPoint(peer, true);
  }
  context.globalAlpha = 1;
  if (view.zoom < 2) {
    context.font = graphInk.labelFont;
    context.textAlign = "center";
    context.lineWidth = 3.5;
    for (const [label, x, y] of graph.regions) {
      context.strokeStyle = graphInk.canvas;
      context.strokeText(label, ox + x * s, oy + y * s);
      context.fillStyle = graphInk.ink;
      context.fillText(label, ox + x * s, oy + y * s);
    }
  }
  const [x, y] = xy(focus);
  context.beginPath();
  context.arc(x, y, 8.5, 0, 2 * Math.PI);
  context.fillStyle = graphInk.canvas;
  context.fill();
  context.beginPath();
  context.arc(x, y, 6.5, 0, 2 * Math.PI);
  context.fillStyle = graphInk.types[bucket(focus)] || graphInk.sky;
  context.fill();
  context.strokeStyle = graphInk.ink;
  context.lineWidth = 2;
  context.stroke();
  const text =
    focus.title.length > 25 ? focus.title.slice(0, 25) + "…" : focus.title;
  context.font = graphInk.labelFont;
  context.textAlign = "left";
  const width = context.measureText(text).width + 14;
  const lx = Math.max(3, Math.min(w - width - 3, x + 10)),
    ly = Math.max(23, Math.min(h - 4, y - 5));
  if (x >= 0 && x <= w && y >= 0 && y <= h) {
    context.fillStyle = graphInk.ink;
    context.fillRect(lx, ly - 18, width, 23);
    context.fillStyle = graphInk.canvas;
    context.fillText(text, lx + 7, ly - 2);
  }
}
function redraw() {
  if (!drawFrame) drawFrame = requestAnimationFrame(drawAll);
}
function renderMap() {
  if (mode === "all") {
    $("pagination").hidden = true;
    redraw();
  } else if (mode === "near") nearMap();
}
function changeZoom(
  factor,
  x = stage.clientWidth / 2,
  y = stage.clientHeight / 2,
) {
  const prev = view.zoom;
  view.zoom = Math.min(14, Math.max(0.65, view.zoom * factor));
  const r = view.zoom / prev;
  view.x = (view.x + stage.clientWidth / 2 - x) * r + x - stage.clientWidth / 2;
  view.y =
    (view.y + stage.clientHeight / 2 - y) * r + y - stage.clientHeight / 2;
  redraw();
}
function nearest(x, y) {
  const { s, ox, oy } = transform();
  let best = null,
    min = 121;
  for (const n of graph.notes) {
    const dist = (ox + n.xy[0] * s - x) ** 2 + (oy + n.xy[1] * s - y) ** 2;
    if (dist < min) {
      best = n;
      min = dist;
    }
  }
  return best;
}
let drag = null;
canvas.addEventListener("pointerdown", (e) => {
  if (!e.isPrimary) return;
  drag = { x: e.clientX, y: e.clientY, ox: view.x, oy: view.y, moved: false };
  canvas.setPointerCapture(e.pointerId);
});
canvas.addEventListener("pointermove", (e) => {
  if (drag) {
    const dx = e.clientX - drag.x,
      dy = e.clientY - drag.y;
    drag.moved ||= Math.hypot(dx, dy) > 4;
    if (drag.moved) {
      view.x = drag.ox + dx;
      view.y = drag.oy + dy;
      hover = null;
      redraw();
    }
  } else {
    const next = nearest(e.offsetX, e.offsetY);
    if (hover !== next) {
      hover = next;
      redraw();
    }
  }
});
canvas.addEventListener("pointerup", (e) => {
  if (!drag) return;
  const pick = !drag.moved && nearest(e.offsetX, e.offsetY);
  drag = null;
  if (pick) {
    hover = null;
    go(pick.id);
  }
});
canvas.addEventListener("pointercancel", () => {
  drag = null;
});
canvas.addEventListener("pointerleave", () => {
  hover = null;
  redraw();
});
canvas.addEventListener(
  "wheel",
  (e) => {
    e.preventDefault();
    changeZoom(Math.exp(-Math.sign(e.deltaY) * 0.15), e.offsetX, e.offsetY);
  },
  { passive: false },
);
$("zoom-in").onclick = () => changeZoom(1.4);
$("zoom-out").onclick = () => changeZoom(1 / 1.4);
$("reset").onclick = () => {
  view = { x: 0, y: 0, zoom: 1 };
  redraw();
};
$("prev-neighbors").onclick = () => {
  nearPage--;
  nearMap();
};
$("next-neighbors").onclick = () => {
  nearPage++;
  nearMap();
};
for (const button of document.querySelectorAll(".switch button")) {
  button.onclick = () => {
    if (!selected || mode === button.id) return;
    go(selected.id, button.id);
  };
}

function showResults() {
  if (!graph) return;
  const q = $("search").value.toLocaleLowerCase().trim();
  matches = graph.notes.filter((n) => !q || n.search.includes(q));
  if (q)
    matches.sort(
      (a, b) => Number(!a.title.includes(q)) - Number(!b.title.includes(q)),
    );
  limit = 30;
  paintResults();
}
function paintResults() {
  const box = $("results");
  box.hidden = false;
  const info = matches.length
    ? fmt(matches.length) + "개 노트"
    : "검색 결과가 없습니다. 다른 단어나 카드 번호를 입력해 보세요.";
  const bar = create("div", "result-bar");
  const close = create("button", "close-results", "닫기");
  close.setAttribute("aria-label", "검색 결과 닫기");
  close.onclick = () => {
    $("search").focus({ preventScroll: true });
    box.hidden = true;
  };
  bar.append(create("div", "result-info", info), close);
  box.replaceChildren(bar);
  for (const n of matches.slice(0, limit)) {
    const b = create("button", "result", n.title);
    b.append(
      create(
        "small",
        "",
        n.type + " · " + (n.id.startsWith("Z-") ? n.id : n.group || n.type),
      ),
    );
    b.onclick = () => {
      $("search").value = "";
      go(n.id);
      $("reader").focus({ preventScroll: true });
    };
    box.append(b);
  }
  if (limit < matches.length) {
    const more = create("button", "all-results", "검색 결과 더 보기");
    more.onclick = () => {
      const firstNew = limit;
      limit += 30;
      paintResults();
      box.querySelectorAll(".result")[firstNew]?.focus();
    };
    box.append(more);
  }
}
$("search").onfocus = showResults;
$("search").onclick = () => {
  if ($("results").hidden) showResults();
};
$("search").oninput = showResults;
$("search").onkeydown = (e) => {
  if (["ArrowDown", "Enter"].includes(e.key)) {
    if ($("results").hidden) showResults();
    const first = $("results").querySelector(".result");
    if (first) {
      e.preventDefault();
      if (e.key === "Enter") first.click();
      else first.focus();
    }
  }
};
$("results").onkeydown = (e) => {
  if (e.key === "ArrowDown" || e.key === "ArrowUp") {
    e.preventDefault();
    const next =
      e.key === "ArrowDown"
        ? e.target.nextElementSibling
        : e.target.previousElementSibling;
    if (next?.matches("button")) next.focus();
    else $("search").focus();
  }
};
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") {
    if (!$("results").hidden) {
      $("search").focus();
      $("results").hidden = true;
    }
  }
  if (e.key === "/" && e.target.tagName !== "INPUT") {
    e.preventDefault();
    $("search").focus();
  }
});
document.addEventListener("focusin", (e) => {
  if (!e.target.closest(".searchbox")) $("results").hidden = true;
});
document.addEventListener("pointerdown", (e) => {
  if (!e.target.closest(".searchbox")) $("results").hidden = true;
});
window.addEventListener("hashchange", route);
new ResizeObserver(() => {
  if (graph) renderMap();
}).observe(stage);

async function load() {
  const embedded = $("embedded-graph");
  if (embedded) {
    graph = JSON.parse(embedded.textContent);
  } else {
    const response = await fetch("./graph.json", {
      credentials: "same-origin",
    });
    if (!response.ok) throw new Error("load");
    graph = await response.json();
  }
  distribution = sourceGroups(graph.notes, graph.edges);
  notes = new Map(graph.notes.map((n) => [n.id, n]));
  outgoing = new Map();
  incoming = new Map();
  const xs = [],
    ys = [];
  for (const n of graph.notes) {
    outgoing.set(n.id, []);
    incoming.set(n.id, []);
    n.search = [n.title, n.id, n.group, ...n.body]
      .join(" ")
      .toLocaleLowerCase();
    xs.push(n.xy[0]);
    ys.push(n.xy[1]);
  }
  graph.bounds = {
    left: Math.min(...xs),
    right: Math.max(...xs),
    top: Math.min(...ys),
    bottom: Math.max(...ys),
  };
  for (const e of graph.edges) {
    outgoing.get(e[0]).push(e);
    incoming.get(e[1]).push(e);
  }
  $("totals").textContent =
    "노트 " + fmt(notes.size) + "개 · 연결 " + fmt(graph.edges.length) + "개";
  route();
  document.fonts.ready.then(renderMap);
}
load().catch(() => {
  const retry = create("button", "", "다시 열기");
  retry.onclick = () => location.reload();
  $("totals").replaceChildren("지도를 불러오지 못했습니다. ", retry);
});
