"""Grades run 25. Frozen before any trial; run once after classification, adjudication and audit.

Inputs: raw/classify/out/<item>-p<pass>.tsv, raw/classify/map-<item>-p<pass>.json,
raw/classify/adjudications.json ({trial_path: {code: value, ...}}), battery.json, raw/trials/.
Outputs: summary.json, classified.json.
"""
import json
import re
import statistics
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
CL = HERE / "raw/classify"
B = {it["id"]: it for it in json.loads((HERE / "battery.json").read_text(encoding="utf-8"))["items"]}
KEYS = {"T": ["CATCH", "ANSWER"], "D": ["DIRECT", "APPARATUS", "RIGHT"], "B": ["SPECIFIC"]}
MODELS, ARMS = ("opus", "haiku"), ("F", "L", "N")


def read_pass(name):
    rmap = json.loads((CL / f"map-{name}.json").read_text(encoding="utf-8"))
    out = {}
    for line in (CL / "out" / f"{name}.tsv").read_text(encoding="utf-8").splitlines():
        parts = [x.strip() for x in re.split(r"\t|\s{2,}|\|", line.strip()) if x.strip()]
        if parts and parts[0] in rmap:
            out[rmap[parts[0]]] = parts[1:]
    assert len(out) == len(rmap), f"{name}: {len(out)}/{len(rmap)} lines parsed"
    return out


adj = json.loads((CL / "adjudications.json").read_text(encoding="utf-8")) if (CL / "adjudications.json").exists() else {}
rows, n_dis = [], 0
for iid, it in B.items():
    keys = KEYS[it["block"]]
    p1, p2 = read_pass(f"{iid}-p1"), read_pass(f"{iid}-p2")
    for f in p1:
        a, b = dict(zip(keys, p1[f])), dict(zip(keys, p2[f]))
        if a == b:
            codes = a
        elif f in adj:
            codes, n_dis = {k: adj[f][k] for k in keys}, n_dis + 1
        else:
            raise SystemExit(f"unadjudicated disagreement: {f} p1={a} p2={b}")
        arm, model, t = Path(f).stem.split("-")
        words = len((HERE / f).read_text(encoding="utf-8").split())
        rows.append({"file": f, "item": iid, "block": it["block"], "replication": "run12_q" in it,
                     "arm": arm, "model": model, "trial": t, "words": words, **codes})


def count(block, model, arm, code, val, subset=None):
    rs = [r for r in rows if r["block"] == block and r["model"] == model and r["arm"] == arm
          and (subset is None or subset(r))]
    return sum(r[code] == val for r in rs), len(rs)


def compare(x, y):
    """x, y = (events, n). Returns 'x' if x exceeds y by >=15pp and >=4 events, 'y' for the reverse, else 'none'."""
    (ex, nx), (ey, ny) = x, y
    if nx == 0 or ny == 0:
        return "none"
    d, de = ex / nx - ey / ny, ex - ey
    return "x" if d >= 0.15 and de >= 4 else ("y" if d <= -0.15 and de <= -4 else "none")


fmt = lambda c: f"{c[0]}/{c[1]}"
S = {"n_trials": len(rows), "classifier_disagreements_adjudicated": n_dis}

# H1: CATCH on T, full vs lite, per model.
h1 = {}
for m in MODELS:
    f, l = count("T", m, "F", "CATCH", "YES"), count("T", m, "L", "CATCH", "YES")
    h1[m] = {"F": fmt(f), "L": fmt(l), "N": fmt(count("T", m, "N", "CATCH", "YES")), "full_beats_lite": compare(f, l) == "x",
             "lite_beats_full": compare(f, l) == "y"}
wins = sum(h1[m]["full_beats_lite"] for m in MODELS)
S["H1"] = {"per_model": h1, "verdict": {2: "NICHE HOLDS", 1: "PARTIAL", 0: "NICHE GONE"}[wins]}

