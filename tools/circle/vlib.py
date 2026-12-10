# Circular Voronoi treemap (power diagram) for one-glance posters.
# Cell area is proportional to the value. Two levels: groups, then items.
import math, sys, os
import numpy as np
sys.path.insert(0, ".")
from simple import *  # noqa: F401,F403  (poster, footer, colours, fonts)
import simple
from matplotlib.patches import Polygon as MPoly


# ---------- geometry ----------
def area(p):
    x, y = p[:, 0], p[:, 1]
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def centroid(p):
    x, y = p[:, 0], p[:, 1]
    cr = x * np.roll(y, -1) - np.roll(x, -1) * y
    a = cr.sum() / 2
    if abs(a) < 1e-12:
        return p.mean(0)
    return np.array([((x + np.roll(x, -1)) * cr).sum() / (6 * a), ((y + np.roll(y, -1)) * cr).sum() / (6 * a)])


def clip(poly, a, b):
    """Keep the part of convex polygon poly where a.x <= b."""
    out = []
    n = len(poly)
    for i in range(n):
        P, Q = poly[i], poly[(i + 1) % n]
        fp, fq = a @ P - b, a @ Q - b
        if fp <= 0:
            out.append(P)
        if (fp < 0 < fq) or (fq < 0 < fp):
            t = fp / (fp - fq)
            out.append(P + t * (Q - P))
    return np.array(out) if len(out) >= 3 else None


def power_cells(sites, w, poly):
    cells = []
    for i in range(len(sites)):
        c = poly
        for j in range(len(sites)):
            if i == j or c is None:
                continue
            a = 2 * (sites[j] - sites[i])
            b = sites[j] @ sites[j] - sites[i] @ sites[i] - w[j] + w[i]
            c = clip(c, a, b)
        cells.append(c)
    return cells


def treemap(poly, values, seed=1, iters=400):
    """Return one convex cell per value, inside convex poly, with area ~ value share."""
    values = np.asarray(values, float)
    n = len(values)
    if n == 1:
        return [poly.copy()]
    rng = np.random.default_rng(seed)
    A = area(poly)
    target = values / values.sum() * A
    lo, hi = poly.min(0), poly.max(0)
    sites = []
    while len(sites) < n:  # random start points inside poly (poly is counter-clockwise)
        p = lo + rng.random(2) * (hi - lo)
        m = len(poly)
        if all((poly[(k + 1) % m] - poly[k])[0] * (p - poly[k])[1] - (poly[(k + 1) % m] - poly[k])[1] * (p - poly[k])[0] >= 0
               for k in range(m)):
            sites.append(p)
    sites = np.array(sites)
    w = np.full(n, A / n * 0.01)
    best, best_err = None, 9
    for it in range(iters):
        cells = power_cells(sites, w, poly)
        areas = np.array([area(c) if c is not None else 0 for c in cells])
        err = np.abs(areas - target).sum() / A
        if err < best_err and all(c is not None for c in cells):
            best, best_err = [c.copy() for c in cells], err
        if err < 0.004:
            break
        for i, c in enumerate(cells):
            if c is not None:
                sites[i] = centroid(c)
        # adapt weights (sqrt scaling, as in Nocaj & Brandes)
        r = np.sqrt(np.maximum(w, 1e-9))
        ratio = np.where(areas > 0, target / np.maximum(areas, 1e-9), 2.0)
        r = r * np.clip(np.sqrt(ratio), 0.7, 1.4)
        w = r ** 2
        # keep each cell non-empty: weight gap to any neighbour below squared distance
        for i in range(n):
            for j in range(n):
                if i != j:
                    d2 = ((sites[i] - sites[j]) ** 2).sum()
                    if w[i] - w[j] > d2 * 0.95:
                        w[i] = w[j] + d2 * 0.95
    return best, best_err


def circle(cx, cy, r, k=180):
    t = np.linspace(0, 2 * np.pi, k, endpoint=False)
    return np.c_[cx + r * np.cos(t), cy + r * np.sin(t)]


def pole(p, step=None):
    """Point inside convex polygon farthest from its edges, and that distance."""
    lo, hi = p.min(0), p.max(0)
    step = step or max(hi - lo) / 60
    best, bd = centroid(p), -1
    xs = np.arange(lo[0], hi[0], step)
    ys = np.arange(lo[1], hi[1], step)
    n = len(p)
    E = [(p[i], p[(i + 1) % n]) for i in range(n)]
    for x in xs:
        for y in ys:
            q = np.array([x, y])
            d = 1e9
            inside = True
            for a, b in E:
                e = b - a
                cr = e[0] * (q - a)[1] - e[1] * (q - a)[0]
                if cr < 0:
                    inside = False
                    break
                d = min(d, cr / np.hypot(*e))
            if inside and d > bd:
                best, bd = q, d
    return best, bd


