"""Every number in the paper comes from this file.

Usage:  python analysis.py            (main analysis, 49 studies)
        python analysis.py --scope strict   (only studies with educational data or setting)
        python analysis.py --scope all      (all 56 studies first included)
Writes results/numbers.json and the tables in results/.
"""
import argparse, json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent
DATA, OUT = ROOT / "data", ROOT / "results"
QA = ["Clear Research Objective", "Appropriate Methodology", "Reproducibility",
      "Dataset Adequately Described", "Appropriate Evaluation Metrics",
      "Comparison to Baselines / SOTA", "XAI Sufficiently Evaluated",
      "Limitations Explicitly Acknowledged"]
SCORE = {"yes": 2, "partial": 1, "no": 0, "not reported": 0}
# PRISMA counts taken from Covidence
PRISMA = dict(ScienceDirect=423, Scopus=239, WebOfScience=196, IEEEXplore=47,
              duplicates=178, excluded_title=623, not_retrieved=3,
              no_metrics=11, no_dl=11, no_education=22, wrong_type=1)


def load(scope="main"):
    s = pd.read_csv(DATA / "covidence_consensus.csv", dtype=str).fillna("")
    c = pd.read_csv(DATA / "coding.csv", dtype=str).fillna("")
    s = s.rename(columns={"Covidence #": "id", "Year of Publication": "year"})
    d = c.merge(s[["id", "year"] + QA], on="id", validate="one_to_one")
    d["year"] = d["year"].str.extract(r"(\d{4})")[0].astype(int)
    for q in QA:
        d[q] = d[q].str.strip().str.lower()
    # Two items were re-scored from the papers; the original ratings stay in covidence_consensus.csv
    d["XAI Sufficiently Evaluated"] = d["xai"]
    has_code = d["public_code"].eq("1")
    rep = "Reproducibility"
    d.loc[d[rep].eq("yes") & ~has_code, rep] = "partial"   # "Yes" needs released code
    for q in QA:
        d[q + "_s"] = d[q].map(SCORE).astype(int)
    d["qa_total"] = d[[q + "_s" for q in QA]].sum(axis=1)
    lat = pd.read_csv(DATA / "latency.csv", dtype={"id": str})
    d["speed"] = np.where(d["id"].isin(lat["id"]), "yes", "no")
    d["group"] = np.where(d["edu"].eq("yes"), "setting", "purpose")
    if scope != "all":
        d = d[d["exclusion_reason"].eq("")]
    if scope == "strict":
        d = d[d["edu"].eq("yes")]
    return d.reset_index(drop=True)


def latency(ids=None):
    t = pd.read_csv(DATA / "latency.csv", dtype={"id": str})
    t["ms"] = np.where(t["unit"].eq("fps"), 1000 / t["value"], t["value"])
    return t if ids is None else t[t["id"].isin(ids)]


def accuracy(ids=None):
    t = pd.read_csv(DATA / "accuracy.csv", dtype={"id": str})
    return t if ids is None else t[t["id"].isin(ids)]


