#!/usr/bin/env python3
"""Draw the keymap as SVG, straight from keymap.c.

    python tools/draw.py                      write docs/media/*.svg
    python tools/draw.py --check              fail if those files are out of date
    python tools/draw.py --out hello.svg --type "hello" --type "a second line"

Only needs the standard library.
"""

import argparse
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MEDIA = ROOT / "docs" / "media"
ROWS, COLS = 4, 12

HERO = ["colemak mod-dh, m and k swapped", "space and backspace under the thumbs", "forty-eight keys is plenty"]

LAYERS = {
    "_COLEMAK": "colemak",
    "_LOWER": "lower",
    "_RAISE": "raise",
    "_FUNCTION": "function",
    "_DEBUG": "debug",
}

LEGENDS = {
    "KC_SCLN": ";", "KC_QUOT": "'", "KC_COMM": ",", "KC_DOT": ".", "KC_SLSH": "/", "KC_BSLS": "\\",
    "KC_MINS": "-", "KC_EQL": "=", "KC_GRV": "`", "KC_ASTR": "*", "KC_PLUS": "+",
    "KC_LCBR": "{", "KC_RCBR": "}", "KC_LPRN": "(", "KC_RPRN": ")", "KC_LBRC": "[", "KC_RBRC": "]",
    "KC_TAB": "tab", "KC_ENT": "enter", "KC_SPC": "space", "KC_BSPC": "bksp", "KC_ESC": "esc",
    "KC_LSFT": "shift", "KC_RSFT": "shift", "KC_LCTL": "ctrl", "KC_RCTL": "ctrl", "KC_LGUI": "gui",
    "KC_LALT": "alt", "KC_PGUP": "pg up", "KC_PGDN": "pg dn", "KC_HOME": "home", "KC_END": "end",
    "KC_UP": "↑", "KC_DOWN": "↓", "KC_LEFT": "←", "KC_RGHT": "→", "KC_DEL": "del",
    "KC_INS": "ins", "KC_CAPS": "caps", "KC_MPRV": "prev", "KC_MPLY": "play", "KC_MNXT": "next",
    "KC_VOLD": "vol -", "KC_VOLU": "vol +", "KC_MUTE": "mute",
    "LOWER": "lower", "RAISE": "raise", "FUNCT": "func", "SYSTEM": "debug",
    "QK_BOOT": "flash", "DB_TOGG": "log", "EE_CLR": "wipe", "xxxxxxx": "",
}  # fmt: skip

# Colours of the Milkshake keycaps in the photo: (cap, side)
CAP, PINK, YELLOW, GREEN, PURPLE, BLUE = (
    ("#fbf9f6", "#d9d3e0"), ("#f3a0b5", "#d97f97"), ("#f3e27a", "#d3c052"),
    ("#a8e3b0", "#83c48d"), ("#bfa0e6", "#9c7cc7"), ("#9ad4f0", "#74b3d2"),
)  # fmt: skip
ACCENTS = {(0, 0): PINK, (0, 11): YELLOW, (1, 11): GREEN, (3, 0): PURPLE, (3, 5): PURPLE, (3, 6): BLUE, (3, 11): PURPLE}

UNIT, GAP, PAD = 64, 6, 20
BOARD_W, BOARD_H = COLS * UNIT + 2 * PAD - GAP, ROWS * UNIT + 2 * PAD - GAP
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"
STYLE = f"""text{{font-family:{MONO};fill:#3b3550;text-anchor:middle}}"""


def read_layers(source: str) -> dict[str, list[str]]:
    found = {}
    for name, body in re.findall(r"\[(\w+)\]\s*=\s*LAYOUT_ortho_4x12\((.*?)\n\)", source, re.S):
        keys = [key.strip() for key in body.split(",")]
        if len(keys) != ROWS * COLS:
            sys.exit(f"{name} has {len(keys)} keys, expected {ROWS * COLS}")
        found[name] = keys
    if set(found) != set(LAYERS):
        sys.exit(f"keymap.c has layers {sorted(found)}, expected {sorted(LAYERS)}")
    return found


