# Shared style for the single-image posts (dark poster, 2000x2500 px, 4:5)
import json, math, glob
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Polygon, FancyBboxPatch, Rectangle
from matplotlib.collections import PatchCollection

for f in glob.glob("/usr/share/fonts/opentype/inter/*.otf"):
    fm.fontManager.addfont(f)
plt.rcParams["font.family"] = "Inter"

BG = "#0D1420"; PANEL = "#141D2E"; LINE = "#26324A"
CREAM = "#F3EAD3"; TEXT = "#D5DDEA"; MUTED = "#8E9DB6"; DIM = "#5E6C86"
GREEN = "#4ADE80"; YELLOW = "#FACC15"; ORANGE = "#FB923C"; BLUE = "#60A5FA"; PURPLE = "#C084FC"; WHITE = "#FFFFFF"
AUTHOR = "Your name  ·  your link"  # footer text printed on the image

def new_poster():
    fig = plt.figure(figsize=(8, 10), dpi=250)
    fig.patch.set_facecolor(BG)
    return fig

def header(fig, title, subtitle, kicker=None, title_size=30):
    y = 0.962
    fig.text(0.955, y, AUTHOR, fontsize=7.6, color=MUTED, va="top", ha="right", fontweight="semibold")
    if kicker:
        fig.text(0.045, y, kicker, fontsize=9.5, color=GREEN, fontweight="bold", va="top")
        y -= 0.024
    fig.text(0.045, y, title, fontsize=title_size, color=CREAM, fontweight="bold", va="top", linespacing=1.08)
    n = title.count("\n") + 1
    y -= 0.0445 * n * title_size / 30 + 0.016
    fig.text(0.045, y, subtitle, fontsize=10.5, color=MUTED, va="top", linespacing=1.35)
    return y

def footer(fig, lines):
    fig.add_artist(plt.Line2D([0.045, 0.955], [0.078, 0.078], color=LINE, lw=0.8))
    fig.text(0.045, 0.070, lines, fontsize=6.3, color=DIM, va="top", linespacing=1.45)

def load_regions():
    d = json.load(open("uz_adm1.json"))
    out = {}
    names = {"Ferghana": "Fergana", "Andijon": "Andijan", "Sirdaryo": "Syrdarya", "Bukhoro": "Bukhara"}
    for f in d["features"]:
        p = f["properties"]; g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        n = sum(len(r) for poly in polys for r in poly)
        name = names.get(p["name"], p["name"])
        if name == "Tashkent":
            name = "Tashkent city" if n < 100 else "Tashkent region"
        out[name] = [poly[0] for poly in polys]
    assert len(out) == 14, out.keys()
    return out

K = math.cos(math.radians(41.0))
def proj(lon, lat):
    return lon * K, lat