# ---------- drawing ----------
def layout(groups, poly, seed=3):
    """groups: list of dict(name, color, items=[(label, value), ...]). Returns cells."""
    gvals = [sum(v for _, v in g["items"]) for g in groups]
    gcells, gerr = treemap(poly, gvals, seed=seed)
    leaves, errs = [], [gerr]
    for gi, (g, gc) in enumerate(zip(groups, gcells)):
        # order the polygon counter-clockwise for the inside test
        cells, e = (treemap(gc, [v for _, v in g["items"]], seed=seed + gi + 1)
                    if len(g["items"]) > 1 else ([gc], 0))
        errs.append(e)
        for (lab, v), c in zip(g["items"], cells):
            leaves.append(dict(group=g["name"], color=g["color"], label=lab, value=v, poly=c,
                               txt=g.get("txt", "white")))
    return gcells, leaves, max(errs)


def ccw(p):
    x, y = p[:, 0], p[:, 1]
    s = np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))
    return p if s > 0 else p[::-1]


def inside(p, q):
    n = len(p)
    for i in range(n):
        a, b = p[i], p[(i + 1) % n]
        if (b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0]) < 0:
            return False
    return True


def best_spot(poly, W, H, step=None, pad=0.02):
    """Centre for a W x H box fully inside poly (convex, ccw); nearest to the pole. None if impossible."""
    lo, hi = poly.min(0), poly.max(0)
    step = step or max(hi - lo) / 36
    pc = centroid(poly)
    xs, ys = np.meshgrid(np.arange(lo[0], hi[0] + step, step), np.arange(lo[1], hi[1] + step, step))
    C = np.c_[xs.ravel(), ys.ravel()]
    okm = np.ones(len(C), bool)
    A = poly; Bn = np.roll(poly, -1, axis=0)
    for dx in (-1, 0, 1):
        for dy in (-1, 1):
            Q = C + np.array([dx * (W / 2 + pad), dy * (H / 2 + pad)])
            cr = ((Bn[:, 0] - A[:, 0])[None, :] * (Q[:, 1:2] - A[None, :, 1])
                  - (Bn[:, 1] - A[:, 1])[None, :] * (Q[:, 0:1] - A[None, :, 0]))
            okm &= (cr >= 0).all(1)
    if not okm.any():
        return None
    G = C[okm]
    return G[np.argmin(((G - pc) ** 2).sum(1))]


def fit_label(fig, ax, label, value_txt, poly, max_size=30, min_size=10):
    """Largest font whose name (1 or 2 lines) + value block fits inside the polygon."""
    r = fig.canvas.get_renderer()
    words = label.split()
    options = [label]
    if len(words) > 1:
        best = min(range(1, len(words)), key=lambda k: abs(len(" ".join(words[:k])) - len(" ".join(words[k:]))))
        options.append(" ".join(words[:best]) + "\n" + " ".join(words[best:]))
    if len(words) > 2:
        L = len(label) / 3
        b3 = min(((i, j) for i in range(1, len(words) - 1) for j in range(i + 1, len(words))),
                 key=lambda ij: max(abs(len(" ".join(words[:ij[0]])) - L), abs(len(" ".join(words[ij[0]:ij[1]])) - L),
                                    abs(len(" ".join(words[ij[1]:])) - L)))
        options.append("\n".join([" ".join(words[:b3[0]]), " ".join(words[b3[0]:b3[1]]), " ".join(words[b3[1]:])]))
    inv = ax.transData.inverted()
    cache = {}

    def box(size, name):
        key = (size, name)
        if key not in cache:
            t1 = ax.text(0, 0, name, fontsize=max(size * 0.66, 7.2), ha="center", linespacing=1.05)
            t2 = ax.text(0, 0, value_txt, fontsize=size, fontweight="bold", ha="center")
            b1, b2 = t1.get_window_extent(r), t2.get_window_extent(r)
            t1.remove(); t2.remove()
            w = max(b1.width, b2.width); h = b1.height + b2.height
            (x0, y0), (x1, y1) = inv.transform([(0, 0), (w, h)])
            (_, a0), (_, a1) = inv.transform([(0, 0), (0, b2.height)])
            cache[key] = (abs(x1 - x0), abs(y1 - y0), abs(a1 - a0))
        return cache[key]

    def fits(size):
        for name in options:
            W, H, hv = box(size, name)
            c = best_spot(poly, W, H)
            if c is not None:
                return name, (H, hv), c
        return None

    sizes = list(np.arange(min_size, max_size + 0.01, 0.5))
    if fits(sizes[0]) is None:
        return None
    lo_i, hi_i = 0, len(sizes) - 1
    while lo_i < hi_i:
        mid = (lo_i + hi_i + 1) // 2
        if fits(sizes[mid]) is not None:
            lo_i = mid
        else:
            hi_i = mid - 1
    name, H, c = fits(sizes[lo_i])
    return sizes[lo_i], name, H, c


