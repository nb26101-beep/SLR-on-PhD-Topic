"""Draws Figures 2 to 10 from data/ through analysis.py. Nothing is typed in by hand.
Figure 1 and the graphical abstract are TikZ drawings in ../manuscript/figures; tikz_values.py gives them their numbers.
Usage: python figures.py [--scope main|strict|all]"""
import argparse
from pathlib import Path
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch, Patch
import analysis as A

FIG = A.ROOT / "figures"
INK, GREY, MID, PALE = "#1F2933", "#5F6B76", "#A9B4BE", "#E6EAEE"
YES, PART, RED = "#0B6E69", "#E2A93B", "#B3402E"
SET, PUR = "#0B6E69", "#8A6FB0"
mpl.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Inter", "Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 8, "axes.titlesize": 9, "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    "legend.fontsize": 7.5, "axes.edgecolor": GREY, "axes.linewidth": .7, "text.color": INK,
    "axes.labelcolor": INK, "xtick.color": GREY, "ytick.color": GREY, "xtick.labelcolor": INK, "ytick.labelcolor": INK,
    "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
    "savefig.dpi": 1200, "savefig.bbox": "tight", "savefig.pad_inches": .04, "pdf.fonttype": 42})


def letter(ax, s, dx=-.02, dy=1.03):
    ax.text(dx, dy, s, transform=ax.transAxes, fontsize=10, fontweight="bold", ha="right", va="bottom")


# ---------- Figure 2: PRISMA 2020 flow diagram ----------
def fig_prisma(d):
    """Black-and-white PRISMA 2020 template for new reviews (databases and registers only),
    adapted from Page et al. (2021), BMJ 372:n71, CC BY 4.0. Counts come from analysis.prisma()."""
    P = A.prisma(d); f, ax = plt.subplots(figsize=(6.7, 7.3)); f.subplots_adjust(0, 0, 1, 1)
    ax.set(xlim=(0, 100), ylim=(0, 109)); ax.axis("off"); K = "black"; fs = 8.5
    def box(x, y, w, h, lines):
        ax.add_patch(mpl.patches.Rectangle((x, y), w, h, fc="white", ec=K, lw=.8))
        top = y + h / 2 + (len(lines) - 1) * 1.35
        for i, (t, ind) in enumerate(lines): ax.text(x + 1.6 + ind * 2.4, top - i * 2.7, t, ha="left", va="center", fontsize=fs, color=K)
    def arrow(a, b): ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", color=K, lw=.8, shrinkA=0, shrinkB=0, mutation_scale=9))
    ax.add_patch(mpl.patches.Rectangle((7, 103), 92, 5, fc="white", ec=K, lw=.8))
    ax.text(53, 105.5, "Identification of studies via databases and registers", ha="center", va="center", fontsize=9, fontweight="bold", color=K)
    for y, h, t in [(79, 21, "Identification"), (19, 57, "Screening"), (2, 14, "Included")]:
        ax.add_patch(mpl.patches.Rectangle((0.5, y), 4.6, h, fc="white", ec=K, lw=.8))
        ax.text(2.8, y + h / 2, t, rotation=90, ha="center", va="center", fontsize=9, fontweight="bold", color=K)
    L, R, wl, wr = 7, 55, 40, 44
    box(L, 79, wl, 21, [("Records identified from:", 0), (f"Databases (n = {P['identified']})", 1), (f"ScienceDirect (n = {P['ScienceDirect']})", 2), (f"Scopus (n = {P['Scopus']})", 2), (f"Web of Science (n = {P['WebOfScience']})", 2), (f"IEEE Xplore (n = {P['IEEEXplore']})", 2), ("Registers (n = 0)", 1)])
    box(R, 79, wr, 21, [("Records removed before screening:", 0), (f"Duplicate records removed (n = {P['duplicates']})", 1), ("Records marked as ineligible by", 1), ("automation tools (n = 0)", 1), ("Records removed for other reasons (n = 0)", 1)])
    box(L, 67, wl, 8, [("Records screened", 0), (f"(n = {P['screened']})", 0)]); box(R, 67, wr, 8, [("Records excluded", 0), (f"(n = {P['excluded_title']})", 0)])
    box(L, 52, wl, 8, [("Reports sought for retrieval", 0), (f"(n = {P['sought']})", 0)]); box(R, 52, wr, 8, [("Reports not retrieved", 0), (f"(n = {P['not_retrieved']})", 0)])
    box(L, 37, wl, 8, [("Reports assessed for eligibility", 0), (f"(n = {P['assessed']})", 0)])
    box(R, 24, wr, 21, [(f"Reports excluded (n = {P['excluded_full']}):", 0), (f"No learner or e-learning context (n = {P['no_education_total']})", 1), (f"No deep learning method (n = {P['no_dl_total']})", 1), (f"No performance metric (n = {P['no_metrics']})", 1), (f"Wrong publication type (n = {P['wrong_type']})", 1)])
    n1, n2 = (d.group == "setting").sum(), (d.group == "purpose").sum()
    box(L, 2, wl, 14, [("Studies included in review", 0), (f"(n = {len(d)})", 0), (f"Learner data or setting (n = {n1})", 1), (f"E-learning as purpose only (n = {n2})", 1)])
    m = L + wl / 2
    for p, q in [((m, 79), (m, 75)), ((m, 67), (m, 60)), ((m, 52), (m, 45)), ((m, 37), (m, 16)), ((L + wl, 89.5), (R, 89.5)), ((L + wl, 71), (R, 71)), ((L + wl, 56), (R, 56)), ((L + wl, 41), (R, 41))]: arrow(p, q)
    return f


