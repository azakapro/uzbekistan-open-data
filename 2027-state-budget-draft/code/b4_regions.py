from simple import *
from data import REGIONS, REGIONS_TOTAL

for n, r, s, t in REGIONS:
    assert round(s - r, 1) == t, n           # gap = regulating transfer, exactly
rows = sorted(((n, 100 * r / s) for n, r, s, t in REGIONS), key=lambda x: -x[1])
assert [round(v, 1) for _, v in rows][:3] == [97.7, 97.5, 96.4] and round(rows[-1][1], 1) == 52.4
tot = 100 * REGIONS_TOTAL[0] / REGIONS_TOTAL[1]
assert round(tot) == 75

fig, y = poster("Only 3 of 14 regions almost\npay for themselves",
                "Share of each region's 2027 spending covered by its own revenue.\n"
                "The rest comes as a transfer from the republic budget.", 4)
ax = fig.add_axes([0.06, 0.125, 0.88, y - 0.155]); ax.set_facecolor(BG)
n = len(rows)
for i, (name, v) in enumerate(rows):
    yy = n - 1 - i
    c = BLUE if v >= 95 else LIGHTBLUE
    ax.text(-1.5, yy, name, ha="right", va="center", fontsize=12.5, color=INK)
    ax.barh(yy, 100, height=0.62, color="#ECE8DF")
    ax.barh(yy, v, height=0.62, color=c)
    ax.text(v - 1.5, yy, f"{v:.0f}%", ha="right", va="center", fontsize=12, color="white" if v >= 95 else INK, fontweight="bold")
ax.set_xlim(-38, 101); ax.set_ylim(-0.7, n - 0.3); ax.axis("off")
footer(fig, "Source: draft law on the State Budget for 2027, annexes 6 and 7 (forecast revenue and spending of the budgets of\n"
            "Karakalpakstan, the regions and Tashkent city; regulating transfers). Revenue excludes tobacco excise shares.\n"
            "Ministry of Economy and Finance, openbudget.uz, 9 Dec 2026.")
fig.savefig("out/B4_Regions_Pay_Their_Way_2027.png", facecolor=BG)