def hexmix(c1, c2, t):
    a = [int(c1[i:i+2], 16) for i in (1, 3, 5)]; b = [int(c2[i:i+2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))

# ---------- reusable blocks ----------
LAB14 = {"Karakalpakstan": (58.9, 43.4, None), "Navoi": (64.2, 41.9, None), "Bukhara": (63.3, 39.95, None), "Khorezm": (59.3, 40.3, (60.9, 41.3)),
         "Kashkadarya": (65.6, 38.75, None), "Surkhandarya": (69.3, 37.45, (67.5, 38.0)), "Samarkand": (66.45, 39.83, None), "Jizzakh": (67.75, 40.42, None),
         "Syrdarya": (70.0, 38.85, (68.75, 40.4)), "Tashkent region": (67.3, 42.9, (69.9, 41.5)), "Tashkent city": (70.4, 43.45, (69.28, 41.32)),
         "Namangan": (72.3, 42.35, (71.3, 41.0)), "Andijan": (73.25, 41.55, (72.45, 40.78)), "Fergana": (72.4, 39.2, (71.6, 40.3))}

def region_map(fig, vals, fmt, col, big=("Tashkent city",), dark=lambda name, v: False, accent=YELLOW, rect=(0.02, 0.405, 0.96, 0.418)):
    ax = fig.add_axes(list(rect)); ax.set_facecolor(BG); ax.axis("off")
    regs = load_regions()
    for name, rings in regs.items():
        for ring in rings:
            ax.add_patch(Polygon([proj(a, b) for a, b in ring], closed=True, facecolor=col(name, vals[name]), edgecolor=BG, lw=1.3, joinstyle="round"))
    ax.set_xlim(proj(55.6, 0)[0], proj(73.9, 0)[0]); ax.set_ylim(36.9, 45.9); ax.set_aspect("equal")
    SMALL = ("Samarkand", "Jizzakh")
    for name, (lon, lat, anchor) in LAB14.items():
        x, y = proj(lon, lat); v = vals[name]; isbig = name in big
        dk = anchor is None and dark(name, v)
        if anchor:
            ax2, ay2 = proj(*anchor); ys = y - 0.42 if ay2 < y else y + 0.42
            ax.plot([x, ax2], [ys, ay2], color=MUTED, lw=0.7, zorder=3); ax.plot([ax2], [ay2], "o", ms=2.6, color=CREAM, zorder=4)
        c1 = "#10202F" if dk else CREAM; c2 = "#10202F" if dk else TEXT
        fs = 15 if isbig else (9.6 if name in SMALL else 11.5)
        ax.text(x, y + (0.15 if name in SMALL else 0.20), fmt(v), fontsize=fs, fontweight="bold", color=accent if (anchor and isbig) else c1, ha="center", va="center", zorder=5)
        ax.text(x, y - (0.15 if name in SMALL else 0.22) - (0.06 if isbig else 0), name, fontsize=6.6 if name in SMALL else 7.4, color=c2 if not anchor else TEXT, ha="center", va="center", zorder=5, fontweight="medium")
    return ax

def legend_ramp(fig, colfn, lo, hi, lo_label, hi_label, title):
    lax = fig.add_axes([0.045, 0.428, 0.22, 0.011]); lax.axis("off")
    for i in range(60):
        lax.add_patch(Rectangle((i / 60, 0), 1 / 60 + 0.002, 1, color=colfn(lo + (hi - lo) * i / 59)))
    lax.set_xlim(0, 1); lax.set_ylim(0, 1)
    fig.text(0.045, 0.423, lo_label, fontsize=7, color=MUTED, va="top"); fig.text(0.265, 0.423, hi_label, fontsize=7, color=MUTED, va="top", ha="right")
    fig.text(0.045, 0.445, title, fontsize=7, color=MUTED, va="bottom")

def rank_two_cols(fig, title, rank, fmt, colfn, vmax, accent=GREEN, top=0.358, bar_of=lambda v: abs(v)):
    fig.text(0.045, top + 0.025, title, fontsize=8.5, color=accent, fontweight="bold", va="center")
    x0s = [0.045, 0.375]; step = 0.0232; half = (len(rank) + 1) // 2
    for i, (name, v) in enumerate(rank):
        c = i // half; r = i % half; x0 = x0s[c]; y = top - r * step
        fig.text(x0, y, f"{i+1}", fontsize=7.5, color=DIM, va="center", ha="left", fontweight="bold")
        fig.text(x0 + 0.022, y, name, fontsize=8.8, color=TEXT, va="center", ha="left")
        bw = max(0.004, 0.100 * bar_of(v) / vmax)
        fig.add_artist(FancyBboxPatch((x0 + 0.150, y - 0.0042), bw, 0.0084, boxstyle="round,pad=0,rounding_size=0.003", fc=colfn(name, v), ec="none", transform=fig.transFigure))
        fig.text(x0 + 0.150 + bw + 0.008, y, fmt(v), fontsize=8.8, color=CREAM, va="center", ha="left", fontweight="bold")

def facts_col(fig, facts, accent=YELLOW, fx=0.715, fy=0.392, size=17):
    for big, small in facts:
        fig.text(fx, fy, big, fontsize=size, color=accent, fontweight="bold", va="top")
        fig.text(fx, fy - 0.029, small, fontsize=7.6, color=TEXT, va="top", linespacing=1.35)
        fy -= 0.029 + 0.0155 * (small.count("\n") + 1) + 0.014

def idea_strip(fig, text, y=0.094, h=0.050, accent=GREEN):
    fig.add_artist(FancyBboxPatch((0.045, y), 0.91, h, boxstyle="round,pad=0,rounding_size=0.008", fc=PANEL, ec=LINE, lw=0.8, transform=fig.transFigure))
    fig.text(0.062, y + h / 2, "IDEA", fontsize=8, color=accent, fontweight="bold", va="center")
    fig.text(0.112, y + h / 2, text, fontsize=8.4, color=TEXT, va="center", linespacing=1.4)

def facts_row(ax, y, facts, accent=YELLOW, size=14.5):
    """Three aligned facts: big figure, two small lines under it."""
    for k, (big, small) in enumerate(facts):
        x = 0.045 + k*0.310
        ax.text(x, y, big, fontsize=size, color=accent, fontweight="bold", va="top")
        ax.text(x, y - 0.026, small, fontsize=7.5, color=TEXT, va="top", linespacing=1.35)

# ---------- batch 5 helpers (6 Dec 2026) ----------
def full_ax(fig):
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
    return ax

def table_block(ax, heads, rows, top=0.766, bot=0.257, rh_max=1.0, x0=0.045, w=0.910):
    """heads: [(x, text, ha)]. rows: list of rows; a row is a list of cells:
    ("rank"|"name"|"txt"|"val"|"dim", x, text[, color[, ha[, dy[, fontsize]]]])  or  ("bar", x, width, color)  or ("seg", x, width, color, label, labelcolor).
    The table fills top..bot. Returns (bottom edge, row height)."""
    n = len(rows); rh = min(rh_max, (top - bot) / n); s = max(0.72, min(1.0, rh / 0.0345)); ytop = top - rh / 2
    for x, t, ha in heads:
        ax.text(x, top + 0.012, t, fontsize=6.8, color=MUTED, fontweight="bold", ha=ha, va="center")
    for i, row in enumerate(rows):
        y = ytop - i * rh
        ax.add_patch(FancyBboxPatch((x0, y - rh / 2 + 0.002), w, rh - 0.004, boxstyle="round,pad=0,rounding_size=0.005", fc=PANEL, ec="none", zorder=0))
        for c in row:
            k = c[0]
            if k == "bar":
                ax.add_patch(FancyBboxPatch((c[1], y - 0.0065 * s + (c[4] if len(c) > 4 else 0)), max(0.004, c[2]), 0.013 * s, boxstyle="round,pad=0,rounding_size=0.003", fc=c[3], ec="none", zorder=3))
            elif k == "seg":
                ax.add_patch(Rectangle((c[1], y - rh * 0.27), max(0.001, c[2] - 0.002), rh * 0.54, fc=c[3], ec="none", zorder=3))
                if len(c) > 4 and c[4]:
                    ax.text(c[1] + c[2] / 2, y, c[4], fontsize=8.6 * s, color=c[5], fontweight="bold", ha="center", va="center", zorder=4)
            else:
                col = c[3] if len(c) > 3 and c[3] else {"rank": MUTED, "name": CREAM, "txt": TEXT, "val": CREAM, "dim": MUTED}[k]
                ha = c[4] if len(c) > 4 else ("right" if k == "rank" else "left")
                fs = {"rank": 8.4, "name": 9.6, "txt": 8.2, "val": 10, "dim": 7.6}[k] * s
                dy = c[5] if len(c) > 5 else 0
                if len(c) > 6: fs = c[6]
                ax.text(c[1], y + dy, c[2], fontsize=fs, color=col, fontweight="bold" if k in ("rank", "name", "val") else "normal", ha=ha, va="center")
    return ytop - (n - 1) * rh - rh / 2, rh

def legend_line(ax, y, items, x=0.045, gap=0.018):
    """items: [(color, text)] drawn left to right with measured spacing."""
    fig = ax.figure; r = fig.canvas.get_renderer()
    for col, t in items:
        ax.text(x, y, "■", fontsize=7, color=col, va="center")
        tt = ax.text(x + 0.015, y, t, fontsize=7.4, color=TEXT, va="center")
        bb = tt.get_window_extent(r); x = x + 0.015 + bb.width / fig.bbox.width + gap

def finish(fig, ax, facts_y, facts, idea, foot, out, idea_h=0.050, accent=YELLOW):
    facts_row(ax, facts_y, facts, accent=accent)
    idea_strip(fig, idea, y=0.094, h=idea_h)
    footer(fig, foot)
    fig.savefig(out, facecolor=BG); print(out)
