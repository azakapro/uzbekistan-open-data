import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# Mozilla Common Voice, commonvoice.mozilla.org/api/v1/stats/languages, snapshot of 6 Dec 2026 (451 languages listed, 291 with recordings).
# language: recorded hours, validated hours, rejected hours, people who recorded
L = [("Uyghur", 519, 476, 44, 1880), ("Persian", 444, 373, 19, 4675), ("Russian", 297, 260, 17, 3806), ("Uzbek", 279, 128, 21, 2364),
     ("Turkish", 137, 131, 5.4, 1866), ("Kyrgyz", 50, 40, 8.3, 303), ("Tatar", 39, 38, 0.7, 306), ("Turkmen", 8.2, 3, 0.2, 156),
     ("Kazakh", 4.5, 2.5, 0.4, 211), ("Azerbaijani", 1.7, 0.7, 0.1, 51), ("Tajik", 1, 0.8, 0.1, 11)]
assert [l[1] for l in L] == sorted((l[1] for l in L), reverse=True)
uz = dict((l[0], l) for l in L)["Uzbek"]
WAIT = uz[1] - uz[2] - uz[3]; assert WAIT == 130 and round(uz[2]/uz[1]*100) == 46
RANK_REC, RANK_VOICES, N_LANG = 30, 22, 291
pct = lambda l: round(l[2]/l[1]*100)
assert pct(L[2]) == 88 and pct(L[4]) == 96 and round(uz[1]/L[8][1]) == 62

fig = new_poster()
header(fig, "279 hours of Uzbek speech are open for AI.\nLess than half has been checked",
       "Mozilla Common Voice is the open collection of recorded speech that anyone can use to teach\n"
       "machines a language. Uzbek and the languages around it on 6 December 2026.",
       kicker="COMMON VOICE  ·  OPEN SPEECH DATA  ·  291 LANGUAGES", title_size=24)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
XN, XB0, XB1, XH, XP, XV = 0.060, 0.225, 0.610, 0.700, 0.810, 0.940
WAITC, REJ = YELLOW, "#55627C"
yh = 0.778
for x, t, ha in ((XN, "LANGUAGE", "left"), (XH, "HOURS", "right"), (XP, "CHECKED", "right"), (XV, "VOICES", "right")):
    ax.text(x, yh, t, fontsize=6.8, color=MUTED, fontweight="bold", ha=ha, va="center")
for k, (lab, c) in enumerate((("checked, accepted", GREEN), ("waiting for a check", WAITC), ("rejected", REJ))):
    lx = XB0 + (0, 0.150, 0.300)[k]
    ax.add_patch(FancyBboxPatch((lx, yh - 0.005), 0.014, 0.010, boxstyle="round,pad=0,rounding_size=0.002", fc=c, ec="none"))
    ax.text(lx + 0.019, yh, lab, fontsize=6.4, color=TEXT, va="center")
rh = 0.0410; ytop = 0.744
for i, (name, rec, val, rej, voices) in enumerate(L):
    y = ytop - i*rh; me = name == "Uzbek"
    ax.add_patch(FancyBboxPatch((0.045, y - rh/2 + 0.0025), 0.910, rh - 0.005, boxstyle="round,pad=0,rounding_size=0.005", fc="#12251F" if me else PANEL, ec=GREEN if me else "none", lw=1.1, zorder=0))
    ax.text(XN, y, name, fontsize=10.2, color=CREAM, fontweight="bold", va="center")
    sc = (XB1 - XB0)/L[0][1]; x = XB0
    wait = max(0, rec - val - rej)
    for v, c in ((val, GREEN), (wait, WAITC), (rej, REJ)):
        if v*sc < 0.0008: continue
        ax.add_patch(plt.Rectangle((x, y - 0.007), v*sc, 0.014, fc=c, ec="none", zorder=3)); x += v*sc
    ax.text(XH, y, f"{rec:g}", fontsize=10.4, color=CREAM, fontweight="bold", ha="right", va="center")
    ax.text(XP, y, f"{pct((name, rec, val, rej, voices))}%", fontsize=9.6, color=YELLOW if me else TEXT, fontweight="bold" if me else "normal", ha="right", va="center")
    ax.text(XV, y, f"{voices:,}", fontsize=9.6, color=TEXT, ha="right", va="center")
yend = ytop - (len(L) - 1)*rh - rh/2
facts_row(ax, yend - 0.022, [("30th of 291", "languages by hours of recorded speech.\nBy number of voices Uzbek is 22nd"),
                             ("130 hours", "of Uzbek recordings are waiting for\nsomeone to listen and check them"),
                             ("62 times", "more Uzbek than Kazakh speech:\n279 hours against 4.5")])
idea_strip(fig, "Speech models are trained on checked recordings. Uzbek has almost as many hours as Russian,\nbut 46% of them are checked, against 88% for Russian.", y=0.094, h=0.050)
footer(fig, "Source: Mozilla Common Voice, language statistics (commonvoice.mozilla.org), snapshot of 6 Dec 2026. Hours = recorded speech; checked = share of recorded hours that\n"
            "listeners have accepted; voices = people who recorded. Karakalpak is listed with no recordings yet. Hours are rounded as the site gives them.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out, yend)