CRIT = [("Learner data\nor setting", lambda r: {"yes": 2, "mention": 1}.get(r.edu, 0)),
        ("Theory shapes\nthe design", lambda r: {"design": 2, "background": 1}.get(r.theory, 0)),
        ("Learning states\npredicted", lambda r: {"learning": 2, "mapped": 1}.get(r.construct, 0)),
        ("Tested on\ndifferent people", lambda r: {"separate": 2, "na": -1}.get(r.split, 0)),
        ("Speed\nmeasured", lambda r: 2 if r.speed == "yes" else (0 if r.realtime != "no" else -1)),
        ("Explanations\ntested", lambda r: {"yes": 2, "partial": 1}.get(r.xai, 0)),
        ("Groups\ncompared", lambda r: {"yes": 2, "partial": 1}.get(r.demog, 0)),
        ("Consent or\nethics stated", lambda r: {"yes": 2, "no": 0}.get(r.consent, -1)),
        ("Code\npublic", lambda r: 2 if r.public_code == "1" else 0),
        ("Used in\nteaching", lambda r: {"used": 2, "usertest": 1, "claimed": 1}.get(r.teaching, 0))]


def matrix(d): return np.array([[f(r) for _, f in CRIT] for r in d.itertuples()])


# ---------- Figure 6: what the evidence covers ----------
def fig_summary(d):
    M = matrix(d); rows = []
    for j, (nm, _) in enumerate(CRIT):
        v = M[:, j][M[:, j] >= 0]; rows.append((nm.replace("\n", " "), (v == 2).sum(), (v == 1).sum(), (v == 0).sum(), len(v)))
    rows.sort(key=lambda r: r[1] / r[4])
    f, ax = plt.subplots(figsize=(6.6, 3.9)); y = np.arange(len(rows))
    for i, (nm, a, b, c, n) in enumerate(rows):
        left = 0
        for v, col, h in [(a, YES, ""), (b, PART, "////"), (c, PALE, "")]:
            ax.barh(i, 100 * v / n, left=left, color=col, height=.66, hatch=h, edgecolor="white", linewidth=0.6); left += 100 * v / n
        ax.text(101.5, i, f"{a} of {n}", va="center", fontsize=8, color=INK)
    ax.set_yticks(y, [r[0] for r in rows]); ax.set_xlim(0, 100); ax.set_xlabel("Share of studies the question applies to (%)")
    ax.tick_params(axis="y", length=0); ax.spines["left"].set_visible(False); ax.set_ylim(-.6, len(rows) - .4)
    ax.text(101.5, len(rows) - .35, "Shown", fontsize=8, color=GREY, va="bottom")
    ax.legend(handles=[Patch(fc=YES, label="Shown"), Patch(fc=PART, hatch="////", ec="white", label="In part or mentioned"), Patch(fc=PALE, label="Not shown")], loc="lower left", bbox_to_anchor=(0, 1.0), ncols=3, handlelength=1.3, columnspacing=1.6, borderaxespad=.1)
    return f


