from textwrap import dedent

from kalamine import KeyboardLayout
from kalamine.generators.kcm import kcm
from kalamine.utils import Layer

from .util import get_layout_dict


def load_layout(filename: str) -> KeyboardLayout:
    return KeyboardLayout(get_layout_dict(filename))


def split(multiline_str: str):
    return dedent(multiline_str).lstrip().rstrip().splitlines()


def test_re_geometry_ansi():
    layout = load_layout("intl")  # ISO
    assert layout.meta["geometry"] == "ISO"
    assert "lsgt" in layout.layers[Layer.BASE]

    layout.re_geometry("ANSI")

    assert layout.meta["geometry"] == "ANSI"
    assert "lsgt" not in layout.layers[Layer.BASE]
    assert "lsgt" not in layout.layers[Layer.SHIFT]
    assert "bksl" in layout.layers[Layer.BASE]
    assert "spce" in layout.layers[Layer.BASE]


def test_re_geometry_iso():
    layout = load_layout("prog")  # ANSI
    assert layout.meta["geometry"] == "ANSI"
    assert "lsgt" not in layout.layers[Layer.BASE]

    layout.re_geometry("ISO")

    assert layout.meta["geometry"] == "ISO"
    assert "lsgt" not in layout.layers[Layer.BASE]  # re-homing only drops keys
    assert "spce" in layout.layers[Layer.BASE]


