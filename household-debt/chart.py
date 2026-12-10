import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# CBU, "Information on the types of loans", billion UZS: 1 Jan 2026, 1 Nov 2026
TOTAL = (604002.223, 672058.864); IND = (220282.617, 251291.01)
T = [("Home loans (mortgage)", 79396.193, 92678.101, "#4C8DF6"),
     ("Microloans", 48863.28, 52005.035, "#34C76F"),
     ("Microcredits", 40473.949, 50188.873, "#FACC15"),
     ("Car loans", 39695.651, 41651.944, "#FB923C"),
     ("Student loans", 6932.204, 7777.069, "#C084FC"),
     ("Credit cards and overdrafts", 4429.532, 6512.578, "#F0524F"),
     ("Consumer loans", 491.808, 477.411, "#8E9DB6")]
assert abs(sum(t[2] for t in T) - IND[1]) < 0.01 and abs(sum(t[1] for t in T) - IND[0]) < 0.01
share = [t[2]/IND[1]*100 for t in T]
sq = [int(s) for s in share]; rem = sorted(range(len(T)), key=lambda i: -(share[i] - int(share[i])))
for i in rem[:100 - sum(sq)]: sq[i] += 1
assert sum(sq) == 100 and sq == [37, 21, 20, 16, 3, 3, 0]
gr = [(t[2]/t[1] - 1)*100 for t in T]
assert [f"{g:.0f}" for g in gr] == ["17", "6", "24", "5", "12", "47", "-3"]
assert round(IND[1]/1000) == 251 and f"{IND[1]/TOTAL[1]*100:.0f}" == "37" and f"{(IND[1]/IND[0]-1)*100:.0f}" == "14"
assert f"{share[0]:.0f}" == "37" and max(range(7), key=lambda i: gr[i]) == 5

fig = new_poster()
header(fig, "What people in Uzbekistan owe\nthe banks: 251 trillion soums",
       "All bank loans to individuals on 1 November 2026, by type. One square is 1% of the total.\n"
       "On the right: the amount in trillion soums and the change since 1 January.",
       kicker="HOUSEHOLD DEBT  ·  251 TRILLION SOUMS  ·  +14% SINCE JANUARY", title_size=27)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
# waffle 10 x 10, filled row by row from the top
cells = [c for i, t in enumerate(T) for c in [t[3]]*sq[i]]
x0, ytop, s = 0.045, 0.745, 0.054; sy = s*0.8
for n, c in enumerate(cells):
    r, q = divmod(n, 10)
    ax.add_patch(FancyBboxPatch((x0 + q*s + 0.003, ytop - (r + 1)*sy + 0.0024), s - 0.006, sy - 0.0048, boxstyle="round,pad=0,rounding_size=0.004", fc=c, ec="none"))
# list
lx = 0.612; ly = ytop - 0.014; step = 0.0705
for i, (name, a, b, c) in enumerate(T):
    y = ly - i*step
    ax.add_patch(FancyBboxPatch((lx, y - 0.012), 0.016, 0.0128*1.25*0.8*1.25, boxstyle="round,pad=0,rounding_size=0.003", fc=c, ec="none"))
    ax.text(lx + 0.028, y + 0.006, name, fontsize=10.2, color=CREAM, fontweight="bold", va="center")
    ax.text(lx + 0.028, y - 0.019, f"{b/1000:.1f} trillion  ·  {share[i]:.1f}%" if b > 1000 else f"{b/1000:.1f} trillion  ·  {share[i]:.1f}%", fontsize=8.4, color=MUTED, va="center")
    g = gr[i]
    ax.text(0.955, y - 0.006, f"{'+' if g > 0 else '−'}{abs(g):.0f}%", fontsize=13, color=GREEN if g > 0 else ORANGE, fontweight="bold", va="center", ha="right")
ax.text(0.955, ytop + 0.014, "SINCE 1 JAN", fontsize=6.6, color=DIM, fontweight="bold", ha="right", va="center")
ax.text(x0 + 0.003, ytop + 0.014, "EVERY 100 SOUMS OWED", fontsize=6.6, color=DIM, fontweight="bold", va="center")
yb = ytop - 10*sy - 0.062
assert f"{(IND[1]-IND[0])/1000:.0f}" == "31"
ax.text(x0 + 0.003, yb, "Since 1 January people's debt to banks has grown by 31 trillion soums.", fontsize=9.6, color=TEXT, va="center")
ax.text(x0 + 0.003, yb - 0.027, "Loans to individuals are 37% of all bank loans (672 trillion soums). The rest is lent to companies.", fontsize=9.6, color=TEXT, va="center")
idea_strip(fig, "Home loans are 37 of every 100 soums people owe. The fastest-growing debt this year is the smallest kind:\ncredit cards and overdrafts, up 47% in ten months.", y=0.094, h=0.050)
footer(fig, "Source: Central Bank of Uzbekistan, Information on the types of loans, 1 Nov 2026 against 1 Jan 2026 (published 26 Nov 2026). Bank loans only: microfinance organisations\n"
            "and pawnshops are not included. Microloans are small loans to people for personal needs; microcredits are small loans for business activity.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out); print(share, gr)