def legend(code: str) -> str:
    if code in LEGENDS:
        return LEGENDS[code]
    if match := re.fullmatch(r"KC_([A-Z0-9]|F\d+)", code):
        return match[1].lower() if len(match[1]) == 1 else match[1]
    sys.exit(f"No legend for {code}: add it to LEGENDS in {Path(__file__).name}")


def board(x: float, y: float) -> str:
    return (
        f'<rect x="{x}" y="{y + 7}" width="{BOARD_W}" height="{BOARD_H}" rx="16" fill="#7f6aa6"/>'
        f'<rect x="{x}" y="{y}" width="{BOARD_W}" height="{BOARD_H}" rx="16" fill="#a991cf"/>'
        f'<rect x="{x + 12}" y="{y + 12}" width="{BOARD_W - 24}" height="{BOARD_H - 24}" rx="8" fill="#2b2638"/>'
    )


def key(x: float, y: float, index: int, label: str, css: str = "", ghost: bool = False) -> str:
    cap, side = ACCENTS.get(divmod(index, COLS), CAP)
    size = UNIT - GAP
    font = 22 if len(label) == 1 else 14
    text = f'<text x="{x + size / 2}" y="{y + 25 + font / 3:.1f}" font-size="{font}">{escape(label)}</text>' if label else ""
    group = '<g opacity=".5">' if ghost else "<g>"
    cap_group = f'<g class="{css}">' if css else "<g>"
    return (
        f'{group}<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="8" fill="{side}"/>'
        f'{cap_group}<rect x="{x + 4}" y="{y + 2}" width="{size - 8}" height="{size - 12}" rx="7" fill="{cap}"/>{text}</g></g>'
    )


def position(index: int, x: float, y: float) -> tuple[float, float]:
    row, col = divmod(index, COLS)
    return x + PAD + col * UNIT, y + PAD + row * UNIT


def svg(width: float, height: float, title: str, style: str, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" '
        f'aria-label="{escape(title, quote=True)}">\n<title>{escape(title)}</title>\n'
        f"<style>{style}</style>\n{body}\n</svg>\n"
    )


def draw_layer(name: str, layers: dict[str, list[str]]) -> str:
    """One layer. Keys that fall through to the base layer show its legend, faded."""
    keys = []
    for index, code in enumerate(layers[name]):
        through = code == "_______"
        label = legend(layers["_COLEMAK"][index] if through else code)
        keys.append(key(*position(index, 4, 4), index, label, ghost=through or code == "xxxxxxx"))
    title = f"The {LAYERS[name]} layer"
    return svg(BOARD_W + 8, BOARD_H + 15, title, STYLE, board(4, 4) + "\n" + "\n".join(keys))


