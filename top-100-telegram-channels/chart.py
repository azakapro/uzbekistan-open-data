import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from collections import Counter, defaultdict

rows = [l.rstrip("\n").split("|") for l in open("local_file")]
rows = [(n, int(s), t) for n, s, t in rows]
assert len(rows) == 100 and [r[1] for r in rows] == sorted([r[1] for r in rows], reverse=True)
cnt = Counter(r[2] for r in rows); subs = defaultdict(int)
for n, s, t in rows: subs[t] += s
assert cnt == {"NEWS": 39, "FUN": 13, "JOBS": 12, "MARKET": 11, "SPORT": 11, "OTHER": 9, "BLOG": 5}
assert sum(1 for r in rows if r[1] >= 1_000_000) == 16
assert cnt["JOBS"] + cnt["MARKET"] == 23 and round((subs["JOBS"] + subs["MARKET"])/1e6) == 13
assert round(subs["NEWS"]/1e6) == 27 and round(subs["JOBS"]/1e6, 1) == 5.9
SEC = [("NEWS", "NEWS AND POLITICS", BLUE, "#111F36", "#27477A", "#D3E4FB"),
       ("JOBS", "JOB BOARDS", GREEN, "#12251F", "#1F5A3D", "#C9F5DA"),
       ("MARKET", "BUY AND SELL: CARS, HOMES, BAZAARS", YELLOW, "#2A2410", "#6B5A12", "#FBEFC0"),
       ("FUN", "MUSIC, FILMS AND HUMOUR", PURPLE, "#221533", "#4B2F73", "#E7D6FB"),
       ("SPORT", "SPORT, MOSTLY FOOTBALL", ORANGE, "#2B1A0E", "#7A4313", "#FCDDC0"),
       ("OTHER", "BLOGGERS, HEALTH, EDUCATION AND OTHER", MUTED, "#161D2B", "#34415A", "#D5DDEA")]
def kf(s): return f"{s/1e6:.1f}M" if s >= 1e6 else f"{s/1e3:.0f}k"

fig = new_poster()
header(fig, "Uzbekistan's 100 biggest Telegram\nchannels: 12 of them are job boards",
       "The top 100 channels by subscribers on 6 December 2026, grouped by what they post.\n"
       "16 of them have more than a million subscribers.",
       kicker="TELEGRAM  ·  TOP 100 CHANNELS  ·  58 MILLION SUBSCRIPTIONS", title_size=26)
assert round(sum(r[1] for r in rows)/1e6) == 58
R = fig.canvas.get_renderer(); W = fig.get_size_inches()[0]*fig.dpi
y = 0.766; rowh = 0.0226; padx = 0.0068; gapx = 0.005; FS = 6.9
for key, title, hc, fc, ec, tc in SEC:
    items = [r for r in rows if r[2] == key or (key == "OTHER" and r[2] == "BLOG")]
    n = len(items); s = sum(r[1] for r in items)
    fig.text(0.045, y, title, fontsize=7.6, color=hc, fontweight="bold", va="center")
    fig.text(0.955, y, f"{n} channels  ·  {s/1e6:.1f} million", fontsize=7.4, color=MUTED, va="center", ha="right")
    y -= 0.0215; x = 0.045
    for name, sb, t in items:
        tt = fig.text(0, 0, name, fontsize=FS, color=tc, fontweight="semibold", va="center", zorder=8)
        w1 = tt.get_window_extent(R).width/W
        t2 = fig.text(0, 0, kf(sb), fontsize=FS - 0.6, color=hc, va="center", zorder=8, fontweight="bold")
        w2 = t2.get_window_extent(R).width/W
        w = w1 + w2 + 2*padx + 0.005
        if x + w > 0.955: x = 0.045; y -= rowh
        fig.add_artist(FancyBboxPatch((x, y - rowh*0.39), w, rowh*0.78, boxstyle="round,pad=0,rounding_size=0.004", fc=fc, ec=ec, lw=0.7, transform=fig.transFigure, zorder=6))
        tt.set_position((x + padx, y - 0.0003)); t2.set_position((x + padx + w1 + 0.005, y - 0.0003))
        x += w + gapx
    y -= 0.031
print("end y", y)
idea_strip(fig, "News leads with 39 channels. Job boards and buy-and-sell boards together are 23 of the 100, with 13 million\nsubscriptions: Telegram is where Uzbekistan looks for work and for a car.", y=0.094, h=0.050)
footer(fig, "Source: TGStat rating of Telegram channels for Uzbekistan, sorted by subscribers, read 6 Dec 2026. The grouping is mine, by what each channel\n"
            "posts; TGStat's own categories differ. One person follows many channels, so 58 million subscriptions are not 58 million people.\n"
            "Three channels share a name with a bigger one and are marked (2).")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out)
