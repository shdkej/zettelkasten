"""Keep every renderer on the same Spatial Type light palette."""
import re
import unittest
from pathlib import Path

WEB = Path(__file__).resolve().parent
COLOR = re.compile(r'#[0-9a-f]{3,8}\b|\b(?:rgba?|hsla?|oklch)\([^)]*\)', re.I)
PALETTE = {'#ffffff', '#000000', '#f2f2f2', '#4a4a4a', '#707070', '#bbd4e7', '#ecdba6'}


class PaletteTest(unittest.TestCase):
    def test_colors_are_defined_only_in_the_shared_palette(self):
        css = (WEB/'style.css').read_text()
        root = re.search(r':root\s*\{([^}]+)\}', css)
        self.assertIsNotNone(root)
        literals = {m.lower() for m in COLOR.findall(root[1])}
        for color in literals - PALETTE:
            self.assertRegex(color, r'^rgb\(0 0 0 / [\d.]+%\)$')
        self.assertTrue(PALETTE <= literals)
        for name, code in [('style.css',css[:root.start()]+css[root.end():]),
                           ('app.js',(WEB/'app.js').read_text()),('views.js',(WEB/'views.js').read_text())]:
            self.assertEqual(COLOR.findall(code), [], name)
