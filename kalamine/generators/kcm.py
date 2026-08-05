"""
Android: KCM (Key Character Map)
- `type OVERLAY` key character map file for physical keyboards.
- https://source.android.com/docs/core/input/key-character-map-files

The keyboard is expected to emit QWERTY keycodes; the OS owns the layout
conversion. The KCM has six static levels: base, shift, capslock,
shift+capslock, ralt (Right Alt) and shift+ralt.

Kalamine layers are mapped as follows:

- `base`      <- base
- `shift`     <- shift
- `capslock`  <- shift (there is no dedicated capslock layer in kalamine)
- `shift+capslock` <- base
- `ralt`      <- altgr
- `shift+ralt` <- 1dk when the layout uses the OneDeadKey, altgr+shift otherwise

Since Android KCMs cannot compose dead key sequences, dead keys are emitted
as their combining character (see the `combining` field in `dead_keys.yaml`);
the platform IME ligates them with the next letter. The OneDeadKey layer
therefore becomes a Shift+Right-Alt chord: the OneDeadKey itself is emitted
as its self character (usually an apostrophe) and the accents it produces are
available on the `shift+ralt` level.
"""

from typing import TYPE_CHECKING, List, Optional

if TYPE_CHECKING:
    from ..layout import KeyboardLayout

from ..utils import DK_INDEX, LAYER_KEYS, ODK_ID, Layer, load_data

KEY_CODES = load_data("keycodes")["android"]

SECTION_WIDTH = 20  # `key` block field width: `    shift+capslock:` + padding


def kcm_char(layout: "KeyboardLayout", char: str) -> str:
    """Translate a layout character into an Android KCM character."""

    if char == ODK_ID:  # the OneDeadKey prefix key
        return DK_INDEX[char].alt_self
    if char in DK_INDEX:
        dk = DK_INDEX[char]
        return dk.combining if dk.combining else dk.alt_self
    if len(char) > 1 and char[0] == "*":  # unknown dead key
        return char[1:]
    return char


def kcm_escape(char: str) -> str:
    """Escape a character for a KCM file."""

    if 0x20 <= ord(char) < 0x7F and char not in "'\\":
        return char
    return f"\\u{ord(char):04X}"


def _kcm_value(layout: "KeyboardLayout", char: Optional[str]) -> Optional[str]:
    """Translate, escape and quote a character, if any."""

    if char is None:
        return None
    return f"'{kcm_escape(kcm_char(layout, char))}'"


def key_block(layout: "KeyboardLayout", key_name: str) -> Optional[str]:
    """Render a single `key` block, or `None` if the key is not used."""

    base = layout.layers[Layer.BASE].get(key_name)
    shift = layout.layers[Layer.SHIFT].get(key_name)
    ralt = layout.layers[Layer.ALTGR].get(key_name)
    if layout.has_1dk:
        sralt = layout.layers[Layer.ODK].get(key_name)
    else:
        sralt = layout.layers[Layer.ALTGR_SHIFT].get(key_name)

    if base is None and shift is None and ralt is None and sralt is None:
        return None

    keycode = KEY_CODES.get(key_name)
    if keycode is None:
        print(f"WARN: no Android keycode for `{key_name}`, skipping")
        return None

    base = base if base is not None else shift
    shift = shift if shift is not None else base

    label = kcm_char(layout, base)
    if len(label) == 1 and label.isascii() and label.isalpha():
        label = label.upper()

    lines = [f"key {keycode} {{"]
    lines.append(f"    {'label:':<{SECTION_WIDTH}}{_kcm_value(layout, label)}")
    lines.append(f"    {'base:':<{SECTION_WIDTH}}{_kcm_value(layout, base)}")
    lines.append(
        f"    {'shift, capslock:':<{SECTION_WIDTH}}{_kcm_value(layout, shift)}"
    )
    lines.append(f"    {'shift+capslock:':<{SECTION_WIDTH}}{_kcm_value(layout, base)}")
    if ralt is not None:
        lines.append(f"    {'ralt:':<{SECTION_WIDTH}}{_kcm_value(layout, ralt)}")
    if sralt is not None:
        lines.append(f"    {'shift+ralt:':<{SECTION_WIDTH}}{_kcm_value(layout, sralt)}")
    lines.append("}")
    return "\n".join(lines)


def kcm(layout: "KeyboardLayout") -> str:
    """Android KCM layout."""

    out: List[str] = [
        f"# {layout.meta['name']} — {layout.meta['description']}",
        f"# {layout.meta['author']} — {layout.meta['license']}",
        "",
        "type OVERLAY",
    ]

    # The ISO 102nd key has no dedicated Android keycode: remap its scancode
    # to the (otherwise unused) PLUS keycode and define it below.
    if "lsgt" in layout.layers[Layer.BASE]:
        out += [
            "",
            "# ISO 102nd key",
            "map key 86 PLUS",
        ]

    for key_name in LAYER_KEYS:
        if key_name.startswith("-"):  # section header
            out += ["", f"# {key_name[1:]}"]
            continue
        block = key_block(layout, key_name)
        if block is not None:
            out.append(block)

    return "\n".join(out) + "\n"
