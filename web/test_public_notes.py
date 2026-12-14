import tempfile
import unittest
from pathlib import Path

from public_notes import write_note_pages


class PublicNotesTest(unittest.TestCase):
    def test_full_text_links_and_publication_scope(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            wiki = root / "wiki"
            (wiki / "sources").mkdir(parents=True)
            (wiki / "one.md").write_text("# First\n\nIntro\n\n## Last section\n\n"
                "[Next](two.md), [ledger](sources/list.md#s-source), "
                "[unlisted](sources/list.md), "
                "[raw](https://github.com/shdkej/knowledge-lab/blob/main/example.md).\n\n"
                "<script>alert(1)</script>")
            (wiki / "two.md").write_text("# Second")
            (wiki / "sources/list.md").write_text("Unlisted ledger")
            graph = {"notes": [{"id": "Z-1", "path": "wiki/one.md"},
                               {"id": "s-source", "path": "wiki/two.md"}], "revision": "abc"}
            write_note_pages(root, root, graph)
            notes = root / "notes"
            self.assertEqual({p.name for p in notes.iterdir()}, {"Z-1.html", "s-source.html"})
            text = (notes / "Z-1.html").read_text()
            self.assertIn("<h2>Last section</h2>", text)
            self.assertEqual(text.count('href="s-source.html"'), 2)
            self.assertIn('href="https://github.com/shdkej/zettelkasten/blob/abc/wiki/sources/list.md">unlisted</a>', text)
            self.assertNotIn("unlisted (저장소 권한 필요)", text)
            self.assertIn("raw (저장소 권한 필요)", text)
            self.assertIn("../#note=Z-1", text)
            self.assertNotIn("<script>", text)
