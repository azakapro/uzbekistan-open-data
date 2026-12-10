import sys, math, importlib.util; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
def load(p, name):
    s = importlib.util.spec_from_file_location(name, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A = load("local_file", "a"); B = load("local_file", "b")
MAP = {"National Bank (NBU)": "NBU", "Business Development Bank": "BRB", "Invest Finance Bank": "InFinBank", "Madad Invest Bank": "Madad Invest",
       "Orient Finans Bank": "Orient Finans", "Tayanch Bank": "Tayanch", "Asia Alliance Bank": "Asia Alliance", "Ipak Yuli Bank": "Ipak Yuli",
       "KDB Bank Uzbekistan": "KDB Bank", "Ziraat Bank Uzbekistan": "Ziraat Bank"}
assets = {r[0]: r[1] for r in B.STATE + B.OTHER}; state = {r[0] for r in B.STATE}
rows = []
for b, a, ar, an, gr, gn, d in A.APPS:
    k = MAP.get(b, b); rows.append(dict(bank=k, app=a, assets=assets[k], n=an + gn, state=k in state))
assert len(rows) == 34
NT = sum(r["n"] for r in rows); AT = B.TOTAL[0]
assert NT == 2815893
dig = [r for r in rows if r["bank"] in ("TBC Bank", "Anorbank", "Uzum Bank")]
assert round(sum(r["assets"] for r in dig)/AT*100, 1) == 3.4 and round(sum(r["n"] for r in dig)/NT*100) == 57
st = [r for r in rows if r["state"]]; assert len(st) == 9
assert round(sum(r["assets"] for r in st)/AT*100) == 61 and round(sum(r["n"] for r in st)/NT*100) == 17
nbu = [r for r in rows if r["bank"] == "NBU"][0]; tbc = [r for r in rows if r["bank"] == "TBC Bank"][0]
assert round(nbu["assets"]/tbc["assets"]) == 11 and round(tbc["n"]/nbu["n"]) == 10
R = [r for r in rows if r["n"] >= 1000]; assert len(R) == 28

fig = new_poster()
header(fig, "Where the money is and where\nthe users are: 28 banks, one picture",
       "Left to right: the bank's assets. Bottom to top: ratings of its mobile app in both stores, a rough\n"
       "sign of how many people use it. Blue: state-owned banks. Green: the others.",
       kicker="BANK ASSETS, 1 NOV 2026  ·  APP RATINGS, 5 DEC 2026", title_size=26)
ax = fig.add_axes([0.105, 0.200, 0.85, 0.560]); ax.set_facecolor(BG)
ax.set_xscale("log"); ax.set_yscale("log")
OFF = {"Xalq Bank": (0.92, 0.90, "right"), "Asakabank": (0.92, 1.10, "right"), "Kapitalbank": (1.09, 0.93, "left"), "Octobank": (0.92, 0.95, "right"), "InFinBank": (1.09, 1.04, "left")}
for r in R:
    c = "#4C8DF6" if r["state"] else "#34C76F"
    ax.scatter([r["assets"]/1000], [r["n"]], s=95, color=c, edgecolors=BG, linewidths=1.0, zorder=3)
    dx, dy, ha = OFF.get(r["bank"], (1.09, 1.0, "left"))
    ax.text(r["assets"]/1000*dx, r["n"]*dy, r["bank"], fontsize=7.6, color=TEXT, fontweight="semibold", va="center", ha=ha, zorder=4,
            path_effects=[pe.withStroke(linewidth=2, foreground=BG)])
ax.set_xlim(1.4, 260); ax.set_ylim(1000, 1300000)
ax.set_xticks([2, 5, 10, 20, 50, 100, 200]); ax.set_xticklabels(["2", "5", "10", "20", "50", "100", "200"])
ax.set_yticks([1000, 10000, 100000, 1000000]); ax.set_yticklabels(["1k", "10k", "100k", "1M"])
ax.minorticks_off()
ax.tick_params(colors=MUTED, labelsize=7.6, length=0)
for s in ax.spines.values(): s.set_visible(False)
ax.grid(True, color=LINE, lw=0.6)
ax.set_xlabel("Assets, trillion soums  →", color=MUTED, fontsize=8, labelpad=6)
ax.set_ylabel("App ratings  →", color=MUTED, fontsize=8, labelpad=6)
idea_strip(fig, "TBC, Anorbank and Uzum hold 3.4% of bank assets and 57% of all app ratings. The nine state banks hold\n61% of assets and 17% of ratings.", y=0.094, h=0.050)
footer(fig, "Sources: Central Bank of Uzbekistan, major indicators of commercial banks as of 1 Nov 2026 (assets); App Store and Google Play pages of each bank's consumer app,\n"
            "read 5 Dec 2026 (number of ratings, both stores added). Both axes are logarithmic. 6 banks with under 1,000 ratings and 1 bank without an app are not drawn.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out)
