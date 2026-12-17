import os, sys
import csv
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "circle"))
from lib8 import *
from decimal import Decimal, ROUND_HALF_UP
hu = lambda x: str(Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))

rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "taxi_delivery_apps_appstore_uz.csv"))))
taxi = [(r["app"], int(r["ratings_uz"]), float(r["average_rating_uz"])) for r in rows if r["group"] == "taxi"]
deliv = [(r["app"], int(r["ratings_uz"]), float(r["average_rating_uz"])) for r in rows if r["group"] == "delivery"]
ratio = taxi[0][1] / taxi[1][1]
assert round(ratio) == 12

fig, ytop = poster("Taxi apps have one giant.\nIn food delivery, three are close",
                   "Ratings left in Uzbekistan's App Store since each app was launched, read 16 December 2026.\n"
                   "The average score is after each number. Each panel has its own scale.",
                   "TAXI AND DELIVERY APPS IN UZBEKISTAN   ·   APP STORE RATINGS")


def panel(top, bottom, title, items):
    fig.text(0.06, top, title, fontsize=13, color=BLUE, fontweight="bold", va="top")
    cols = [BLUE if (i == 0) else LIGHTBLUE for i in range(len(items))]
    hbars(fig, [0.06, bottom, 0.76, top - 0.035 - bottom], [(n, v) for n, v, _ in items],
          lambda v: f"{v:,}", cols, label_size=12, value_size=12)
    ax = fig.axes[-1]
    fig.canvas.draw(); rr = fig.canvas.get_renderer()
    inv = ax.transData.inverted()
    for t in [t for t in ax.texts if t.get_fontweight() == "bold"]:
        e = t.get_window_extent(rr)
        x1 = inv.transform((e.x1 + 10, 0))[0]
        name = [n for n, v, s in items if f"{v:,}" == t.get_text()][0]
        s = [s for n, v, s in items if n == name][0]
        ax.text(x1, t.get_position()[1], f"·  {hu(s)}", fontsize=12, color=MUTED, va="center")


panel(ytop - 0.03, 0.315, "Taxi", taxi)
panel(0.285, 0.12, "Food and grocery delivery", deliv)
footer(fig, "Source: Apple App Store, Uzbekistan storefront (iTunes lookup API), 16 December 2026. Ratings are a sign of use,\n"
       "not a count of users, and iPhone owners only. Apps with fewer than 2,500 ratings are not shown.")
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.png"), facecolor=BG)

assert hu(4.625) == "4.63"