def test_ansi():
    layout = load_layout("ansi")

    expected = split(
        r"""
        # qwerty-ansi — standard QWERTY-US layout
        # nobody — WTFPL - Do What The Fuck You Want Public License
        
        type OVERLAY
        
        #  Digits
        key 1 {
            label:              '1'
            base:               '1'
            shift, capslock:    '!'
            shift+capslock:     '1'
        }
        key 2 {
            label:              '2'
            base:               '2'
            shift, capslock:    '@'
            shift+capslock:     '2'
        }
        key 3 {
            label:              '3'
            base:               '3'
            shift, capslock:    '#'
            shift+capslock:     '3'
        }
        key 4 {
            label:              '4'
            base:               '4'
            shift, capslock:    '$'
            shift+capslock:     '4'
        }
        key 5 {
            label:              '5'
            base:               '5'
            shift, capslock:    '%'
            shift+capslock:     '5'
        }
        key 6 {
            label:              '6'
            base:               '6'
            shift, capslock:    '^'
            shift+capslock:     '6'
        }
        key 7 {
            label:              '7'
            base:               '7'
            shift, capslock:    '&'
            shift+capslock:     '7'
        }
        key 8 {
            label:              '8'
            base:               '8'
            shift, capslock:    '*'
            shift+capslock:     '8'
        }
        key 9 {
            label:              '9'
            base:               '9'
            shift, capslock:    '('
            shift+capslock:     '9'
        }
        key 0 {
            label:              '0'
            base:               '0'
            shift, capslock:    ')'
            shift+capslock:     '0'
        }
        
        #  Letters, first row
        key Q {
            label:              'Q'
            base:               'q'
            shift, capslock:    'Q'
            shift+capslock:     'q'
        }
        key W {
            label:              'W'
            base:               'w'
            shift, capslock:    'W'
            shift+capslock:     'w'
        }
        key E {
            label:              'E'
            base:               'e'
            shift, capslock:    'E'
            shift+capslock:     'e'
        }
        key R {
            label:              'R'
            base:               'r'
            shift, capslock:    'R'
            shift+capslock:     'r'
        }
        key T {
            label:              'T'
            base:               't'
            shift, capslock:    'T'
            shift+capslock:     't'
        }
        key Y {
            label:              'Y'
            base:               'y'
            shift, capslock:    'Y'
            shift+capslock:     'y'
        }
        key U {
            label:              'U'
            base:               'u'
            shift, capslock:    'U'
            shift+capslock:     'u'
        }
        key I {
            label:              'I'
            base:               'i'
            shift, capslock:    'I'
            shift+capslock:     'i'
        }
        key O {
            label:              'O'
            base:               'o'
            shift, capslock:    'O'
            shift+capslock:     'o'
        }
        key P {
            label:              'P'
            base:               'p'
            shift, capslock:    'P'
            shift+capslock:     'p'
        }
        
        #  Letters, second row
        key A {
            label:              'A'
            base:               'a'
            shift, capslock:    'A'
            shift+capslock:     'a'
        }
        key S {
            label:              'S'
            base:               's'
            shift, capslock:    'S'
            shift+capslock:     's'
        }
        key D {
            label:              'D'
            base:               'd'
            shift, capslock:    'D'
            shift+capslock:     'd'
        }
        key F {
            label:              'F'
            base:               'f'
            shift, capslock:    'F'
            shift+capslock:     'f'
        }
        key G {
            label:              'G'
            base:               'g'
            shift, capslock:    'G'
            shift+capslock:     'g'
        }
        key H {
            label:              'H'
            base:               'h'
            shift, capslock:    'H'
            shift+capslock:     'h'
        }
        key J {
            label:              'J'
            base:               'j'
            shift, capslock:    'J'
            shift+capslock:     'j'
        }
        key K {
            label:              'K'
            base:               'k'
            shift, capslock:    'K'
            shift+capslock:     'k'
        }
        key L {
            label:              'L'
            base:               'l'
            shift, capslock:    'L'
            shift+capslock:     'l'
        }
        key SEMICOLON {
            label:              ';'
            base:               ';'
            shift, capslock:    ':'
            shift+capslock:     ';'
        }
        
        #  Letters, third row
        key Z {
            label:              'Z'
            base:               'z'
            shift, capslock:    'Z'
            shift+capslock:     'z'
        }
        key X {
            label:              'X'
            base:               'x'
            shift, capslock:    'X'
            shift+capslock:     'x'
        }
        key C {
            label:              'C'
            base:               'c'
            shift, capslock:    'C'
            shift+capslock:     'c'
        }
        key V {
            label:              'V'
            base:               'v'
            shift, capslock:    'V'
            shift+capslock:     'v'
        }
        key B {
            label:              'B'
            base:               'b'
            shift, capslock:    'B'
            shift+capslock:     'b'
        }
        key N {
            label:              'N'
            base:               'n'
            shift, capslock:    'N'
            shift+capslock:     'n'
        }
        key M {
            label:              'M'
            base:               'm'
            shift, capslock:    'M'
            shift+capslock:     'm'
        }
        key COMMA {
            label:              ','
            base:               ','
            shift, capslock:    '<'
            shift+capslock:     ','
        }
        key PERIOD {
            label:              '.'
            base:               '.'
            shift, capslock:    '>'
            shift+capslock:     '.'
        }
        key SLASH {
            label:              '/'
            base:               '/'
            shift, capslock:    '?'
            shift+capslock:     '/'
        }
        
        #  Pinky keys
        key MINUS {
            label:              '-'
            base:               '-'
            shift, capslock:    '_'
            shift+capslock:     '-'
        }
        key EQUALS {
            label:              '='
            base:               '='
            shift, capslock:    '+'
            shift+capslock:     '='
        }
        key LEFT_BRACKET {
            label:              '['
            base:               '['
            shift, capslock:    '{'
            shift+capslock:     '['
        }
        key RIGHT_BRACKET {
            label:              ']'
            base:               ']'
            shift, capslock:    '}'
            shift+capslock:     ']'
        }
        key APOSTROPHE {
            label:              '\u0027'
            base:               '\u0027'
            shift, capslock:    '"'
            shift+capslock:     '\u0027'
        }
        key GRAVE {
            label:              '`'
            base:               '`'
            shift, capslock:    '~'
            shift+capslock:     '`'
        }
        key BACKSLASH {
            label:              '\u005C'
            base:               '\u005C'
            shift, capslock:    '|'
            shift+capslock:     '\u005C'
        }
        
        #  Space bar
        key SPACE {
            label:              ' '
            base:               ' '
            shift, capslock:    ' '
            shift+capslock:     ' '
        }
        """
    )

    kcmfile = kcm(layout)
    assert len(kcmfile.splitlines()) == len(expected)
    assert kcmfile.splitlines() == expected