def draw_typing(lines: list[str], layers: dict[str, list[str]]) -> str:
    """The base layer typing `lines` in a loop, with CSS only: GitHub shows no scripts in images."""
    labels = [legend(code) for code in layers["_COLEMAK"]]
    where = {label: i for i, label in enumerate(labels) if len(label) == 1} | {" ": labels.index("space")}
    if missing := sorted(set("".join(lines)) - set(where)):
        sys.exit(f"Not on the base layer: {missing}")

    step, hold, clear = 0.13, 2.2, 0.5
    total = sum(len(line) * step + hold + clear for line in lines)
    width, text_y, top, char = BOARD_W + 40, 52, 92, 19.2
    presses: dict[int, list[float]] = {}
    css, words, clock = [], [], 0.0

    def pct(seconds: float) -> str:
        return f"{100 * seconds / total:.3f}%"

    for number, line in enumerate(lines):
        left = (width - len(line) * char) / 2
        start, end = clock, clock + len(line) * step + hold
        stops = []
        for i, letter in enumerate(line):
            at = clock + (i + 1) * step
            presses.setdefault(where[letter], []).append(at)
            stops.append(f"{pct(at)}{{transform:translateX({(i + 1) * char:.1f}px)}}")
        # A cover in the background colour slides right, one character at a time, and uncovers the text.
        css.append(f"@keyframes c{number}{{0%,{pct(start)}{{transform:translateX(0)}}{''.join(stops)}to{{transform:translateX({len(line) * char:.1f}px)}}}}")
        css.append(f"@keyframes l{number}{{0%{{opacity:{int(number == 0)}}}{pct(start)}{{opacity:1}}{pct(end)}{{opacity:0}}to{{opacity:0}}}}")
        css.append(f".l{number}{{animation:l{number} {total:.2f}s step-end infinite}}.c{number}{{animation:c{number} {total:.2f}s step-end infinite}}")
        glyphs = "".join(
            f'<text x="{left + (i + 0.5) * char:.1f}" y="{text_y}" font-size="32">{escape(letter)}</text>'
            for i, letter in enumerate(line)
            if letter != " "
        )
        words.append(
            f'<g class="line l{number}">{glyphs}<g class="cover c{number}">'
            f'<rect x="{left:.1f}" y="14" width="{len(line) * char + 4:.1f}" height="54" fill="#f4eff9"/>'
            f'<rect x="{left + 2:.1f}" y="22" width="3" height="38" fill="#9c7cc7"/></g></g>'
        )
        clock = end + clear

    keys = []
    for index, label in enumerate(labels):
        name = f"k{index}" if index in presses else ""
        if name:
            frames = "".join(
                f"{pct(at - 0.05)}{{transform:none;filter:none}}{pct(at)}{{transform:translateY(5px);filter:brightness(.86)}}{pct(at + 0.12)}{{transform:none;filter:none}}"
                for at in merge(presses[index])
            )
            css.append(f"@keyframes {name}{{0%{{transform:none}}{frames}to{{transform:none}}}}.{name}{{animation:{name} {total:.2f}s linear infinite}}")
        keys.append(key(*position(index, 20, top), index, label, css=name))

    still = "@media (prefers-reduced-motion:reduce){*{animation:none!important}.cover,.line~.line{display:none}}"
    height = top + BOARD_H + 27
    body = f'<rect width="{width}" height="{height}" rx="18" fill="#f4eff9"/>\n' + "\n".join(words) + "\n" + board(20, top) + "\n" + "\n".join(keys)
    return svg(width, height, "A small keyboard types: " + ". ".join(lines), STYLE + "\n" + "\n".join(css) + "\n" + still, body)


def merge(times: list[float]) -> list[float]:
    """Drop a press that starts before the last one has finished, so the keyframes stay in order."""
    kept: list[float] = []
    for at in times:
        if not kept or at - kept[-1] > 0.171:
            kept.append(at)
    return kept


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="compare with the files instead of writing them")
    parser.add_argument("--out", type=Path, help="write one typing animation here")
    parser.add_argument("--type", action="append", metavar="TEXT", help="a line to type, with --out")
    args = parser.parse_args()
    if bool(args.out) != bool(args.type):
        parser.error("--out and --type go together")

    layers = read_layers((ROOT / "keymap.c").read_text())
    if args.out:
        args.out.write_text(draw_typing(args.type, layers))
        return

    files = {MEDIA / "typing.svg": draw_typing(HERO, layers)}
    files |= {MEDIA / f"{short}.svg": draw_layer(name, layers) for name, short in LAYERS.items()}
    if args.check:
        stale = [str(p.relative_to(ROOT)) for p, text in files.items() if not p.exists() or p.read_text() != text]
        if stale:
            sys.exit(f"Out of date: {', '.join(stale)}. Run: python tools/draw.py")
        return
    MEDIA.mkdir(parents=True, exist_ok=True)
    for path, text in files.items():
        path.write_text(text)


if __name__ == "__main__":
    main()