# ---------- Figure 7: study by study ----------
def fig_matrix(d):
    d = d.assign(tot=(np.clip(matrix(d), 0, 2)).sum(1)); parts = [d[d.group == g].sort_values(["tot", "label"], ascending=[False, True]) for g in ("setting", "purpose")]
    parts = [p for p in parts if len(p)]
    H = .152; f, axs = plt.subplots(len(parts), 1, figsize=(6.9, H * len(d) + 1.5), gridspec_kw=dict(height_ratios=[len(p) for p in parts], hspace=.075), squeeze=False)
    names = dict(setting="Learner data or setting", purpose="E-learning as purpose only")
    for k, (ax, p) in enumerate(zip(axs[:, 0], parts)):
        M = matrix(p); n = len(p)
        for i in range(0, n, 2): ax.axhspan(i - .5, i + .5, color="#F6F8F9", lw=0, zorder=0)
        for v, mk in [(2, dict(marker="o", s=34, c=YES)), (1, dict(marker="o", s=30, facecolors="white", edgecolors=PART, linewidths=1.7)), (0, dict(marker="_", s=26, c=MID, linewidths=1.1))]:
            i, j = np.where(M == v); ax.scatter(j, i, zorder=3, **mk)
        ax.set_yticks(range(n), p.label, fontsize=7); ax.set_ylim(n - .5, -.5); ax.set_xlim(-.6, len(CRIT) - .4); ax.tick_params(length=0)
        ax.spines[["left", "bottom"]].set_visible(False)
        ax.text(len(CRIT) - .3, (n - 1) / 2, f"{names[p.group.iloc[0]]} (n = {n})", rotation=270, ha="left", va="center", fontsize=8, color=GREY)
        if k == 0:
            ax.xaxis.tick_top(); ax.set_xticks(range(len(CRIT)), [c for c, _ in CRIT], fontsize=7, rotation=45, ha="left", linespacing=1.0)
        else: ax.set_xticks([])
    axs[-1, 0].legend(handles=[Line2D([], [], marker="o", ls="", c=YES, ms=6, label="Shown"), Line2D([], [], marker="o", ls="", mfc="white", mec=PART, mew=1.7, ms=5.6, label="In part or mentioned"), Line2D([], [], marker="_", ls="", c=MID, ms=6, label="Not shown"), Line2D([], [], ls="", label="Blank: does not apply")], loc="upper center", bbox_to_anchor=(.42, -.01), ncols=4, columnspacing=1.4, handletextpad=.4)
    return f


# ---------- Figure 8: accuracy ----------
def spread(v, step):
    """Beeswarm offsets: neighbours closer than `step` are pushed sideways."""
    o = np.argsort(v); x = np.zeros(len(v)); placed = []
    for i in o:
        k = 0
        while any(abs(v[i] - pv) < step and abs(k - px) < .5 for pv, px in placed): k = -k if k > 0 else -k + 1
        placed.append((v[i], k)); x[i] = k
    return x