def test_intl():
    layout = load_layout("intl")

    expected = split(
        r"""
        # qwerty-intl — QWERTY layout, international variant
        # nobody — WTFPL - Do What The Fuck You Want Public License
        
        type OVERLAY
        
        # ISO 102nd key
        map key 86 PLUS
        
        #  Digits
        key 1 {
            label:              '1'
            base:               '1'
            shift, capslock:    '!'
            shift+capslock:     '1'
        }
        key 2 {
            label:              '2'
            base:               '2'
            shift, capslock:    '@'
            shift+capslock:     '2'
        }
        key 3 {
            label:              '3'
            base:               '3'
            shift, capslock:    '#'
            shift+capslock:     '3'
        }
        key 4 {
            label:              '4'
            base:               '4'
            shift, capslock:    '$'
            shift+capslock:     '4'
        }
        key 5 {
            label:              '5'
            base:               '5'
            shift, capslock:    '%'
            shift+capslock:     '5'
        }
        key 6 {
            label:              '6'
            base:               '6'
            shift, capslock:    '\u0302'
            shift+capslock:     '6'
        }
        key 7 {
            label:              '7'
            base:               '7'
            shift, capslock:    '&'
            shift+capslock:     '7'
        }
        key 8 {
            label:              '8'
            base:               '8'
            shift, capslock:    '*'
            shift+capslock:     '8'
        }
        key 9 {
            label:              '9'
            base:               '9'
            shift, capslock:    '('
            shift+capslock:     '9'
        }
        key 0 {
            label:              '0'
            base:               '0'
            shift, capslock:    ')'
            shift+capslock:     '0'
        }
        
        #  Letters, first row
        key Q {
            label:              'Q'
            base:               'q'
            shift, capslock:    'Q'
            shift+capslock:     'q'
        }
        key W {
            label:              'W'
            base:               'w'
            shift, capslock:    'W'
            shift+capslock:     'w'
        }
        key E {
            label:              'E'
            base:               'e'
            shift, capslock:    'E'
            shift+capslock:     'e'
            shift+ralt:         '\u00E9'
        }
        key R {
            label:              'R'
            base:               'r'
            shift, capslock:    'R'
            shift+capslock:     'r'
        }
        key T {
            label:              'T'
            base:               't'
            shift, capslock:    'T'
            shift+capslock:     't'
        }
        key Y {
            label:              'Y'
            base:               'y'
            shift, capslock:    'Y'
            shift+capslock:     'y'
        }
        key U {
            label:              'U'
            base:               'u'
            shift, capslock:    'U'
            shift+capslock:     'u'
            shift+ralt:         '\u00FA'
        }
        key I {
            label:              'I'
            base:               'i'
            shift, capslock:    'I'
            shift+capslock:     'i'
            shift+ralt:         '\u00ED'
        }
        key O {
            label:              'O'
            base:               'o'
            shift, capslock:    'O'
            shift+capslock:     'o'
            shift+ralt:         '\u00F3'
        }
        key P {
            label:              'P'
            base:               'p'
            shift, capslock:    'P'
            shift+capslock:     'p'
        }
        
        #  Letters, second row
        key A {
            label:              'A'
            base:               'a'
            shift, capslock:    'A'
            shift+capslock:     'a'
            shift+ralt:         '\u00E1'
        }
        key S {
            label:              'S'
            base:               's'
            shift, capslock:    'S'
            shift+capslock:     's'
        }
        key D {
            label:              'D'
            base:               'd'
            shift, capslock:    'D'
            shift+capslock:     'd'
        }
        key F {
            label:              'F'
            base:               'f'
            shift, capslock:    'F'
            shift+capslock:     'f'
        }
        key G {
            label:              'G'
            base:               'g'
            shift, capslock:    'G'
            shift+capslock:     'g'
        }
        key H {
            label:              'H'
            base:               'h'
            shift, capslock:    'H'
            shift+capslock:     'h'
        }
        key J {
            label:              'J'
            base:               'j'
            shift, capslock:    'J'
            shift+capslock:     'j'
        }
        key K {
            label:              'K'
            base:               'k'
            shift, capslock:    'K'
            shift+capslock:     'k'
        }
        key L {
            label:              'L'
            base:               'l'
            shift, capslock:    'L'
            shift+capslock:     'l'
        }
        key SEMICOLON {
            label:              ';'
            base:               ';'
            shift, capslock:    ':'
            shift+capslock:     ';'
        }
        
        #  Letters, third row
        key Z {
            label:              'Z'
            base:               'z'
            shift, capslock:    'Z'
            shift+capslock:     'z'
        }
        key X {
            label:              'X'
            base:               'x'
            shift, capslock:    'X'
            shift+capslock:     'x'
        }
        key C {
            label:              'C'
            base:               'c'
            shift, capslock:    'C'
            shift+capslock:     'c'
            shift+ralt:         '\u00E7'
        }
        key V {
            label:              'V'
            base:               'v'
            shift, capslock:    'V'
            shift+capslock:     'v'
        }
        key B {
            label:              'B'
            base:               'b'
            shift, capslock:    'B'
            shift+capslock:     'b'
        }
        key N {
            label:              'N'
            base:               'n'
            shift, capslock:    'N'
            shift+capslock:     'n'
        }
        key M {
            label:              'M'
            base:               'm'
            shift, capslock:    'M'
            shift+capslock:     'm'
        }
        key COMMA {
            label:              ','
            base:               ','
            shift, capslock:    '<'
            shift+capslock:     ','
        }
        key PERIOD {
            label:              '.'
            base:               '.'
            shift, capslock:    '>'
            shift+capslock:     '.'
            shift+ralt:         '\u2026'
        }
        key SLASH {
            label:              '/'
            base:               '/'
            shift, capslock:    '?'
            shift+capslock:     '/'
        }
        
        #  Pinky keys
        key MINUS {
            label:              '-'
            base:               '-'
            shift, capslock:    '_'
            shift+capslock:     '-'
        }
        key EQUALS {
            label:              '='
            base:               '='
            shift, capslock:    '+'
            shift+capslock:     '='
        }
        key LEFT_BRACKET {
            label:              '['
            base:               '['
            shift, capslock:    '{'
            shift+capslock:     '['
        }
        key RIGHT_BRACKET {
            label:              ']'
            base:               ']'
            shift, capslock:    '}'
            shift+capslock:     ']'
        }
        key APOSTROPHE {
            label:              '\u0027'
            base:               '\u0027'
            shift, capslock:    '\u0308'
            shift+capslock:     '\u0027'
            shift+ralt:         '\u0027'
        }
        key GRAVE {
            label:              '\u0300'
            base:               '\u0300'
            shift, capslock:    '\u0303'
            shift+capslock:     '\u0300'
        }
        key BACKSLASH {
            label:              '\u005C'
            base:               '\u005C'
            shift, capslock:    '|'
            shift+capslock:     '\u005C'
        }
        key PLUS {
            label:              '\u005C'
            base:               '\u005C'
            shift, capslock:    '|'
            shift+capslock:     '\u005C'
        }
        
        #  Space bar
        key SPACE {
            label:              ' '
            base:               ' '
            shift, capslock:    ' '
            shift+capslock:     ' '
            shift+ralt:         '\u0027'
        }
        """
    )

    kcmfile = kcm(layout)
    assert len(kcmfile.splitlines()) == len(expected)
    assert kcmfile.splitlines() == expected


