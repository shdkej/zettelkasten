"""Keep every renderer on the shared Spatial Type light and semantic visualization palette."""
import re
import unittest
from pathlib import Path

WEB = Path(__file__).resolve().parent
COLOR = re.compile(r'#[0-9a-f]{3,8}\b|\b(?:rgba?|hsla?|oklch)\([^)]*\)', re.I)
BASE_PALETTE = {
    '#ffffff', '#000000', '#f2f2f2', '#4a4a4a', '#707070', '#bbd4e7', '#ecdba6',
}
DATA_PALETTE = {
    '#3574a4', '#eef5fa', '#1b4b70', '#90c4eb',
    '#b88318', '#fbf6e8', '#5e3d05', '#f2d57e',
    '#be5a46', '#faf0ed', '#e7beb4', '#73291c', '#eba090',
    '#3b7a57', '#eef5f1', '#b8d6c5', '#204d34', '#8cd1aa',
    '#555391', '#f1f1f9', '#c4c3e3', '#363566',
    '#d8e8f5', '#82b3d7', '#2a618d',
    '#f5e7be', '#ebd189', '#d9b252', '#855809',
    '#f3dcd5', '#d69584', '#9b3e2c',
    '#dfdff0', '#9e9dcf', '#4e4c87',
}
PALETTE = BASE_PALETTE | DATA_PALETTE


def luminance(hex_color):
    h = hex_color.lstrip('#')
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


class PaletteTest(unittest.TestCase):
    def test_colors_are_defined_only_in_the_shared_palette(self):
        css = (WEB / 'style.css').read_text()
        root = re.search(r':root\s*\{([^}]+)\}', css)
        self.assertIsNotNone(root)
        literals = {m.lower() for m in COLOR.findall(root[1])}
        for color in literals - PALETTE:
            self.assertRegex(color, r'^rgb\(0 0 0 / [\d.]+%\)$')
        self.assertTrue(PALETTE <= literals, f'Missing palette colors: {PALETTE - literals}')
        for name, code in [
            ('style.css', css[:root.start()] + css[root.end():]),
            ('app.js', (WEB / 'app.js').read_text()),
            ('views.js', (WEB / 'views.js').read_text()),
        ]:
            self.assertEqual(COLOR.findall(code), [], name)

    def test_semantic_text_and_heatmap_contrast(self):
        aaa_pairs = [
            ('#1b4b70', '#eef5fa'),
            ('#5e3d05', '#fbf6e8'),
            ('#73291c', '#faf0ed'),
            ('#204d34', '#eef5f1'),
            ('#363566', '#f1f1f9'),
            ('#000000', '#82b3d7'),
            ('#000000', '#d9b252'),
            ('#000000', '#d69584'),
            ('#000000', '#9e9dcf'),
            ('#ffffff', '#1b4b70'),
            ('#ffffff', '#5e3d05'),
            ('#ffffff', '#73291c'),
            ('#ffffff', '#363566'),
        ]
        for fg, bg in aaa_pairs:
            self.assertGreaterEqual(contrast(fg, bg), 7.0, f'{fg} on {bg}')
        aa_high_pairs = [
            ('#ffffff', '#2a618d'),
            ('#ffffff', '#855809'),
            ('#ffffff', '#9b3e2c'),
            ('#ffffff', '#4e4c87'),
        ]
        for fg, bg in aa_high_pairs:
            self.assertGreaterEqual(contrast(fg, bg), 6.0, f'{fg} on {bg}')