def fig_accuracy(d):
    a = A.accuracy(set(d.id)); f, (ax, bx) = plt.subplots(1, 2, figsize=(7.6, 3.4), sharey=True, gridspec_kw=dict(width_ratios=[1.12, 1], wspace=.1))
    sets = [("CK+", "CK+\n(posed)"), ("RAF-DB", "RAF-DB\n(web)"), ("FER2013", "FER2013\n(web)"), ("Learners", "Learners\n(all)")]
    def strip(axx, x, v, c, mk="o"):
        off = spread(v, 1.7) * .085; axx.scatter(x + off, v, s=22, color=c, marker=mk, edgecolor="white", linewidth=.5, zorder=3)
        axx.plot([x - .32, x + .32], [np.median(v)] * 2, color=INK, lw=1.6, zorder=2, solid_capstyle="round")
    for i, (k, _) in enumerate(sets): strip(ax, i, a[a.dataset == k].accuracy.to_numpy(), GREY if k != "Learners" else YES)
    ax.set_xticks(range(4), [f"{l}\nn = {(a.dataset == k).sum()}" for k, l in sets]); ax.set_ylabel("Reported accuracy (%)"); ax.set_ylim(63, 102.5); ax.set_xlim(-.6, 3.6)
    le = a[a.dataset == "Learners"].merge(d[["id", "split", "label"]], on="id")
    cats = [("overlap", "People not\nseparated", RED, "s"), ("unstated", "Not\nstated", MID, "D"), ("separate", "Different\npeople", YES, "o")]
    for i, (k, _, c, mk) in enumerate(cats): strip(bx, i, le[le.split == k].accuracy.to_numpy(), c if c != MID else "#7B8794", mk)
    bx.set_xticks(range(3), [f"{l}\nn = {(le.split == k).sum()}" for k, l, _, _ in cats]); bx.set_xlim(-.6, 2.75)
    for r in le[le.split == "separate"].itertuples(): bx.annotate(r.label.replace(" et al.,", "").replace(" & Guddeti,", ""), (2, r.accuracy), xytext=(2.0, r.accuracy + (2.6 if r.accuracy > 72 else -3.4)), ha="center", va="center", fontsize=7.5)
    for x in (ax, bx): x.grid(axis="y", color=PALE, lw=.7); x.set_axisbelow(True); x.tick_params(axis="x", length=0)
    ax.set_title("By dataset", loc="left"); bx.set_title("Learner data, by who is in the test set", loc="left"); letter(ax, "a", -.04, 1.015); letter(bx, "b", -.02, 1.015)
    return f


# ---------- Figure 9: real time ----------
def fig_realtime(d):
    f, (ax, bx) = plt.subplots(1, 2, figsize=(7.1, 3.1), gridspec_kw=dict(width_ratios=[1, 1.35], wspace=.62))
    cl = [("yes", "Claimed for\nown system"), ("partial", "Suggested or\nsaid to be suitable"), ("no", "Not claimed")]
    for i, (k, l) in enumerate(cl):
        g = d[d.realtime == k]; s = (g.speed == "yes").sum(); ax.barh(i, s, color=YES, height=.6); ax.barh(i, len(g) - s, left=s, color=PALE, height=.6)
        if s: ax.text(s / 2, i, s, ha="center", va="center", color="white", fontsize=8, fontweight="bold")
        ax.text(s + (len(g) - s) / 2, i, len(g) - s, ha="center", va="center", fontsize=8)
    ax.set_yticks(range(3), [l for _, l in cl]); ax.invert_yaxis(); ax.set_xlabel("Studies"); ax.set_xlim(0, 20); ax.set_xticks(range(0, 21, 5)); ax.tick_params(axis="y", length=0); ax.spines["left"].set_visible(False)
    ax.legend(handles=[Patch(fc=YES, label="Speed measured"), Patch(fc=PALE, label="No speed")], loc="lower left", bbox_to_anchor=(-.02, .98), ncols=2, handlelength=1.2, columnspacing=1.2)
    t = A.latency(set(d.id)).merge(d[["id", "label"]], on="id"); order = t.groupby("label").ms.min().sort_values().index
    st = {"GPU": ("o", YES), "CPU": ("s", "#3B6FB6"), "Jetson Nano": ("^", PART), "Raspberry Pi 4": ("D", RED), "Not stated": ("X", GREY)}
    for i, l in enumerate(order):
        g = t[t.label == l]; bx.plot([g.ms.min(), g.ms.max()], [i, i], color=MID, lw=1.2, zorder=1)
        for r in g.itertuples(): bx.scatter(r.ms, i, marker=st[r.hardware][0], color=st[r.hardware][1], s=36, edgecolor="white", linewidth=.6, zorder=3)
    bx.set_xscale("log"); bx.set_xlim(20, 2000); bx.set_xticks([20, 50, 100, 200, 500, 1000, 2000], ["20", "50", "100", "200", "500", "1000", "2000"]); bx.minorticks_off()
    bx.set_yticks(range(len(order)), order); bx.set_ylim(len(order) - .4, -.6); bx.set_xlabel("Reported time per image or frame (ms, log scale)"); bx.grid(axis="x", color=PALE, lw=.7); bx.set_axisbelow(True); bx.tick_params(axis="y", length=0); bx.spines["left"].set_visible(False)
    bx.legend(handles=[Line2D([], [], marker=m, ls="", c=c, ms=6, mec="white", label=k) for k, (m, c) in st.items()], loc="lower left", bbox_to_anchor=(-.32, .98), ncols=5, handletextpad=.2, columnspacing=.9)
    letter(ax, "a", -.5, 1.0); letter(bx, "b", -.36, 1.0); return f