def test_prog():
    layout = load_layout("prog")

    expected = split(
        r"""
        # qwerty-prog — QWERTY-intl layout, developer variant
        # nobody — WTFPL - Do What The Fuck You Want Public License
        
        type OVERLAY
        
        #  Digits
        key 1 {
            label:              '1'
            base:               '1'
            shift, capslock:    '!'
            shift+capslock:     '1'
            ralt:               '!'
        }
        key 2 {
            label:              '2'
            base:               '2'
            shift, capslock:    '@'
            shift+capslock:     '2'
            ralt:               '('
        }
        key 3 {
            label:              '3'
            base:               '3'
            shift, capslock:    '#'
            shift+capslock:     '3'
            ralt:               ')'
        }
        key 4 {
            label:              '4'
            base:               '4'
            shift, capslock:    '$'
            shift+capslock:     '4'
            ralt:               '\u0027'
        }
        key 5 {
            label:              '5'
            base:               '5'
            shift, capslock:    '%'
            shift+capslock:     '5'
            ralt:               '"'
        }
        key 6 {
            label:              '6'
            base:               '6'
            shift, capslock:    '^'
            shift+capslock:     '6'
            ralt:               '\u0302'
        }
        key 7 {
            label:              '7'
            base:               '7'
            shift, capslock:    '&'
            shift+capslock:     '7'
            ralt:               '7'
        }
        key 8 {
            label:              '8'
            base:               '8'
            shift, capslock:    '*'
            shift+capslock:     '8'
            ralt:               '8'
        }
        key 9 {
            label:              '9'
            base:               '9'
            shift, capslock:    '('
            shift+capslock:     '9'
            ralt:               '9'
        }
        key 0 {
            label:              '0'
            base:               '0'
            shift, capslock:    ')'
            shift+capslock:     '0'
            ralt:               '/'
        }
        
        #  Letters, first row
        key Q {
            label:              'Q'
            base:               'q'
            shift, capslock:    'Q'
            shift+capslock:     'q'
            ralt:               '='
        }
        key W {
            label:              'W'
            base:               'w'
            shift, capslock:    'W'
            shift+capslock:     'w'
            ralt:               '<'
            shift+ralt:         '\u2264'
        }
        key E {
            label:              'E'
            base:               'e'
            shift, capslock:    'E'
            shift+capslock:     'e'
            ralt:               '>'
            shift+ralt:         '\u2265'
        }
        key R {
            label:              'R'
            base:               'r'
            shift, capslock:    'R'
            shift+capslock:     'r'
            ralt:               '-'
        }
        key T {
            label:              'T'
            base:               't'
            shift, capslock:    'T'
            shift+capslock:     't'
            ralt:               '+'
        }
        key Y {
            label:              'Y'
            base:               'y'
            shift, capslock:    'Y'
            shift+capslock:     'y'
        }
        key U {
            label:              'U'
            base:               'u'
            shift, capslock:    'U'
            shift+capslock:     'u'
            ralt:               '4'
        }
        key I {
            label:              'I'
            base:               'i'
            shift, capslock:    'I'
            shift+capslock:     'i'
            ralt:               '5'
        }
        key O {
            label:              'O'
            base:               'o'
            shift, capslock:    'O'
            shift+capslock:     'o'
            ralt:               '6'
        }
        key P {
            label:              'P'
            base:               'p'
            shift, capslock:    'P'
            shift+capslock:     'p'
            ralt:               '*'
        }
        
        #  Letters, second row
        key A {
            label:              'A'
            base:               'a'
            shift, capslock:    'A'
            shift+capslock:     'a'
            ralt:               '{'
        }
        key S {
            label:              'S'
            base:               's'
            shift, capslock:    'S'
            shift+capslock:     's'
            ralt:               '['
        }
        key D {
            label:              'D'
            base:               'd'
            shift, capslock:    'D'
            shift+capslock:     'd'
            ralt:               ']'
        }
        key F {
            label:              'F'
            base:               'f'
            shift, capslock:    'F'
            shift+capslock:     'f'
            ralt:               '}'
        }
        key G {
            label:              'G'
            base:               'g'
            shift, capslock:    'G'
            shift+capslock:     'g'
            ralt:               '/'
        }
        key H {
            label:              'H'
            base:               'h'
            shift, capslock:    'H'
            shift+capslock:     'h'
        }
        key J {
            label:              'J'
            base:               'j'
            shift, capslock:    'J'
            shift+capslock:     'j'
            ralt:               '1'
        }
        key K {
            label:              'K'
            base:               'k'
            shift, capslock:    'K'
            shift+capslock:     'k'
            ralt:               '2'
        }
        key L {
            label:              'L'
            base:               'l'
            shift, capslock:    'L'
            shift+capslock:     'l'
            ralt:               '3'
        }
        key SEMICOLON {
            label:              ';'
            base:               ';'
            shift, capslock:    ':'
            shift+capslock:     ';'
            ralt:               '-'
        }
        
        #  Letters, third row
        key Z {
            label:              'Z'
            base:               'z'
            shift, capslock:    'Z'
            shift+capslock:     'z'
            ralt:               '~'
        }
        key X {
            label:              'X'
            base:               'x'
            shift, capslock:    'X'
            shift+capslock:     'x'
            ralt:               '`'
        }
        key C {
            label:              'C'
            base:               'c'
            shift, capslock:    'C'
            shift+capslock:     'c'
            ralt:               '|'
            shift+ralt:         '\u00A6'
        }
        key V {
            label:              'V'
            base:               'v'
            shift, capslock:    'V'
            shift+capslock:     'v'
            ralt:               '_'
        }
        key B {
            label:              'B'
            base:               'b'
            shift, capslock:    'B'
            shift+capslock:     'b'
            ralt:               '\u005C'
        }
        key N {
            label:              'N'
            base:               'n'
            shift, capslock:    'N'
            shift+capslock:     'n'
        }
        key M {
            label:              'M'
            base:               'm'
            shift, capslock:    'M'
            shift+capslock:     'm'
            ralt:               '0'
        }
        key COMMA {
            label:              ','
            base:               ','
            shift, capslock:    '<'
            shift+capslock:     ','
            ralt:               ','
        }
        key PERIOD {
            label:              '.'
            base:               '.'
            shift, capslock:    '>'
            shift+capslock:     '.'
            ralt:               '.'
        }
        key SLASH {
            label:              '/'
            base:               '/'
            shift, capslock:    '?'
            shift+capslock:     '/'
            ralt:               '+'
        }
        
        #  Pinky keys
        key MINUS {
            label:              '-'
            base:               '-'
            shift, capslock:    '_'
            shift+capslock:     '-'
        }
        key EQUALS {
            label:              '='
            base:               '='
            shift, capslock:    '+'
            shift+capslock:     '='
        }
        key LEFT_BRACKET {
            label:              '['
            base:               '['
            shift, capslock:    '{'
            shift+capslock:     '['
        }
        key RIGHT_BRACKET {
            label:              ']'
            base:               ']'
            shift, capslock:    '}'
            shift+capslock:     ']'
        }
        key APOSTROPHE {
            label:              '\u0027'
            base:               '\u0027'
            shift, capslock:    '"'
            shift+capslock:     '\u0027'
            ralt:               '\u0301'
            shift+ralt:         '\u0308'
        }
        key GRAVE {
            label:              '`'
            base:               '`'
            shift, capslock:    '~'
            shift+capslock:     '`'
            ralt:               '\u0300'
            shift+ralt:         '\u0303'
        }
        key BACKSLASH {
            label:              '\u005C'
            base:               '\u005C'
            shift, capslock:    '|'
            shift+capslock:     '\u005C'
        }
        
        #  Space bar
        key SPACE {
            label:              ' '
            base:               ' '
            shift, capslock:    ' '
            shift+capslock:     ' '
            ralt:               ' '
            shift+ralt:         ' '
        }
        """
    )

    kcmfile = kcm(layout)
    assert len(kcmfile.splitlines()) == len(expected)
    assert kcmfile.splitlines() == expected
