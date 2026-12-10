import unittest
from pathlib import Path

from build import build_graph

ROOT = Path(__file__).resolve().parents[1]


class GraphTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graph = build_graph(ROOT)
        cls.notes = {n["id"]: n for n in cls.graph["notes"]}

    def test_every_card_has_its_own_node(self):
        paths = {n["path"] for n in self.notes.values() if n["id"].startswith("Z-")}
        self.assertEqual(paths, {p.relative_to(ROOT).as_posix() for p in (ROOT / "wiki/concepts").glob("*.md")})
        self.assertEqual(len(self.notes), len(self.graph["notes"]))

    def test_editorial_links_keep_their_direction_and_reason(self):
        note = self.notes["Z-2340"]
        link = next(e for e in self.graph["edges"] if e[:2] == ["Z-2340", "Z-2345"])
        self.assertIn("종이 노트", link[3])
        self.assertTrue(any("Note_Management.md#L12" in url for _, url in note["refs"]))
        self.assertTrue(any(e[0] == note["id"] and self.notes[e[1]]["type"] == "문헌" for e in self.graph["edges"]))
        self.assertFalse(any(e[:2] == ["Z-2340", "Z-1715"] for e in self.graph["edges"]))

    def test_each_edge_resolves_to_a_real_note(self):
        pairs = set()
        for start, end, kind, _ in self.graph["edges"]:
            self.assertIn(start, self.notes)
            self.assertIn(end, self.notes)
            self.assertNotIn((start, end, kind), pairs)
            pairs.add((start, end, kind))