# ---------- Figure 3: growth, model family and quality ----------
FAM = [("CNN", YES, ""), ("CNN + temporal", "#7DB7B1", "////"), ("Recurrent", PART, "...."), ("Transformer", PUR, "xxxx"), ("MLP", MID, "")]
OTHER = ("Not deep learning", RED, "\\\\")


def fig_growth(d):
    f, (ax, bx) = plt.subplots(1, 2, figsize=(7.2, 3.2), gridspec_kw=dict(wspace=.24)); yrs = np.arange(d.year.min(), d.year.max() + 1); b = np.zeros(len(yrs))
    for k, c, h in FAM + [OTHER] * int((d.family == OTHER[0]).any()):
        v = np.array([((d.year == y) & (d.family == k)).sum() for y in yrs]); ax.bar(yrs, v, bottom=b, color=c, hatch=h, edgecolor="white", linewidth=.6, width=.74, label={"CNN + temporal": "CNN with time layers"}.get(k, k)); b += v
    for y, v in zip(yrs, b): ax.text(y, v + .2, int(v), ha="center", fontsize=8)
    lab = [str(y) if y < 2026 else "2026\n(to Jun)" for y in yrs]
    ax.set_xticks(yrs, lab, fontsize=7); ax.set_ylabel("Studies"); ax.set_ylim(0, 13.5); ax.tick_params(axis="x", length=0); ax.legend(loc="upper left", bbox_to_anchor=(0, 1.03), handlelength=1.4, labelspacing=.3)
    for y, g in d.groupby("year"):
        for v, m in g.qa_total.value_counts().items():
            for j in range(m): bx.scatter(y + (j - (m - 1) / 2) * .19, v, s=15, color=GREY, edgecolor="white", linewidth=.4, zorder=3)
        if len(g) > 1: bx.plot([y - .4, y + .4], [g.qa_total.median()] * 2, color=RED, lw=1.7, zorder=2)
    bx.set_ylim(0, 16.5); bx.set_yticks(range(0, 17, 4)); bx.set_ylabel("Quality score (0 to 16)"); bx.set_xticks(yrs, lab, fontsize=7); bx.grid(axis="y", color=PALE, lw=.7); bx.set_axisbelow(True); bx.tick_params(axis="x", length=0)
    bx.legend(handles=[Line2D([], [], marker="o", ls="", c=GREY, ms=4.5, label="One study"), Line2D([], [], c=RED, lw=1.7, label="Median of the year")], loc="lower left", handlelength=1.3)
    letter(ax, "a", -.06, 1.0); letter(bx, "b", -.06, 1.0); return f


