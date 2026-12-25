import csv, json, math
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
from lib8 import *
from matplotlib.patches import Polygon as MPoly, Circle
from collections import Counter
R = list(csv.DictReader(open("tashkent_nonstop_destinations.csv")))
assert len(R) == 96
abroad = [r for r in R if r["country"] != "Uzbekistan"]
countries = {r["country"] for r in abroad}
assert len(abroad) == 85 and len(countries) == 34
LAT0, LON0 = math.radians(41.26), math.radians(69.28)
RE = 6371.0
def proj(lat, lon):
    p, l = math.radians(lat), math.radians(lon)
    cc = math.sin(LAT0) * math.sin(p) + math.cos(LAT0) * math.cos(p) * math.cos(l - LON0)
    c = math.acos(max(-1, min(1, cc)))
    if c < 1e-9: return 0.0, 0.0, 0.0
    k = c / math.sin(c)
    x = k * math.cos(p) * math.sin(l - LON0)
    y = k * (math.cos(LAT0) * math.sin(p) - math.sin(LAT0) * math.cos(p) * math.cos(l - LON0))
    return x * RE, y * RE, c * RE
nyc = proj(40.64, -73.78)[2]
assert 10050 < nyc < 10250, nyc
RMAX = 10900
G = json.load(open("world_countries.geojson"))
fig, ytop = poster("96 places,\none flight away", "Airports with scheduled nonstop flights from Tashkent, December 2026.\nDistances from Tashkent are true in every direction",
                   "TRAVEL   ·   FLIGHTS")
ax = fig.add_axes([0.04, 0.105, 0.92, ytop - 0.02 - 0.105]); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Circle((0, 0), RMAX, fc="#EEF2F8", ec="none", zorder=0))
names_dest = {"United States": "United States of America"}
for f in G["features"]:
    geom = f["geometry"]; polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    nm = f["properties"]["name"]
    hit = nm in countries or nm in {"United States of America", "S. Korea", "South Korea", "Korea", "Republic of Korea", "United Kingdom", "UAE"} and False
    for poly in polys:
        ring = poly[0]
        pts = []
        for lon, lat in ring:
            x, y, d = proj(lat, lon)
            if d > RMAX:
                s = RMAX / d; x, y = x * s, y * s
            pts.append((x, y))
        if len(pts) > 2:
            ax.add_patch(MPoly(pts, closed=True, fc="#E2DDD2", ec="#FFFFFF", lw=0.35, zorder=1))
for rk in (2500, 5000, 7500, 10000):
    ax.add_patch(Circle((0, 0), rk, fc="none", ec="#B9C3D3", lw=0.8, ls=(0, (3, 3)), zorder=2))
    ax.text(rk * math.cos(math.radians(-118)), rk * math.sin(math.radians(-118)), f"{rk:,} km", fontsize=9.5, color=MUTED, ha="center", va="center",
            bbox=dict(fc="#EEF2F8", ec="none", pad=1), zorder=3)
for r in R:
    x, y, d = proj(float(r["lat"]), float(r["lon"]))
    ax.plot([0, x], [0, y], color=BLUE, lw=0.7, alpha=0.55, zorder=4, solid_capstyle="round")
    ax.scatter([x], [y], s=16, color=BLUE, zorder=5, edgecolor="white", linewidth=0.6)
ax.scatter([0], [0], s=120, color=INK, zorder=6, edgecolor="white", linewidth=1.5)
ax.text(-260, -480, "Tashkent", fontsize=13, fontweight="bold", color=INK, zorder=7, ha="right", bbox=dict(fc=(1, 1, 1, 0.8), ec="none", pad=0.8))
LAB = {"JFK": ("New York", 180, 0, "left"), "LHR": ("London", -180, 150, "right"), "CDG": ("Paris", -180, -120, "right"),
       "NRT": ("Tokyo", 180, -60, "left"), "VVO": ("Vladivostok", -160, 260, "right"), "ICN": ("Seoul", 180, 0, "left"),
       "PVG": ("Shanghai", 180, 0, "left"), "KUL": ("Kuala Lumpur", 200, -1000, "left"), "MLE": ("Malé", -170, -80, "right"),
       "BKK": ("Bangkok", 60, 260, "center"), "PQC": ("Phu Quoc", 180, 0, "left"), "HRI": ("Hambantota", 170, -90, "left"),
       "DXB": ("Dubai", -180, -40, "right"), "IST": ("Istanbul", -180, 0, "right"), "JED": ("Jeddah", -180, 0, "right"),
       "SSH": ("Sharm el-Sheikh", -180, 0, "right"), "DEL": ("Delhi", 170, 0, "left"), "SVO": ("Moscow", -150, 230, "right")}
code = {r["iata"]: r for r in R}
for k, (txt, dx, dy, ha) in LAB.items():
    r = code[k]; x, y, d = proj(float(r["lat"]), float(r["lon"]))
    ax.text(x + dx, y + dy, txt, fontsize=11.5, color=INK, ha=ha, va="center", zorder=7, bbox=dict(fc=(1, 1, 1, 0.75), ec="none", pad=0.6))
lim = RMAX * 1.01; ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim)
footer(fig, f"85 airports in 34 countries abroad plus 11 in Uzbekistan, including seasonal routes; Moscow has 4 airports, London and Beijing 2.\n"
       "Source: FlightConnections, schedule for Tashkent (TAS) read 25 Dec 2026. Map: azimuthal equidistant around Tashkent; Natural Earth borders.")
fig.savefig("image.png", facecolor=BG)
print(Counter(r["country"] for r in R).most_common(4), round(nyc))
