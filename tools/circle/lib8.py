import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import simple
from simple import plt, FancyBboxPatch, BG, INK, TEXT, MUTED, LINE, BLUE, LIGHTBLUE, GREY, RED, GREEN, AMBER, footer, hbars


def poster(title, subtitle, kicker):
    simple.KICK = kicker
    fig = plt.figure(figsize=(8, 10), dpi=250)
    fig.patch.set_facecolor(BG)
    fig.text(0.06, 0.955, kicker, fontsize=9, color=BLUE, fontweight="bold", va="top")
    fig.text(0.06, 0.925, title, fontsize=27, color=INK, fontweight="bold", va="top", linespacing=1.0)
    lines = title.count("\n") + 1
    y = 0.925 - 0.043 * lines - 0.016
    fig.text(0.06, y, subtitle, fontsize=11.5, color=TEXT, va="top", linespacing=1.45)
    return fig, y - 0.022 * (subtitle.count("\n") + 1)


def squarify(values, x, y, w, h):
    """Squarified treemap (Bruls et al.). values sorted desc, return list of rects (x,y,w,h)."""
    tot = sum(values)
    vals = [v * w * h / tot for v in values]
    rects = []

    def worst(row, side):
        s = sum(row)
        return max(max(side * side * r / (s * s), (s * s) / (side * side * r)) for r in row)

    def layout(row, x, y, w, h):
        s = sum(row)
        out = []
        if w >= h:
            rw = s / h
            yy = y
            for r in row:
                rh = r / rw
                out.append((x, yy, rw, rh)); yy += rh
            return out, (x + rw, y, w - rw, h)
        rh = s / w
        xx = x
        for r in row:
            rw = r / rh
            out.append((xx, y, rw, rh)); xx += rw
        return out, (x, y + rh, w, h - rh)

    rest = list(vals)
    row = []
    while rest:
        side = min(w, h)
        v = rest[0]
        if not row or worst(row + [v], side) <= worst(row, side):
            row.append(v); rest.pop(0)
        else:
            out, (x, y, w, h) = layout(row, x, y, w, h)
            rects += out; row = []
    if row:
        out, _ = layout(row, x, y, w, h)
        rects += out
    return rects
