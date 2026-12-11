"""netrics logo kit (Flap direction): masters, lockups, board, motion, tvOS layers.

Run from the repo root:  python tools/gen_kit.py
(needs fonttools and skia-pathops, see tools/requirements.txt)

Writes the SVG masters to assets/ and the colour tokens to tokens/.
Raster files (assets/png, assets/web) are rendered from these SVGs; see README.md.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from textpath import outline  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets")
MANROPE = os.path.join(ROOT, "fonts", "manrope", "Manrope[wght].ttf")

ORANGE = "#FF5A1F"   # Signal orange
DEEP = "#C93D0A"     # Signal deep: orange for text and links on light backgrounds
INK = "#161A21"      # Graphite
PAPER = "#F4F2EE"    # Paper
TITLE = "netrics"

# --- geometry (256 grid). Tile 184x216, split band y124..132, notches 12 deep.
TILE = ("M36 52A32 32 0 0 1 68 20H188A32 32 0 0 1 220 52V124H208V132H220V204"
        "A32 32 0 0 1 188 236H68A32 32 0 0 1 36 204V132H48V124H36Z")
N_TOP = "M72 124V68H128A56 56 0 0 1 184 124H150A22 22 0 0 0 106 124Z"
N_BOTTOM = "M72 132H106V188H72Z M150 132H184V188H150Z"
N_SPLIT = N_TOP + N_BOTTOM
TILE_SMALL = ("M36 52A32 32 0 0 1 68 20H188A32 32 0 0 1 220 52V204"
              "A32 32 0 0 1 188 236H68A32 32 0 0 1 36 204Z")
N_SOLID = "M72 188V68H128A56 56 0 0 1 184 124V188H150V124A22 22 0 0 0 106 124V188Z"
TILE_BOX = (36, 20, 184, 216)


def f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def write(sub, name, body, box, title=TITLE, extra=""):
    x, y, w, h = box
    os.makedirs(os.path.join(OUT, sub), exist_ok=True)
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{f(x)} {f(y)} {f(w)} {f(h)}">'
           f"<title>{title}</title>{extra}{body}</svg>\n")
    with open(os.path.join(OUT, sub, name), "w") as fh:
        fh.write(doc)


def symbol(color, small=False):
    tile, holes = (TILE_SMALL, N_SOLID) if small else (TILE, N_SPLIT)
    return f'<path fill="{color}" fill-rule="evenodd" d="{tile}{holes}"/>'


def rrect(x, y, w, h, r):
    return (f"M{f(x)} {f(y + r)}A{f(r)} {f(r)} 0 0 1 {f(x + r)} {f(y)}H{f(x + w - r)}"
            f"A{f(r)} {f(r)} 0 0 1 {f(x + w)} {f(y + r)}V{f(y + h - r)}"
            f"A{f(r)} {f(r)} 0 0 1 {f(x + w - r)} {f(y + h)}H{f(x + r)}"
            f"A{f(r)} {f(r)} 0 0 1 {f(x)} {f(y + h - r)}Z")


# ------------------------------------------------------------------ symbol
for tag, col in (("", ORANGE), ("-ink", INK), ("-paper", PAPER)):
    write("svg", f"netrics-symbol{tag}.svg", symbol(col), (0, 0, 256, 256))
    write("svg", f"netrics-symbol{tag}-tight.svg", symbol(col), TILE_BOX)
write("svg", "netrics-symbol-small.svg", symbol(ORANGE, small=True), (0, 0, 256, 256))
# the character alone, for coloured surfaces (stickers, slides, TV corner bug)
write("svg", "netrics-n-paper.svg", f'<path fill="{PAPER}" d="{N_SPLIT}"/>', (64, 60, 128, 136))
write("svg", "netrics-n-ink.svg", f'<path fill="{INK}" d="{N_SPLIT}"/>', (64, 60, 128, 136))

# ------------------------------------------------------------------ wordmark
WM_SIZE, WM_TRACK = 178, -20
wd, wg, wadv = outline(MANROPE, "netrics", WM_SIZE, x=0, baseline=0, wght=800, tracking=WM_TRACK)
w_top = min(g["top"] for g in wg if "top" in g)
w_bot = max(g["bottom"] for g in wg if "bottom" in g)
w_x0 = wg[0]["x0"]
w_x1 = wg[-1]["x1"]
for tag, col in (("", INK), ("-paper", PAPER), ("-orange", ORANGE)):
    write("svg", f"netrics-wordmark{tag}.svg", f'<path fill="{col}" d="{wd}"/>',
          (w_x0 - 4, w_top - 4, w_x1 - w_x0 + 8, w_bot - w_top + 8))

# ------------------------------------------------------------------ horizontal lockup
# Tile height 216; wordmark x-height matched to the n inside the tile (68..188).
GAP = 44
xh = outline(MANROPE, "x", WM_SIZE, wght=800)[1][0]
x_height = xh["bottom"] - xh["top"]
scale = 104 / x_height                     # x-height a little under the tile's n (120)
lx = 220 + GAP - w_x0 * scale
lbase = 188
lockw = 220 + GAP + (w_x1 - w_x0) * scale


def horizontal(tile_col, text_col):
    return (symbol(tile_col)
            + f'<path fill="{text_col}" transform="translate({f(lx)} {f(lbase)}) scale({f(scale)})" d="{wd}"/>')


HBOX = (36, 20, lockw - 36, 216)
write("svg", "netrics-horizontal.svg", horizontal(ORANGE, INK), HBOX)
write("svg", "netrics-horizontal-on-dark.svg", horizontal(ORANGE, PAPER), HBOX)
write("svg", "netrics-horizontal-ink.svg", horizontal(INK, INK), HBOX)
write("svg", "netrics-horizontal-paper.svg", horizontal(PAPER, PAPER), HBOX)

# ------------------------------------------------------------------ stacked lockup
s_scale = 300 / (w_x1 - w_x0)
s_w = (w_x1 - w_x0) * s_scale
s_cx = 128
s_x = s_cx - s_w / 2 - w_x0 * s_scale
s_base = 236 + 44 + (-w_top) * s_scale     # 44 units below tile, measured to the ascender
desc = (w_bot) * s_scale
SBOX = (min(36, s_cx - s_w / 2) - 8, 20, max(184, s_w) + 16, s_base + desc - 20 + 8)


def stacked(tile_col, text_col):
    return (symbol(tile_col)
            + f'<path fill="{text_col}" transform="translate({f(s_x)} {f(s_base)}) scale({f(s_scale)})" d="{wd}"/>')


write("svg", "netrics-stacked.svg", stacked(ORANGE, INK), SBOX)
write("svg", "netrics-stacked-on-dark.svg", stacked(ORANGE, PAPER), SBOX)
write("svg", "netrics-stacked-ink.svg", stacked(INK, INK), SBOX)

# ------------------------------------------------------------------ flap board (name spelled in tiles)
BT_W, BT_H, BT_GAP, BT_R = 150, 200, 16, 26
band = BT_H / 2


# Letters must be holes: build each tile as ONE evenodd path (tile outline + glyph outline).
def board_tiles(tile_col, text="netrics"):
    out, x = "", 0
    for ch in text:
        g0 = outline(MANROPE, ch, 170, x=0, baseline=0, wght=800)[1][0]
        gx = x + BT_W / 2 - (g0["x0"] + g0["x1"]) / 2
        gy = band + (x_height * 170 / WM_SIZE) / 2
        gd = outline(MANROPE, ch, 170, x=gx, baseline=gy, wght=800, clean=True)[0]
        t = (f"M{f(x)} {f(BT_R)}A{BT_R} {BT_R} 0 0 1 {f(x + BT_R)} 0H{f(x + BT_W - BT_R)}"
             f"A{BT_R} {BT_R} 0 0 1 {f(x + BT_W)} {BT_R}V{f(band - 4)}H{f(x + BT_W - 10)}V{f(band + 4)}"
             f"H{f(x + BT_W)}V{f(BT_H - BT_R)}A{BT_R} {BT_R} 0 0 1 {f(x + BT_W - BT_R)} {BT_H}"
             f"H{f(x + BT_R)}A{BT_R} {BT_R} 0 0 1 {f(x)} {f(BT_H - BT_R)}V{f(band + 4)}H{f(x + 10)}"
             f"V{f(band - 4)}H{f(x)}Z")
        out += (f'<path fill="{tile_col}" fill-rule="evenodd" d="{t}{gd}"/>'
                f'<path fill="{tile_col}" d="M{f(x + 10)} {f(band - 4)}H{f(x + BT_W - 10)}V{f(band + 4)}H{f(x + 10)}Z"/>')
        x += BT_W + BT_GAP
    return out, x - BT_GAP


for tag, col in (("", ORANGE), ("-ink", INK), ("-paper", PAPER)):
    body, bw = board_tiles(col)
    write("svg", f"netrics-board{tag}.svg", body, (0, 0, bw, BT_H))

# ------------------------------------------------------------------ motion: the flip (loops every 4 s)
css = ("<style>"
       ".flap{transform-box:view-box;transform-origin:128px 128px}"
       ".fall{animation:fall 4s cubic-bezier(.55,0,1,.45) infinite}"
       ".land{animation:land 4s cubic-bezier(0,.55,.45,1) infinite}"
       "@keyframes fall{0%,70%{transform:scaleY(1)}80%,100%{transform:scaleY(0)}}"
       "@keyframes land{0%,80%{transform:scaleY(0)}90%,100%{transform:scaleY(1)}}"
       "@media (prefers-reduced-motion:reduce){.fall,.land{animation:none}.land{transform:scaleY(0)}}"
       "</style>")
top_half = f'<path fill-rule="evenodd" d="M36 52A32 32 0 0 1 68 20H188A32 32 0 0 1 220 52V124H36Z{N_TOP}"/>'
bot_half = f'<path fill-rule="evenodd" d="M36 132H220V204A32 32 0 0 1 188 236H68A32 32 0 0 1 36 204Z{N_BOTTOM}"/>'
flip = (f'<g fill="{ORANGE}">{top_half}{bot_half}'
        f'<g class="flap fall">{top_half}</g><g class="flap land">{bot_half}</g></g>')
write("motion", "netrics-flip.svg", flip, (0, 0, 256, 256), extra=css)

# ------------------------------------------------------------------ app icons
# Full-bleed orange, paper n with the split; the tile edge is the icon edge.
def icon_body(w, h, n_h, bg=ORANGE, fg="#FFFFFF"):
    s = n_h / 120
    tx = w / 2 - 128 * s
    ty = h / 2 - 128 * s - 0.02 * h
    return (f'<rect width="{w}" height="{h}" fill="{bg}"/>'
            f'<path fill="{fg}" transform="translate({f(tx)} {f(ty)}) scale({f(s)})" d="{N_SPLIT}"/>')


write("app", "app-icon-1024.svg", icon_body(1024, 1024, 520), (0, 0, 1024, 1024))
write("app", "app-icon-1024-dark.svg", icon_body(1024, 1024, 520, bg=INK, fg=ORANGE), (0, 0, 1024, 1024))
# tvOS layered icon: back = colour, front = character (parallax). 400x240 @1x, 1280x768 App Store.
for w, h in ((400, 240), (800, 480), (1280, 768)):
    write("app", f"tvos-icon-{w}x{h}-back.svg", f'<rect width="{w}" height="{h}" fill="{ORANGE}"/>', (0, 0, w, h))
    s = (h * 0.5) / 120
    write("app", f"tvos-icon-{w}x{h}-front.svg",
          f'<path fill="#FFFFFF" transform="translate({f(w / 2 - 128 * s)} {f(h / 2 - 128 * s)}) scale({f(s)})" d="{N_SPLIT}"/>',
          (0, 0, w, h))
# Top shelf 1920x720: the board on graphite
body, bw = board_tiles(ORANGE)
s = 1500 / bw
write("app", "tvos-top-shelf-1920x720.svg",
      f'<rect width="1920" height="720" fill="{INK}"/>'
      f'<g transform="translate({f((1920 - bw * s) / 2)} {f((720 - BT_H * s) / 2)}) scale({f(s)})">{body}</g>',
      (0, 0, 1920, 720))

# ------------------------------------------------------------------ social
write("social", "og-1200x630.svg",
      f'<rect width="1200" height="630" fill="{INK}"/>'
      f'<g transform="translate({f((1200 - bw * 0.62) / 2)} 190) scale(0.62)">{body}</g>',
      (0, 0, 1200, 630))
write("social", "avatar-512.svg", icon_body(512, 512, 250), (0, 0, 512, 512))
# ------------------------------------------------------------------ tokens
COLORS = {
    "signal-orange": (ORANGE, "Logo, accent on dark surfaces. Not for text on light."),
    "signal-deep": (DEEP, "Orange text and links on light surfaces (5.1:1 on white)."),
    "graphite": (INK, "Text, one-colour logo, dark surfaces."),
    "paper": (PAPER, "Light surfaces, reversed logo."),
}
TOK = os.path.join(ROOT, "tokens")
os.makedirs(TOK, exist_ok=True)
head = "Generated by tools/gen_kit.py from netrics-so/brand. Do not edit; change the brand repo."
with open(os.path.join(TOK, "tokens.json"), "w") as fh:
    json.dump({"$comment": head,
               "color": {k: {"value": v, "description": d} for k, (v, d) in COLORS.items()},
               "font": {"family": "Manrope", "wordmark": {"weight": 800, "tracking": "-0.02em"}}},
              fh, indent=2)
    fh.write("\n")
with open(os.path.join(TOK, "tokens.css"), "w") as fh:
    fh.write(f"/* {head} */\n:root {{\n")
    for k, (v, d) in COLORS.items():
        fh.write(f"  --netrics-{k}: {v}; /* {d} */\n")
    fh.write('  --netrics-font: "Manrope", system-ui, sans-serif;\n}\n')


def swift_rgb(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return f"red: {r:.4f}, green: {g:.4f}, blue: {b:.4f}"


with open(os.path.join(TOK, "NetricsBrand.swift"), "w") as fh:
    fh.write(f"// {head}\nimport SwiftUI\n\nenum NetricsBrand {{\n")
    for k, (v, d) in COLORS.items():
        name = "".join(p.capitalize() if i else p for i, p in enumerate(k.split("-")))
        fh.write(f"    /// {d} {v}\n    static let {name} = Color({swift_rgb(v)})\n")
    fh.write("}\n")
print("ok")
