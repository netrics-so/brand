"""Round 2 logo concepts for netrics (exploration, greyscale).

Run: python3 -I gen_round2.py <font-dir> <out-dir>
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from textpath import outline  # noqa: E402

FONT_DIR, OUT = sys.argv[1], sys.argv[2]
MANROPE = os.path.join(FONT_DIR, "Manrope.ttf")
os.makedirs(OUT, exist_ok=True)


def f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def svg(name, body, w=256, h=256, title="netrics logo concept"):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(w)} {f(h)}">'
           f"<title>{title}</title>{body}</svg>\n")
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(doc)


def rrect(x, y, w, h, r):
    return (f"M{f(x)} {f(y + r)}A{f(r)} {f(r)} 0 0 1 {f(x + r)} {f(y)}H{f(x + w - r)}"
            f"A{f(r)} {f(r)} 0 0 1 {f(x + w)} {f(y + r)}V{f(y + h - r)}"
            f"A{f(r)} {f(r)} 0 0 1 {f(x + w - r)} {f(y + h)}H{f(x + r)}"
            f"A{f(r)} {f(r)} 0 0 1 {f(x)} {f(y + h - r)}Z")


def wordmark(x, baseline, size, wght=800, tracking=-20, text="netrics"):
    d, glyphs, adv = outline(MANROPE, text, size, x=x, baseline=baseline, wght=wght, tracking=tracking)
    return d, glyphs, adv


def lockup(name, symbol_body, gap=40, size=178, baseline=190, wght=800):
    """Symbol (256 box) + Manrope wordmark, height 256."""
    x = 256 + gap
    d, glyphs, adv = wordmark(x, baseline, size, wght)
    w = x + adv + 8
    svg(name, f'<g>{symbol_body}</g><path d="{d}"/>', w=w)


# ---------------------------------------------------------------- 1 Flap
# Split-flap tile: two halves with a gap, axle pins at the sides, n knocked out.
tile = ("M36 52A32 32 0 0 1 68 20H188A32 32 0 0 1 220 52V123H208V133H220V204"
        "A32 32 0 0 1 188 236H68A32 32 0 0 1 36 204V133H48V123H36Z")
holes = ("M72 123V68H128A56 56 0 0 1 184 124V123H150A22 22 0 0 0 106 123Z"
         "M72 133H106V188H72Z M150 133H184V188H150Z")
flap = f'<path fill-rule="evenodd" d="{tile}{holes}"/>'
svg("flap-symbol.svg", flap)
lockup("flap-lockup.svg", flap)

# ---------------------------------------------------------------- 2 Readout
# Seven-segment letters. Segments: a top, b upper right, c lower right, d bottom,
# e lower left, f upper left, g middle.


def seg_h(x0, x1, yc, t, g):
    h = t / 2
    return (f"M{f(x0 + g)} {f(yc)}L{f(x0 + g + h)} {f(yc - h)}H{f(x1 - g - h)}"
            f"L{f(x1 - g)} {f(yc)}L{f(x1 - g - h)} {f(yc + h)}H{f(x0 + g + h)}Z")


def seg_v(xc, y0, y1, t, g):
    h = t / 2
    return (f"M{f(xc)} {f(y0 + g)}L{f(xc + h)} {f(y0 + g + h)}V{f(y1 - g - h)}"
            f"L{f(xc)} {f(y1 - g)}L{f(xc - h)} {f(y1 - g - h)}V{f(y0 + g + h)}Z")


ROUND = False


def seg_hr(x0, x1, yc, t, g):
    return rrect(x0 + g, yc - t / 2, x1 - x0 - 2 * g, t, t / 2)


def seg_vr(xc, y0, y1, t, g):
    return rrect(xc - t / 2, y0 + g, t, y1 - y0 - 2 * g, t / 2)


def seven(x, y, w, h, t, g, segs, dot=False):
    l, r = x + t / 2, x + w - t / 2
    tp, md, bt = y + t / 2, y + h / 2, y + h - t / 2
    H, V = (seg_hr, seg_vr) if ROUND else (seg_h, seg_v)
    parts = {
        "a": H(l, r, tp, t, g), "g": H(l, r, md, t, g), "d": H(l, r, bt, t, g),
        "f": V(l, tp, md, t, g), "e": V(l, md, bt, t, g),
        "b": V(r, tp, md, t, g), "c": V(r, md, bt, t, g),
    }
    out = "".join(parts[s] for s in segs)
    if dot and ROUND:  # i: a stem from below the dot to the baseline, round dot on top
        out = rrect(x, y + h * 0.34, t, h * 0.66, t / 2)
        out += f"M{f(x)} {f(y + t / 2)}A{f(t / 2)} {f(t / 2)} 0 1 1 {f(x + t)} {f(y + t / 2)}A{f(t / 2)} {f(t / 2)} 0 1 1 {f(x)} {f(y + t / 2)}Z"
    elif dot:  # i-dot: a square at the upper-left segment position
        out += rrect(x, y + h * 0.2, t, t, t * 0.18)
    return out


FULL = {"n": "afebc", "e": "abfged", "t": "fegd", "r": "afe", "i": "e", "c": "afed", "s": "afgcd"}
LOWER = {"n": "egc", "e": "abfged", "t": "fegd", "r": "eg", "i": "e", "c": "egd", "s": "afgcd"}


def readout(mapping, x, y, w, h, t, g, space):
    d, cx = "", x
    for ch in "netrics":
        cw = t if ch == "i" else w
        d += seven(cx, y, cw, h, t, g, mapping[ch], dot=(ch == "i"))
        cx += cw + space
    return d, cx - space


for tag, mapping in (("full", FULL), ("lower", LOWER)):
    d, end = readout(mapping, 16, 40, 88, 176, 26, 3.5, 30)
    svg(f"readout-wordmark-{tag}.svg", f'<path d="{d}"/>', w=end + 16)
svg("readout-symbol.svg", f'<path d="{seven(48, 24, 160, 208, 40, 5, FULL["n"])}"/>')
ROUND = True
d, end = readout(FULL, 16, 40, 88, 176, 26, 5, 30)
svg("readout-wordmark-round.svg", f'<path d="{d}"/>', w=end + 16)
svg("readout-symbol-round.svg", f'<path d="{seven(56, 32, 144, 192, 32, 6, FULL["n"])}"/>')
ROUND = False

# ---------------------------------------------------------------- 3 Net (bottom line)
d, glyphs, adv = wordmark(8, 170, 200, 800)
n0, t1 = glyphs[0]["x0"], glyphs[2]["x1"]
rule = 16
rules = rrect(n0, 194, t1 - n0, rule, 2) + rrect(n0, 194 + rule + 11, t1 - n0, rule, 2)
svg("net-wordmark.svg", f'<path d="{d}"/><path d="{rules}"/>', w=8 + adv + 8)
# Symbol: n over a double rule
nd, ng, nadv = outline(MANROPE, "n", 230, x=0, baseline=0, wght=800)
gw = ng[0]["x1"] - ng[0]["x0"]
gh = ng[0]["bottom"] - ng[0]["top"]
dx = 128 - (ng[0]["x0"] + gw / 2)
block_h = gh + 18 + 2 * 22 + 14
dy = (256 - block_h) / 2 - ng[0]["top"]
y_rule = dy + 18
sym = (f'<path transform="translate({f(dx)} {f(dy)})" d="{nd}"/>'
       + f'<path d="{rrect(128 - gw / 2, y_rule, gw, 22, 3) + rrect(128 - gw / 2, y_rule + 36, gw, 22, 3)}"/>')
svg("net-symbol.svg", sym)

# ---------------------------------------------------------------- 4 Wall (hanging frame)
frame = rrect(20, 100, 216, 132, 22)
nd2, ng2, _ = outline(MANROPE, "n", 150, x=0, baseline=0, wght=800)
g2 = ng2[0]
nx = 128 - (g2["x0"] + g2["x1"]) / 2
ny = 166 - (g2["top"] + g2["bottom"]) / 2
wall = (f'<circle cx="128" cy="30" r="14"/>'
        f'<path fill="none" stroke="#000" stroke-width="11" stroke-linecap="round" d="M128 30L58 100M128 30L198 100"/>'
        f'<path fill-rule="evenodd" d="{frame}"/>'
        f'<path fill="#fff" transform="translate({f(nx)} {f(ny)})" d="{nd2}"/>')
svg("wall-symbol.svg", wall)
lockup("wall-lockup.svg", wall)

# ---------------------------------------------------------------- 5 n = (the count)
nd3, ng3, _ = outline(MANROPE, "n", 236, x=0, baseline=0, wght=800)
g3 = ng3[0]
skew = math.tan(math.radians(10))
# place n left, equals right; centre the pair
nw = g3["x1"] - g3["x0"]
nh = g3["bottom"] - g3["top"]
eq_w, eq_t, eq_gap = 62, 24, 20
total = nw + 22 + eq_w
x0 = (256 - total) / 2 + 6
ny3 = 128 - (g3["top"] + g3["bottom"]) / 2
neq = (f'<path transform="translate({f(x0 - g3["x0"])} {f(ny3)}) skewX(-10)" d="{nd3}"/>'
       f'<path d="{rrect(x0 + nw + 22, 128 - eq_gap / 2 - eq_t + 14, eq_w, eq_t, 4)}'
       f'{rrect(x0 + nw + 22, 128 + eq_gap / 2 + 14, eq_w, eq_t, 4)}"/>')
svg("count-symbol.svg", neq)
lockup("count-lockup.svg", neq)

print("ok")