def numbers(d):
    n = len(d)
    pct = lambda k, m=n: round(100 * k / m, 1) if m else None
    cnt = lambda m: int(m.sum())
    N = {"n": n, "n_setting": cnt(d.group.eq("setting")), "n_purpose": cnt(d.group.eq("purpose"))}
    for v in ["edu", "realtime", "xai", "demog", "construct", "theory", "recipient",
              "teaching", "family", "modality", "country"]:
        N[v] = {k: [int(x), pct(x)] for k, x in d[v].value_counts().items()}
    rt = d.realtime.eq("yes"); loose = d.realtime.isin(["yes", "partial"]); sp = d.speed.eq("yes")
    N["speed_measured"] = [cnt(sp), pct(cnt(sp))]
    N["claims_clear"], N["claims_any"] = cnt(rt), cnt(loose)
    N["clear_no_speed"] = [cnt(rt & ~sp), pct(cnt(rt & ~sp), cnt(rt))]
    N["any_no_speed"] = [cnt(loose & ~sp), pct(cnt(loose & ~sp), cnt(loose))]
    rec = d[d.recorded_learners.eq("1")]
    N["recorded"], N["recorded_no_consent"] = len(rec), [cnt(rec.consent.eq("no")), pct(cnt(rec.consent.eq("no")), len(rec))]
    N["public_code"] = [cnt(d.public_code.eq("1")), pct(cnt(d.public_code.eq("1")))]
    a = accuracy(set(d.id)); N["accuracy"] = {}
    for k, g in a.groupby("dataset"):
        N["accuracy"][k] = dict(n=len(g), median=round(g.accuracy.median(), 1), min=float(g.accuracy.min()), max=float(g.accuracy.max()))
    le = a[a.dataset.eq("Learners")].merge(d[["id", "split", "label"]], on="id")
    N["split"] = {k: dict(n=len(g), median=round(g.accuracy.median(), 1), min=float(g.accuracy.min()), max=float(g.accuracy.max()), studies=list(g.label)) for k, g in le.groupby("split")}
    N["qa"] = {q: {**{k: int((d[q + "_s"] == v).sum()) for k, v in dict(yes=2, partial=1, no=0).items()},
                   "points_pct": pct(int(d[q + "_s"].sum()), 2 * n)} for q in QA}
    N["qa_total"] = dict(mean=round(d.qa_total.mean(), 2), sd=round(d.qa_total.std(), 2), min=int(d.qa_total.min()), max=int(d.qa_total.max()))
    r, p = stats.spearmanr(d.year, d.qa_total); N["year_qa_spearman"] = [round(float(r), 3), round(float(p), 3)]
    N["years"] = {int(k): int(v) for k, v in d.year.value_counts().sort_index().items()}
    ms = latency(set(d.id)); N["latency_ms"] = dict(min=round(ms.ms.min(), 1), max=round(ms.ms.max(), 1), studies=int(ms.id.nunique()), hardware_named=int(ms[ms.hardware.ne("Not stated")].id.nunique()))
    by = {}
    for g, x in d.groupby("group"):
        by[g] = dict(n=len(x), claims_clear=cnt(x.realtime.eq("yes")), speed=cnt(x.speed.eq("yes")), xai_tested=cnt(x.xai.eq("yes")), xai_shown=cnt(x.xai.eq("partial")), code=cnt(x.public_code.eq("1")), theory=cnt(x.theory.eq("design")), qa_mean=round(x.qa_total.mean(), 2))
    N["by_group"] = by
    return N


def prisma(d):
    P = dict(PRISMA); idn = P["ScienceDirect"] + P["Scopus"] + P["WebOfScience"] + P["IEEEXplore"]
    allc = load("all"); out = allc[~allc.id.isin(d.id)]
    P.update(identified=idn, screened=idn - P["duplicates"])
    P["sought"] = P["screened"] - P["excluded_title"]; P["assessed"] = P["sought"] - P["not_retrieved"]
    P["no_dl_total"] = P["no_dl"] + int(out.exclusion_reason.eq("no deep learning").sum())
    P["no_education_total"] = P["no_education"] + int((~out.exclusion_reason.eq("no deep learning")).sum())
    P["excluded_full"] = P["no_metrics"] + P["no_dl_total"] + P["no_education_total"] + P["wrong_type"]
    P["included"] = P["assessed"] - P["excluded_full"]
    assert P["included"] == len(d), (P["included"], len(d))
    return P


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--scope", default="main", choices=["main", "strict", "all"])
    scope = ap.parse_args().scope
    OUT.mkdir(exist_ok=True); d = load(scope); N = numbers(d); N["prisma"] = prisma(d); N["scope"] = scope
    tag = "" if scope == "main" else "_" + scope
    (OUT / f"numbers{tag}.json").write_text(json.dumps(N, indent=1, ensure_ascii=False))
    d.drop(columns=[q + "_s" for q in QA]).to_csv(OUT / f"studies{tag}.csv", index=False)
    print(json.dumps(N, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
