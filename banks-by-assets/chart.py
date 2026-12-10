import sys; sys.path.insert(0, "."); sys.path.insert(0, ".")
from poster import *
from data import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from p135_squarify import squarify

A, L, C, D = TOTAL
assert len(STATE) == 9 and len(OTHER) == 26
for i in range(4):
    assert abs(sum(r[i+1] for r in STATE) - STATE_TOTAL[i]) < 0.01 and abs(sum(r[i+1] for r in OTHER) - OTHER_TOTAL[i]) < 0.01
    assert abs(STATE_TOTAL[i] + OTHER_TOTAL[i] - TOTAL[i]) < 0.01
assert round(A/1000) == 1071
assert round(STATE_TOTAL[0]/A*100) == 61 and round(STATE_TOTAL[1]/L*100) == 65 and round(STATE_TOTAL[3]/D*100) == 50
assert f"{OTHER_TOTAL[3]/D*100:.1f}" == "50.3"
top3 = sum(r[1] for r in STATE[:3]); assert round(top3/A*100) == 36
dep = sorted(STATE + OTHER, key=lambda r: -r[4]); assert [r[0] for r in dep[:2]] == ["NBU", "Kapitalbank"]
assert f"{dep[1][4]/D*100:.1f}" == "10.4" and f"{dict((r[0], r[1]) for r in OTHER)['Kapitalbank']/A*100:.1f}" == "6.5"
small = [r for r in OTHER if r[1] < 6000]; assert len(small) == 9
small_sum = sum(r[1] for r in small); assert f"{small_sum/1000:.1f}" == "21.5"
oth = sorted([(r[0], r[1]) for r in OTHER if r[1] >= 6000], key=lambda kv: -kv[1]) + [("9 smaller banks", small_sum)]
sta = sorted([(r[0], r[1]) for r in STATE], key=lambda kv: -kv[1])

fig = new_poster()
header(fig, "Who holds the money in Uzbekistan's\n35 banks",
       "Every bank sized by its assets, trillion soums, on 1 November 2026. All banks together: 1,071 trillion.\n"
       "Blue: the 9 banks with state ownership. Green: the other 26.",
       kicker="35 BANKS  ·  1,071 TRILLION SOUMS OF ASSETS", title_size=27)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
X0, Y0, Wd, Ht = 0.045, 0.165, 0.910, 0.575
ws = Wd*STATE_TOTAL[0]/A - 0.004
def draw(items, x0, w, c_lo, c_hi, vmax):
    for k, x, y, tw, th in squarify(items, 0, 0, w*8, Ht*10):
        v = dict(items)[k]
        fx, fw, fh = x0 + x/8, tw/8, th/10; fy = Y0 + Ht - y/10 - fh
        g = 0.002
        ax.add_patch(FancyBboxPatch((fx + g, fy + g*0.8), fw - 2*g, fh - 2*g*0.8, boxstyle="round,pad=0,rounding_size=0.005",
                                    fc=hexmix(c_lo, c_hi, (v/vmax)**0.6), ec="none"))
        wi, hi_ = fw*8, fh*10                    # inches
        if v >= 36000:
            ax.text(fx + 0.010, fy + fh - 0.010, k, fontsize=11.5 if v > 55000 else 9.4, color=WHITE, fontweight="bold", va="top")
            ax.text(fx + 0.010, fy + fh - (0.034 if v > 55000 else 0.029), f"{v/1000:.0f}", fontsize=22 if v > 55000 else 15, color=CREAM, fontweight="bold", va="top")
            ax.text(fx + 0.010, fy + 0.009, f"{v/A*100:.1f}%", fontsize=8, color="#E4ECF8", va="bottom")
        else:
            fs = 7.4 if v >= 12000 else 6.0
            name = "9 smaller\nbanks" if k.startswith("9 ") else (k if wi > len(k)*fs*0.0092 else k.replace(" ", "\n", 1))
            ax.text(fx + fw/2, fy + fh/2, f"{name}\n{v/1000:.0f}" if v >= 9000 else f"{name}\n{v/1000:.1f}", fontsize=fs, color=WHITE, fontweight="bold", va="center", ha="center", linespacing=1.2)
draw(sta, X0, ws, "#1B3358", "#2F6FDB", sta[0][1])
draw(oth, X0 + ws + 0.008, Wd - ws - 0.008, "#14382B", "#22A85A", sta[0][1]*0.62)
fig.text(X0 + 0.002, Y0 + Ht + 0.012, "9 STATE-OWNED BANKS  ·  61% OF ASSETS", fontsize=7.6, color=BLUE, fontweight="bold")
fig.text(X0 + ws + 0.010, Y0 + Ht + 0.012, "26 OTHER BANKS  ·  39%", fontsize=7.6, color=GREEN, fontweight="bold")
idea_strip(fig, "State banks hold 61% of assets and 65% of loans, but only half of deposits. Kapitalbank alone holds\n10.4% of all deposits, second only to NBU.", y=0.094, h=0.050)
footer(fig, "Source: Central Bank of Uzbekistan, Information on major indicators of commercial banks as of November 1, 2026 (published 26 Nov 2026). Grouping into banks with state\n"
            "ownership and other banks is the Central Bank's. 9 smaller banks: Universalbank, Uzum, Ziraat, AVO, Open, Poytaxt, Madad Invest, Saderat, Tayanch (21.5 trillion together).")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out)