# ---------- Figure 4: map ----------
PLACE = {"Spain": (-3.7, 40.2), "Japan": (138, 36.5), "Iran": (54, 32.5), "India": (79, 22.5), "China": (103, 35.5), "Egypt": (29.5, 26.5), "Canada": (-105, 56), "Vietnam": (107.5, 14.5), "Morocco": (-6.5, 32), "Malaysia": (102.2, 3.8), "Indonesia": (114, -2), "Ukraine": (31.5, 49), "Thailand": (101, 15.8), "Saudi Arabia": (45, 24), "Macau": (113.55, 22.2), "Taiwan": (121, 23.7), "Romania": (25, 45.8), "Hong Kong": (114.17, 22.3), "United Kingdom": (-1.8, 52.8), "United States": (-99, 39.5), "South Africa": (24.5, -29), "Nigeria": (8, 9.5), "Switzerland": (8.2, 46.8)}
SHIFT = {"Macau": (111.5, 9.0), "Hong Kong": (121.5, 13.5), "Vietnam": (107.5, 16), "Thailand": (98.5, 13.5), "Taiwan": (128, 24), "Romania": (24, 41.5), "Ukraine": (33, 49.5)}
MAPNAME = {"Macau": "Macao", "United States": "United States of America"}


def rings():
    """Decode the Natural Earth TopoJSON (public domain, via world-atlas) into lon/lat rings."""
    import json
    T = json.loads((A.DATA / "world_countries_50m.json").read_text()); s, t = T["transform"]["scale"], T["transform"]["translate"]
    arcs = [np.cumsum(np.array(a), axis=0) * s + t for a in T["arcs"]]
    def ring(ix): return np.vstack([(arcs[i] if i >= 0 else arcs[~i][::-1])[(1 if k else 0):] for k, i in enumerate(ix)])
    for g in T["objects"]["countries"]["geometries"]:
        polys = g.get("arcs", []); polys = [polys] if g["type"] == "Polygon" else polys
        out = [ring(p[0]) for p in polys]
        if g["properties"]["name"] == "Russia":            # crosses the 180th meridian
            for r in out: r[:, 0] = np.where(r[:, 0] < -100, r[:, 0] + 360, r[:, 0])
        yield g["properties"]["name"], out


def fig_map(d):
    from matplotlib.collections import PolyCollection
    c = d.country.value_counts(); has = {MAPNAME.get(k, k) for k in c.index}; f, (ax, bx) = plt.subplots(2, 1, figsize=(7.2, 5.6), gridspec_kw=dict(height_ratios=[3.1, 1], hspace=.1))
    on, off = [], []
    for nm, rs in rings(): (on if nm in has else off).extend(r for r in rs if np.ptp(r[:, 0]) < 180)
    ax.add_collection(PolyCollection(off, fc="#EEF1F3", ec="white", lw=.35)); ax.add_collection(PolyCollection(on, fc="#B9D8D5", ec="white", lw=.35))
    ax.set_xlim(-135, 150); ax.set_ylim(-36, 71); ax.set_aspect(1.18); ax.axis("off")
    for k, v in c.items():
        x0, y0 = PLACE[k]; x, y = SHIFT.get(k, (x0, y0))
        if (x, y) != (x0, y0): ax.plot([x0, x], [y0, y], color=INK, lw=.5, zorder=3)
        ax.scatter(x, y, s=62 + 30 * v, color=YES, edgecolor="white", linewidth=.7, zorder=4); ax.text(x, y - .1, v, ha="center", va="center", color="white", fontsize=7.5, fontweight="bold", zorder=5)
    reg = {"South and Southeast Asia": ["India", "Vietnam", "Malaysia", "Indonesia", "Thailand"], "East Asia": ["China", "Japan", "Macau", "Taiwan", "Hong Kong"], "Africa and Middle East": ["Egypt", "Iran", "Morocco", "Saudi Arabia", "South Africa", "Nigeria"], "Europe": ["Spain", "Ukraine", "Romania", "United Kingdom", "Switzerland"], "North America": ["Canada", "United States"], "Latin America, Oceania": []}
    val = [int(c.reindex(v).fillna(0).sum()) for v in reg.values()]; assert sum(val) == len(d)
    y = np.arange(len(reg)); bx.barh(y, val, color=YES, height=.66); bx.set_yticks(y, reg); bx.invert_yaxis(); bx.tick_params(axis="y", length=0); bx.spines["left"].set_visible(False); bx.set_xlabel("Studies, by region of the first author"); bx.set_xlim(0, 26)
    for i, v in enumerate(val): bx.text(v + .3, i, v, va="center", fontsize=8)
    ax.text(0, 1.0, "a", transform=ax.transAxes, fontsize=10, fontweight="bold"); bx.text(-.27, 1.02, "b", transform=bx.transAxes, fontsize=10, fontweight="bold"); bx.set_position([.33, .1, .55, .19]); return f