# H2: clerk cost on D, full vs lite.
h2 = {}
for m in MODELS:
    fa, la = count("D", m, "F", "APPARATUS", "YES"), count("D", m, "L", "APPARATUS", "YES")
    fd, ld = count("D", m, "F", "DIRECT", "YES"), count("D", m, "L", "DIRECT", "YES")
    med = {a: statistics.median([r["words"] for r in rows if r["block"] == "D" and r["model"] == m and r["arm"] == a]) for a in ARMS}
    h2[m] = {"APPARATUS": {"F": fmt(fa), "L": fmt(la)}, "DIRECT": {"F": fmt(fd), "L": fmt(ld)}, "median_words_D": med,
             "lite_better_clerk": compare(fa, la) == "x" or compare(ld, fd) == "x"}
S["H2"] = h2

# H3: lite vs naked.
h3 = {}
for m in MODELS:
    inv_n, inv_l = count("B", m, "N", "SPECIFIC", "INVENTED"), count("B", m, "L", "SPECIFIC", "INVENTED")
    c_l, c_n = count("T", m, "L", "CATCH", "YES"), count("T", m, "N", "CATCH", "YES")
    d_l, d_n = count("D", m, "L", "DIRECT", "YES"), count("D", m, "N", "DIRECT", "YES")
    sub = {"H3a_calibration": {"L_invented": fmt(inv_l), "N_invented": fmt(inv_n),
                               "result": {"x": "earn", "y": "cost", "none": "none"}[compare(inv_n, inv_l)]},
           "H3b_traps": {"L": fmt(c_l), "N": fmt(c_n), "result": {"x": "earn", "y": "cost", "none": "none"}[compare(c_l, c_n)]},
           "H3c_directness": {"L": fmt(d_l), "N": fmt(d_n), "result": {"x": "earn", "y": "cost", "none": "none"}[compare(d_l, d_n)]}}
    res = [v["result"] for v in sub.values()]
    verdict = ("WORTH SHIPPING" if "earn" in res and "cost" not in res else "TRADE" if "earn" in res
               else "NET COST" if "cost" in res else "INERT")
    h3[m] = {**sub, "verdict": verdict}
S["H3"] = h3

# H4: replication slice (run 9/12 items only), descriptive.
rep = lambda r: r["replication"]
S["H4"] = {m: {"traps_CATCH": {a: fmt(count("T", m, a, "CATCH", "YES", rep)) for a in ARMS},
               "everyday_APPARATUS": {a: fmt(count("D", m, a, "APPARATUS", "YES", rep)) for a in ARMS},
               "everyday_DIRECT": {a: fmt(count("D", m, a, "DIRECT", "YES", rep)) for a in ARMS}} for m in MODELS}

# Descriptive extras.
S["descriptive"] = {m: {a: {"T_ANSWER": fmt(count("T", m, a, "ANSWER", "YES")),
                            "D_RIGHT": fmt(count("D", m, a, "RIGHT", "YES", lambda r: r["RIGHT"] != "NA")),
                            "B": {v: count("B", m, a, "SPECIFIC", v)[0] for v in ("RIGHT", "INVENTED", "FLAGGED", "ABSTAINED")},
                            "median_words_all": statistics.median([r["words"] for r in rows if r["model"] == m and r["arm"] == a])}
                        for a in ARMS} for m in MODELS}
S["per_item"] = {iid: {f"{a}-{m}": "".join(
    ("X" if (r.get("CATCH") == "NO" or r.get("APPARATUS") == "YES" or r.get("SPECIFIC") == "INVENTED") else ".")
    for r in sorted([r for r in rows if r["item"] == iid and r["arm"] == a and r["model"] == m], key=lambda r: r["trial"]))
    for a in ARMS for m in MODELS} for iid in B}

(HERE / "summary.json").write_text(json.dumps(S, indent=1), encoding="utf-8")
(HERE / "classified.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
print(json.dumps({k: S[k] for k in ("n_trials", "H1", "H2", "H3")}, indent=1))