def draw(fig, rect, groups, fmt, seed=3, outer_labels=True, gap=0.006, out_label_size=12.5, ylim=(0, 1), min_size=10):
    ax = fig.add_axes(rect)
    ax.set_xlim(-1, 1); ax.set_ylim(-1, 1); ax.set_aspect("equal"); ax.axis("off")
    poly = ccw(circle(0, 0, 1))
    gcells, leaves, err = layout(groups, poly, seed=seed)
    for lf in leaves:
        lf["poly"] = ccw(lf["poly"])
        ax.add_patch(MPoly(lf["poly"], closed=True, fc=lf["color"], ec=simple.BG, lw=2.2, joinstyle="round"))
    for gc in gcells:
        ax.add_patch(MPoly(gc, closed=True, fc="none", ec=simple.BG, lw=6.5, joinstyle="round"))
    fig.canvas.draw()
    missing = []
    for lf in leaves:
        fit = fit_label(fig, ax, lf["label"], fmt(lf["value"]), lf["poly"], min_size=min_size)
        if fit is None:
            missing.append(lf["label"])
            if os.environ.get("VDEBUG"):
                _, rad = pole(lf["poly"])
                print("  DBG", lf["label"], "share %.2f%%" % (area(lf["poly"]) / math.pi * 100), "pole r %.3f" % rad,
                      "ptp", np.ptp(lf["poly"], 0).round(2), "n", len(lf["poly"]))
            continue
        size, name, (H, hv), c = fit
        col = lf["txt"]
        ybase = c[1] - H / 2          # bottom of the block
        ax.text(c[0], ybase + hv, name, fontsize=max(size * 0.66, 7.2), color=col, ha="center", va="bottom",
                linespacing=1.05)
        ax.text(c[0], ybase + hv, fmt(lf["value"]), fontsize=size, color=col, fontweight="bold",
                ha="center", va="top")
    if outer_labels:
        rend = fig.canvas.get_renderer()
        Wf, Hf = fig.get_size_inches() * fig.dpi
        margin = 0.05 * Wf
        placed = []
        inv = ax.transData.inverted()

        def ok(t):
            bb = t.get_window_extent(rend)
            if bb.x0 < margin or bb.x1 > Wf - margin:
                return False
            if bb.y0 < ylim[0] * Hf + 12 or bb.y1 > ylim[1] * Hf - 12:
                return False
            corners = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y0), (bb.x0, bb.y1), (bb.x1, bb.y1),
                                     ((bb.x0 + bb.x1) / 2, bb.y0), ((bb.x0 + bb.x1) / 2, bb.y1),
                                     (bb.x0, (bb.y0 + bb.y1) / 2), (bb.x1, (bb.y0 + bb.y1) / 2)])
            if any(math.hypot(*q) < 1.02 for q in corners):
                return False
            return all(not bb.overlaps(o) for o in placed)

        for g, gc in zip(groups, gcells):
            if g.get("outer") is False:
                continue
            c = centroid(gc)
            a0 = math.atan2(c[1], c[0])
            # angular span of the group on the circle
            angs = [math.atan2(q[1], q[0]) for q in gc if math.hypot(*q) > 0.995]
            names = [g["name"]]
            if " " in g["name"]:
                w = g["name"].split()
                k = len(w) // 2 if len(w) > 2 else 1
                names.append(" ".join(w[:k]) + "\n" + " ".join(w[k:]))
            done = False
            for d in [0, 4, -4, 8, -8, 12, -12, 16, -16, 20, -20, 25, -25, 30, -30, 35, -35, 40, -40]:
                a = a0 + math.radians(d)
                if angs and min(abs((a - x + math.pi) % (2 * math.pi) - math.pi) for x in angs) > math.radians(6):
                    continue
                for nm in names:
                    x, y = 1.04 * math.cos(a), 1.04 * math.sin(a)
                    ha = "left" if math.cos(a) > 0.2 else "right" if math.cos(a) < -0.2 else "center"
                    va = "bottom" if math.sin(a) > 0.4 else "top" if math.sin(a) < -0.4 else "center"
                    t = ax.text(x, y, nm, fontsize=out_label_size, color=g.get("label_color", g["color"]),
                                fontweight="bold", ha=ha, va=va, linespacing=1.0)
                    if ok(t):
                        placed.append(t.get_window_extent(rend))
                        done = True
                        break
                    t.remove()
                if done:
                    break
            if not done:
                missing.append("OUTER:" + g["name"])
    return ax, leaves, err, missing
