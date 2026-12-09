# One-glance style (9 Dec 2026, after Azizullo's feedback on batch 7):
# one message per image, every item labelled the same way, nothing cut off,
# no facts row, no IDEA strip, no notes inside the chart. 2000x2500 px (4:5).
import glob, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch
for f in glob.glob("/usr/share/fonts/opentype/inter/*.otf"):
    fm.fontManager.addfont(f)
plt.rcParams["font.family"] = "Inter"

BG = "#FAF8F3"; INK = "#1C2230"; TEXT = "#3A4150"; MUTED = "#7D8491"; LINE = "#DDD8CC"
BLUE = "#2F6FD6"; LIGHTBLUE = "#A9C3EE"; RED = "#D2483F"; GREEN = "#3A9E6B"; GREY = "#C9C4B8"; AMBER = "#E3A22B"
AUTHOR = "Azizullo Temirov  ·  linkedin.com/in/azizullo"
KICK = "DRAFT STATE BUDGET OF UZBEKISTAN FOR 2027"


def poster(title, subtitle, n, total=5):
    fig = plt.figure(figsize=(8, 10), dpi=250)
    fig.patch.set_facecolor(BG)
    fig.text(0.06, 0.955, f"{KICK}   ·   {n} OF {total}", fontsize=9, color=BLUE, fontweight="bold", va="top")
    fig.text(0.06, 0.925, title, fontsize=27, color=INK, fontweight="bold", va="top", linespacing=1.0)
    lines = title.count("\n") + 1
    y = 0.925 - 0.043 * lines - 0.016
    fig.text(0.06, y, subtitle, fontsize=11.5, color=TEXT, va="top", linespacing=1.45)
    return fig, y - 0.022 * (subtitle.count("\n") + 1)


def footer(fig, line):
    top = 0.082 + 0.019 * (line.count("\n") - 1)
    fig.add_artist(plt.Line2D([0.06, 0.94], [top, top], color=LINE, lw=0.9))
    fig.text(0.06, top - 0.011, line, fontsize=7.6, color=MUTED, va="top", linespacing=1.45)
    fig.text(0.06, 0.027, "Data and code: github.com/azakapro/uzbekistan-open-data   ·   " + AUTHOR,
             fontsize=7.6, color=MUTED, va="top")


def hbars(fig, rect, rows, fmt, colors, label_size=12.5, value_size=12.5, xmax=None):
    """rows: list of (label, value). Label above each bar, value at the bar's end. All rows labelled."""
    ax = fig.add_axes(rect)
    ax.set_facecolor(BG)
    n = len(rows)
    xmax = xmax or max(v for _, v in rows) * 1.18
    for i, ((lab, v), c) in enumerate(zip(rows, colors)):
        y = n - 1 - i
        ax.add_patch(FancyBboxPatch((0, y - 0.16), v, 0.34, boxstyle="round,pad=0,rounding_size=0.06",
                                    mutation_aspect=1, fc=c, ec="none"))
        ax.text(0, y + 0.27, lab, fontsize=label_size, color=INK, va="bottom", ha="left")
        ax.text(v + xmax * 0.012, y + 0.01, fmt(v), fontsize=value_size, color=INK, fontweight="bold",
                va="center", ha="left")
    ax.set_xlim(0, xmax)
    ax.set_ylim(-0.6, n - 0.1)
    ax.axis("off")
    return ax
