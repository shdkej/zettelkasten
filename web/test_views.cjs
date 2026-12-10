const test = require("node:test");
const assert = require("node:assert/strict");
const { sourceGroups, shortestPath } = require("./views.js");

test("only distinct card-to-source citations contribute to each literature row and topic", () => {
  const notes = [
    { id: "a", type: "판단" },
    { id: "b", type: "질문" },
    ...["s1", "s2", "s3"].map((id) => ({
      id,
      type: "문헌",
      group: "Idea/" + id,
      title: id,
    })),
  ];
  const edges = [
    ["a", "s1", "출처"],
    ["a", "s1", "출처"],
    ["a", "s2", "출처"],
    ["b", "s2", "출처"],
    ["s3", "b", "관련 카드"],
  ];
  const { sources, topics } = sourceGroups(notes, edges);
  assert.deepEqual(
    sources.map((r) => [r.note.id, r.ids.size]),
    [
      ["s2", 2],
      ["s1", 1],
      ["s3", 0],
    ],
  );
  assert.deepEqual([...topics.get("Idea").get("판단")], ["a"]);
});

test("breadth first route follows recorded directions, handles absent paths and zero distance", () => {
  const ab = ["a", "b", "이어 읽기", "reason"],
    bc = ["b", "c", "출처", ""],
    ac = ["a", "c", "인용", "direct"];
  const links = new Map([
    ["a", [ab, ac]],
    ["b", [bc]],
    ["c", []],
    ["d", []],
  ]);
  assert.deepEqual(shortestPath(links, "a", "c"), [ac]);
  assert.equal(shortestPath(links, "c", "a"), null);
  assert.equal(shortestPath(links, "a", "d"), null);
  assert.deepEqual(shortestPath(links, "d", "d"), []);
  links.set("a", [ab]);
  assert.deepEqual(shortestPath(links, "a", "c"), [ab, bc]);
});
