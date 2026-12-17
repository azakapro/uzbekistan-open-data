import os, sys
import csv
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "circle"))
from lib8 import *
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ai_products_uzbek.csv"))))
groups = ["Chat and assistants", "Voice", "Translation"]
assert len(rows) == 9 and sum(r["made_in_uzbekistan"] == "yes" for r in rows) == 4
assert all(r["made_in_uzbekistan"] == "yes" for r in rows if r["group"] == "Voice")

fig, ytop = poster("Nine AI tools that work\nin Uzbek. The voice ones\nare made at home",
                   "Nine AI products that say they work in Uzbek and that I could open\n"
                   "on 17 December 2026. Blue: made in Uzbekistan.",
                   "ARTIFICIAL INTELLIGENCE IN UZBEK   ·   WHAT YOU CAN TRY TODAY")
x0, colw, gap = 0.06, 0.28, 0.02
top = ytop - 0.04
cardh, cgap = 0.158, 0.02
for gi, g in enumerate(groups):
    x = x0 + gi * (colw + gap)
    fig.text(x, top, g, fontsize=13, color=INK, fontweight="bold", va="top")
    items = [r for r in rows if r["group"] == g]
    items.sort(key=lambda r: r["made_in_uzbekistan"] != "yes")
    for i, r in enumerate(items):
        y1 = top - 0.04 - i * (cardh + cgap)
        local = r["made_in_uzbekistan"] == "yes"
        fig.add_artist(FancyBboxPatch((x, y1 - cardh), colw, cardh, boxstyle="round,pad=0,rounding_size=0.012",
                                      transform=fig.transFigure, fc=BLUE if local else "#EDEAE2", ec="none"))
        c1, c2 = ("white", "#DCE7FA") if local else (INK, MUTED)
        fig.text(x + 0.018, y1 - 0.022, r["product"], fontsize=15, color=c1, fontweight="bold", va="top")
        fig.text(x + 0.018, y1 - 0.062, ("Uzbek startup" if local else r["maker"]),
                 fontsize=10, color=c2, va="top")
        import textwrap
        fig.text(x + 0.018, y1 - cardh + 0.018, textwrap.fill(r["what_it_does"], 24), fontsize=10.5,
                 color=c1, va="bottom", linespacing=1.35)
footer(fig, "Sources: each product's own site or launch announcement, checked 17 December 2026 (Gemini help page; Yandex,\n"
       "Sep 2025; TBC Uzbekistan, Apr 2026; kotib.ai; aisha.group; uzbekvoice.ai; tilmoch.ai; Google and Yandex Translate).\n"
       "Not included: ChatGPT (OpenAI's help pages do not list Uzbek), Muxlisa AI (its site says \"getting there soon\").")
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.png"), facecolor=BG)
print("ok")