# ---------- Figure 5: what goes in, what comes out ----------
def fig_flow(d):
    con = {"learning": ("Learning states", YES), "mapped": ("Expressions mapped\nto engagement", PART), "basic": ("Basic expressions", "#7B8794"), "polarity": ("General feeling", PUR)}
    st = [("modality", "Input", [("Face", "Face"), ("Text", "Text"), ("Multimodal", "Several inputs"), ("Physiological", "Body signals"), ("Audio", "Voice")]),
          ("family", "Model", [("CNN", "CNN"), ("CNN + temporal", "CNN with\ntime layers"), ("Recurrent", "Recurrent"), ("Transformer", "Transformer"), ("MLP", "MLP")] + [("Not deep learning", "Not deep learning")] * int((d.family == "Not deep learning").any())),
          ("construct", "Prediction", [(k, v[0]) for k, v in con.items()]),
          ("recipient", "Output goes to", [("teacher", "Teacher"), ("both", "Teacher and\nlearner"), ("learner", "Learner"), ("system", "System"), ("none", "Not stated")])]
    f, ax = plt.subplots(figsize=(7.2, 4.3)); ax.axis("off"); G, W = 2.6, .055; n = len(d); H = n + 4 * G; pos = []
    order = {c: {k: i for i, (k, _) in enumerate(l)} for c, _, l in st}
    for s, (c, t, l) in enumerate(st):
        g = (H - n) / (len(l) - 1); y = H; p = {}
        for k, nm in l:
            v = int((d[c] == k).sum()); p[k] = [y, v]; ax.add_patch(mpl.patches.Rectangle((s - W / 2, y - v), W, v, fc=con[k][1] if c == "construct" else INK, ec="none", zorder=3))
            right = s < 3; ax.text(s + (W / 2 + .025 if s else -W / 2 - .025), y - v / 2, f"{nm} ({v})" if "\n" not in nm else f"{nm} ({v})", ha="left" if s else "right", va="center", fontsize=7.6, linespacing=1.05, zorder=5, bbox=dict(fc="white", ec="none", alpha=.78, pad=.8) if s and s < 3 else None); y -= v + g
        assert sum(v for _, v in p.values()) == n; pos.append(p); ax.text(s, H + 2, t, ha="center", fontsize=8.8, fontweight="bold")
    x = np.linspace(0, 1, 60); e = 3 * x ** 2 - 2 * x ** 3; ck = order["construct"]
    for s in range(3):
        a, b = st[s][0], st[s + 1][0]; cols = list(dict.fromkeys([a, b, "construct"])); g = d.groupby(cols).size().reset_index(name="v")
        L = {}; cur = {k: v[0] for k, v in pos[s].items()}
        for r in sorted(g.to_dict("records"), key=lambda r: (order[a][r[a]], order[b][r[b]], ck[r["construct"]])): key = tuple(r[q] for q in cols); L[key] = cur[r[a]]; cur[r[a]] -= r["v"]
        cur = {k: v[0] for k, v in pos[s + 1].items()}
        for r in sorted(g.to_dict("records"), key=lambda r: (order[b][r[b]], order[a][r[a]], ck[r["construct"]])):
            key = tuple(r[q] for q in cols); y0, y1 = L[key], cur[r[b]]; cur[r[b]] -= r["v"]; up = y0 + (y1 - y0) * e
            ax.fill_between(s + W / 2 + x * (1 - W), up - r["v"], up, color=con[r["construct"]][1], alpha=.42, lw=0, zorder=1)
    ax.set_xlim(-.42, 3.5); ax.set_ylim(-1, H + 5); return f


