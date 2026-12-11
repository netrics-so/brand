"""Outline text from a (variable) TTF into SVG path data, with per-glyph boxes.

Used for logo exploration: lockups without live <text>.
"""
from functools import lru_cache

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer


@lru_cache(maxsize=None)
def load(path: str, wght: int) -> TTFont:
    font = TTFont(path)
    if "fvar" in font:
        font = instancer.instantiateVariableFont(font, {"wght": wght})
    return font


def outline(path, text, size, x=0.0, baseline=0.0, wght=700, tracking=0.0, clean=False):
    """Return (d, glyphs, advance). tracking is in font units per 1000 em.

    clean=True merges overlapping contours (needs skia-pathops), so the outline
    can be cut out of a shape with fill-rule evenodd.
    """
    font = load(path, wght)
    upem = font["head"].unitsPerEm
    scale = size / upem
    cmap = font.getBestCmap()
    gs = font.getGlyphSet()
    hmtx = font["hmtx"]
    pen = SVGPathPen(gs)
    if clean:
        from pathops import Path
        ppath = Path()
        draw_pen = ppath.getPen()
    else:
        draw_pen = pen
    glyphs = []
    cx = x
    for ch in text:
        name = cmap[ord(ch)]
        adv = hmtx[name][0] * scale
        t = (scale, 0, 0, -scale, cx, baseline)
        gs[name].draw(TransformPen(draw_pen, t))
        bp = BoundsPen(gs)
        gs[name].draw(bp)
        if bp.bounds:
            x0, y0, x1, y1 = bp.bounds
            glyphs.append(dict(ch=ch, x=cx, adv=adv, x0=cx + x0 * scale, x1=cx + x1 * scale,
                               top=baseline - y1 * scale, bottom=baseline - y0 * scale))
        else:
            glyphs.append(dict(ch=ch, x=cx, adv=adv))
        cx += adv + tracking / 1000 * size
    if clean:
        ppath.simplify()
        ppath.draw(pen)
    return pen.getCommands(), glyphs, cx - x
