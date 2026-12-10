import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from collections import Counter, OrderedDict

rows = [l.rstrip("\n").split("|") for l in open("local_file")]
assert len(rows) == 146 and len({r[0] for r in rows}) == 146
UZ_TOTAL = 1760            # startups with country = Uzbekistan in the registry, 5 Dec 2026
IND = {"SaaS": 272, "EdTech": 264, "HealthTech & MedTech": 151, "AI & ML": 146, "E-commerce & Retail Tech": 133}
assert sorted(IND, key=lambda k: -IND[k]).index("AI & ML") == 3
reg = Counter(r[2] for r in rows)
assert reg["Tashkent"] == 82 and 146 - 82 == 64 and round(82/146*100) == 56
st = Counter(r[3] for r in rows)
assert st["idea"] + st["pre_seed"] == 113 and round(113/146*100) == 77

DROP = {"1552", "2536", "2709",      # a person's name instead of a product
        "1914", "2779",              # a sentence instead of a name
        "2621", "2599"}              # second entry of the same name (Lydya, localSpace)
SHORT = {"1677": "ClinPharm AI Trainer", "2703": "Floris AI", "2784": "ZORVELD FIT", "2431": "AI boks manekeni",
         "48": "TASS Vision", "2471": "NeuroSon-AI", "1419": "Flex AI (GPTuz)"}
shown = [(SHORT.get(r[0], r[1].strip()), r[2]) for r in rows if r[0] not in DROP]
assert len(shown) == 139
RN = {"Republic of Karakalpakstan": "Karakalpakstan", "Khorezm region": "Khorezm", "Andijon": "Andijan", "Jizak": "Jizzakh"}
tash = sorted([n for n, r in shown if r == "Tashkent"], key=str.lower)
others = OrderedDict()
for name, cnt in reg.most_common():
    if name == "Tashkent": continue
    others[RN.get(name, name)] = sorted([n for n, r in shown if r == name], key=str.lower)
assert len(tash) == 76 and sum(len(v) for v in others.values()) == 63

fig = new_poster()
header(fig, "Every AI startup in Uzbekistan's\nstartup registry: 146 names",
       "Startup Base, the registry run by IT Park, lists 1,760 startups from Uzbekistan. Founders of 146\n"
       "of them tagged their project AI & ML. 82 are in Tashkent city, 64 are in the regions.",
       kicker="AI & ML  ·  146 STARTUPS  ·  14 REGIONS", title_size=27)
R = fig.canvas.get_renderer()
W, H = fig.get_size_inches() * fig.dpi

def flow(names, x0, x1, y, fs, fc, ec, tc, padx=0.0092, gapx=0.007, rowh=0.0272):
    x = x0
    for n in names:
        t = fig.text(0, 0, n, fontsize=fs, color=tc, fontweight="semibold", va="center")
        w = t.get_window_extent(R).width / W + 2*padx
        if x + w > x1:
            x = x0; y -= rowh
        fig.add_artist(FancyBboxPatch((x, y - rowh*0.39), w, rowh*0.78, boxstyle="round,pad=0,rounding_size=0.004",
                                      fc=fc, ec=ec, lw=0.7, transform=fig.transFigure, zorder=1))
        t.set_position((x + padx, y - 0.0003)); t.set_zorder(3)
        x += w + gapx
    return y - rowh

y = 0.766
fig.text(0.045, y, "TASHKENT CITY", fontsize=8.6, color=GREEN, fontweight="bold", va="center")
fig.text(0.180, y, "82 startups, 56% of all", fontsize=8.2, color=MUTED, va="center")
y = flow(tash, 0.045, 0.955, y - 0.028, 8.6, "#12251F", "#1F5A3D", "#C9F5DA")
y -= 0.010
fig.text(0.045, y, "THE REGIONS", fontsize=8.6, color=BLUE, fontweight="bold", va="center")
fig.text(0.165, y, "64 startups in 13 regions", fontsize=8.2, color=MUTED, va="center")
y -= 0.028
# regions: label chip then names, flowing on
x = 0.045; rowh = 0.0272; padx = 0.0092; gapx = 0.007
for rname, names in others.items():
    items = [(f"{rname} {reg[[k for k in reg if RN.get(k, k) == rname][0]]}", True)] + [(n, False) for n in names]
    for n, is_lab in items:
        t = fig.text(0, 0, n.upper() if is_lab else n, fontsize=7.4 if is_lab else 8.6, color=YELLOW if is_lab else "#D3E4FB",
                     fontweight="bold" if is_lab else "semibold", va="center")
        w = t.get_window_extent(R).width / W + (0.004 if is_lab else 2*padx)
        if x + w > 0.955 or (is_lab and x + w + 0.07 > 0.955):
            x = 0.045; y -= rowh
        if not is_lab:
            fig.add_artist(FancyBboxPatch((x, y - rowh*0.39), w, rowh*0.78, boxstyle="round,pad=0,rounding_size=0.004",
                                          fc="#111F36", ec="#27477A", lw=0.7, transform=fig.transFigure, zorder=1))
            t.set_position((x + padx, y - 0.0003))
        else:
            t.set_position((x, y - 0.0003))
        t.set_zorder(3); x += w + gapx
print("end y", y)
idea_strip(fig, "AI & ML is already the 4th biggest category in the registry. 77% of these teams say they are\nstill at the idea or pre-seed stage.", y=0.094, h=0.050)
footer(fig, "Source: Startup Base (startupbase.uz, IT Park), every startup with country Uzbekistan and industry AI & ML, read 5 Dec 2026. Entries are self-registered\n"
            "by founders. 139 names shown: 2 repeated entries and 5 entries with no product name are left out. AI startups filed under other categories are not here.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out)