# ---------- Figure 10: quality appraisal ----------
SHORT = {"Comparison to Baselines / SOTA": "Compared with baselines", "XAI Sufficiently Evaluated": "Explanations evaluated", "Limitations Explicitly Acknowledged": "Limitations acknowledged", "Dataset Adequately Described": "Dataset described", "Appropriate Evaluation Metrics": "Appropriate metrics", "Appropriate Methodology": "Appropriate method", "Clear Research Objective": "Clear objective", "Reproducibility": "Reproducible"}


def fig_quality(d):
    f, (ax, bx) = plt.subplots(1, 2, figsize=(7.2, 3.2), gridspec_kw=dict(width_ratios=[1.3, 1], wspace=.78)); q = sorted(A.QA, key=lambda k: d[k + "_s"].mean())
    def bars(x, i, v, tot):                       # tot=100 keeps counts
        left = 0
        for k, c, h, tc in [(2, YES, "", "white"), (1, PART, "////", INK), (0, PALE, "", INK)]:
            m = int((v == k).sum()); w = 100 * m / tot; x.barh(i, w, left=left, color=c, hatch=h, edgecolor="white", linewidth=.6, height=.68)
            if (w >= 7 if tot != 100 else m >= 3): x.text(left + w / 2, i, m, ha="center", va="center", fontsize=7.5, color=tc, bbox=dict(fc=PART, ec="none", pad=1) if k == 1 else None)
            left += w
    for i, k in enumerate(q): bars(ax, i, d[k + "_s"], len(d))
    ax.set_yticks(range(len(q)), [SHORT[k] for k in q]); ax.set_xlabel(f"Share of {len(d)} studies (%)")
    fam = [k for k, _, _ in FAM + [OTHER] * int((d.family == OTHER[0]).any())][::-1]
    for i, k in enumerate(fam): g = d[d.family == k]; bars(bx, i, g["Reproducibility_s"], 100)
    bx.set_yticks(range(len(fam)), [f"{'CNN with time layers' if k == 'CNN + temporal' else k} (n = {(d.family == k).sum()})" for k in fam]); bx.set_xlabel("Studies, by reproducibility rating")
    ax.set_xlim(0, 100); bx.set_xlim(0, 36)
    for x in (ax, bx): x.tick_params(axis="y", length=0); x.spines["left"].set_visible(False)
    ax.legend(handles=[Patch(fc=YES, label="Yes"), Patch(fc=PART, hatch="////", ec="white", label="Partial"), Patch(fc=PALE, label="No")], loc="lower left", bbox_to_anchor=(0, .98), ncols=3, handlelength=1.3)
    letter(ax, "a", -.5, 1.0); letter(bx, "b", -.72, 1.0); return f


FIGS = {"Figure_2_PRISMA_2020": fig_prisma, "Figure_3_growth_and_quality": fig_growth, "Figure_4_map": fig_map,
        "Figure_5_input_to_output": fig_flow, "Figure_6_evidence_summary": fig_summary, "Figure_7_study_matrix": fig_matrix, "Figure_8_accuracy": fig_accuracy,
        "Figure_9_real_time": fig_realtime, "Figure_10_quality": fig_quality}


def draw(scope="main", save=True):
    d = A.load(scope); out = FIG if scope == "main" else FIG / scope; out.mkdir(parents=True, exist_ok=True); figs = {}
    for k, fn in FIGS.items():
        figs[k] = fn(d)
        if save:
            figs[k].savefig(out / f"{k}.png")               # 1200 dpi raster
            figs[k].savefig(out / f"{k}.pdf")               # vector, sharp at any size
    return figs


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--scope", default="main", choices=["main", "strict", "all"]); s = ap.parse_args().scope
    draw(s); print("saved", len(FIGS), "figures")
