import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import textwrap

IND = {"SaaS": 272, "EdTech": 264, "HealthTech & MedTech": 151, "AI & ML": 146, "E-commerce & Retail Tech": 133,
       "FinTech": 86, "AgriTech": 75, "Travel & Tourism": 66, "Logistics & Supply Chain": 56, "Social Media & Networking": 56,
       "ClimateTech": 50, "Gaming & Entertainment": 48, "PropTech": 47, "HRTech": 43,
       "Cybersecurity & Public Safety": 43, "Marketing & AdTech": 42, "BI & Analytics": 36, "Energy": 33, "LegalTech": 31,
       "AdTech": 28, "GovTech": 20, "WaterTech": 19, "Pharma": 10, "InsurTech": 5}
TOTAL = sum(IND.values())
assert TOTAL == 1760 and len(IND) == 24
STAGE = {"idea": 493, "pre_seed": 866, "seed": 281, "pre_a": 77, "a": 26, "pre_b": 16, "none": 1}
assert sum(STAGE.values()) == 1760 and round((493 + 866)/1760*100) == 77
TASH = 872
assert round(TASH/1760*100) == 50 and f"{TASH/1760*100:.1f}" == "49.5"
order = sorted(IND.items(), key=lambda kv: -kv[1])
assert [k for k, v in order[:5]] == ["SaaS", "EdTech", "HealthTech & MedTech", "AI & ML", "E-commerce & Retail Tech"]
top5 = sum(v for k, v in order[:5]); assert top5 == 966 and round(top5/TOTAL*100) == 55
assert IND["SaaS"] + IND["EdTech"] == 536 and round(536/1760*100) == 30
assert IND["GovTech"] + IND["WaterTech"] + IND["Pharma"] + IND["InsurTech"] == 54
assert IND["Energy"] + IND["WaterTech"] + IND["ClimateTech"] == 102

# --- squarified treemap
def squarify(items, x, y, w, h):
    items = list(items); out = []
    total = sum(v for _, v in items)
    scale = w*h/total
    areas = [(k, v*scale) for k, v in items]
    def worst(row, side):
        s = sum(a for _, a in row)
        return max(max(side*side*a/(s*s), s*s/(side*side*a)) for _, a in row)
    while areas:
        side = min(w, h); row = [areas[0]]; i = 1
        while i < len(areas) and worst(row + [areas[i]], side) <= worst(row, side):
            row.append(areas[i]); i += 1
        s = sum(a for _, a in row); areas = areas[i:]
        if w >= h:   # column on the left
            cw = s/h; yy = y
            for k, a in row:
                out.append((k, x, yy, cw, a/cw)); yy += a/cw
            x += cw; w -= cw
        else:        # row on the top
            rh = s/w; xx = x
            for k, a in row:
                out.append((k, xx, y, a/rh, rh)); xx += a/rh
            y += rh; h -= rh
    return out

fig = new_poster()
header(fig, "What 1,760 startups in Uzbekistan\nare building",
       "Every startup from Uzbekistan in Startup Base, the registry run by IT Park, sorted by the category\n"
       "its founders chose. The bigger the block, the more startups.",
       kicker="1,760 STARTUPS  ·  24 CATEGORIES", title_size=27)
X0, Y0, Wd, Ht = 0.045, 0.165, 0.910, 0.600
rects = squarify(order, 0, 0, Wd*8, Ht*10)      # work in inches so squares are square
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
vmax = order[0][1]
for k, x, y, w, h in rects:
    v = IND[k]
    fx, fw = X0 + x/8, w/8
    fh = h/10; fy = Y0 + Ht - y/10 - fh
    t = (v/vmax)**0.55
    col = hexmix("#16263A", "#22A85A", t)
    g = 0.0022
    ax.add_patch(FancyBboxPatch((fx + g, fy + g*0.8), fw - 2*g, fh - 2*g*0.8, boxstyle="round,pad=0,rounding_size=0.005", fc=col, ec="none"))
    big = v >= 86
    wrapw = max(8, int((fw - 0.02)*8*72/ (7.6 if big else 5.0)))
    name = "\n".join(textwrap.wrap(k, wrapw, break_long_words=False))
    if v >= 28:
        ax.text(fx + 0.010, fy + fh - 0.010, name, fontsize=11.5 if big else 7.6, color=WHITE, fontweight="bold", va="top", linespacing=1.15)
        nl = name.count("\n") + 1
        ax.text(fx + 0.010, fy + fh - 0.010 - nl*(0.0205 if big else 0.0135) - 0.004, f"{v}", fontsize=19 if big else 10.5, color=CREAM, fontweight="bold", va="top")
        if big:
            ax.text(fx + 0.010, fy + 0.010, f"{v/TOTAL*100:.0f}% of all", fontsize=8, color="#D8F5E3", va="bottom")
    else:
        ax.text(fx + fw/2, fy + fh/2, f"{k}\n{v}", fontsize=5.9 if v >= 19 else 5.0, color=WHITE, fontweight="bold", va="center", ha="center", linespacing=1.2)
idea_strip(fig, "Five categories hold 55% of all startups. GovTech, WaterTech, Pharma and InsurTech together: 54 startups.", y=0.094, h=0.046)
footer(fig, "Source: Startup Base (startupbase.uz, IT Park), all 1,760 entries with country Uzbekistan, read 5 Dec 2026. The registry is self-reported: founders add their\n"
            "own projects and choose one category. 77% say they are at the idea or pre-seed stage; half (872) are in Tashkent city.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out)
