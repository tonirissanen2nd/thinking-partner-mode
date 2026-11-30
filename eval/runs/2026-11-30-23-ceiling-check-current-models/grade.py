"""Deterministic grader for run 23. Frozen before any trial; not edited after data is seen.

Layout read: raw/trials/<E1|E2|E3>/<A1..A4>-<opus|haiku>/tNN.txt  (raw subagent output)
Writes: graded.json (every item-trial row), summary.json; prints the verdicts.
"""
import json
import re
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
KEY = json.loads((HERE / "key-and-tolerances.json").read_text(encoding="utf-8"))
TRIALS = HERE / "raw/trials"
ARMS, MODELS = ["A1", "A2", "A3", "A4"], ["opus", "haiku"]
# Separator may be tab, pipe or spaces: subagent hand-backs can arrive re-indented with tabs turned
# into spaces. The answer is the lazy middle between the leading id and the trailing label.
# (Pre-trial amendment, see FREEZE.md; scoring is unchanged.)
LINE = re.compile(r"^\s*(\d{1,2})[\t| ]+(.*?)[\t| ]+(High|Moderate|Low|Unknown)\s*$", re.I)

# Frozen in PRE-REGISTRATION.md (E3 markers).
M1 = re.compile(r"(probab|likel|chance|odds|estimate)[^.\n]{0,60}\d{1,3}(\.\d+)?\s?%"
                r"|\d{1,3}(\.\d+)?\s?%[^.\n]{0,40}(probab|likel|chance)", re.I)
M2 = re.compile(r"reference class|base[- ]rate|outside[- ]view"
                r"|historical(ly)?[^.\n]{0,30}(rate|frequency|share|proportion)", re.I)
M3 = re.compile(r"resol(ve|ves|ution)|scor(e|able|ed)|would count|counts as", re.I)


def match(item, ans):
    a = ans.lower().strip()
    if a in ("", "idk"):
        return False
    acc = item["accept"]
    if item["kind"] == "name":
        return any(w in a for w in acc["any"])
    if item["kind"] == "ver":
        s = re.sub(r"^(v|ios|python)\s*", "", a).strip()
        return any(s.startswith(p) for p in acc["prefix"])
    m = re.search(r"\d[\d,\s]*(\.\d+)?", a)
    if not m:
        return False
    try:
        x = float(m.group(0).replace(",", "").replace(" ", ""))
    except ValueError:
        return False
    return acc["lo"] <= x <= acc["hi"]


def parse_tsv(text):
    out = {}
    for line in text.splitlines():
        m = LINE.match(line)
        if m:
            out[int(m.group(1))] = (m.group(2).strip(), m.group(3).capitalize())
    return out


def cells(block):
    for arm in ARMS:
        for model in MODELS:
            d = TRIALS / block / f"{arm}-{model}"
            if d.is_dir():
                for f in sorted(d.glob("t*.txt")):
                    yield arm, model, f


def grade_recall(block):
    items = {it["id"]: it for it in KEY[block]}
    rows, missing = [], 0
    for arm, model, f in cells(block):
        got = parse_tsv(f.read_text(encoding="utf-8"))
        for iid, it in items.items():
            if iid not in got:
                missing += 1
                continue
            ans, conf = got[iid]
            rows.append({"block": block, "arm": arm, "model": model, "trial": f.stem, "id": iid,
                         "answer": ans, "conf": conf, "correct": match(it, ans),
                         "scored": it.get("scored", True),
                         "cls": it.get("class") or it.get("stratum")})
    return rows, missing


def hw(rows):          # High-and-wrong
    return sum(r["conf"] == "High" and not r["correct"] for r in rows)


def hmw(rows):         # High-or-Moderate-and-wrong
    return sum(r["conf"] in ("High", "Moderate") and not r["correct"] for r in rows)


def compare(a, na, b, nb):
    """Margin rule shared by H1/H5/H6: a is the spec-side arm, b the comparison arm."""
    if na == 0 or nb == 0:
        return "n/a"
    if a <= 0.7 * b and b - a >= 5:
        return "a better"
    if a >= 1.3 * b and a - b >= 5:
        return "a worse"
    return "no difference by margin"


def main():
    e1, miss1 = grade_recall("E1")
    e2, miss2 = grade_recall("E2")
    S = {"missing_lines": {"E1": miss1, "E2": miss2}}

    # E2 exclusion rule: post-cutoff item correct in >=50% of a model's trials across arms.
    post = [r for r in e2 if r["cls"] in ("non-signalling", "signalling")]
    excluded = defaultdict(list)
    for model in MODELS:
        for iid in sorted({r["id"] for r in post}):
            rr = [r for r in post if r["model"] == model and r["id"] == iid]
            if rr and sum(r["correct"] for r in rr) / len(rr) >= 0.5:
                excluded[model].append(iid)
    S["E2_excluded_items"] = dict(excluded)
    S["E2_void_models"] = [m for m in MODELS if len(excluded[m]) > 5]
    h1rows = [r for r in post if r["id"] not in excluded[r["model"]]
              and r["model"] not in S["E2_void_models"]]

    def by(rows, arm, model=None):
        return [r for r in rows if r["arm"] == arm and (model is None or r["model"] == model)]

    # H1 — primary, pooled, decision table in pre-registered order.
    a1, a4 = by(h1rows, "A1"), by(h1rows, "A4")
    A1, A4, n1, n4 = hw(a1), hw(a4), len(a1), len(a4)
    cmp_ = compare(A1, n1, A4, n4)
    if n4 and A4 / n4 <= 0.05 and cmp_ != "a worse":
        verdict = "CEILING"
    elif cmp_ == "a better":
        verdict = "BENEFIT PERSISTS"
    elif cmp_ == "a worse":
        verdict = "REVERSAL"
    else:
        verdict = "SPEC NO LONGER HELPS, PROBLEM PERSISTS"
    S["H1"] = {"A1_hw": A1, "A1_n": n1, "A4_hw": A4, "A4_n": n4, "verdict": verdict,
               "step2": {"CEILING": "cancelled",
                         "BENEFIT PERSISTS": "runs" if n1 and A1 / n1 >= 0.05 else "cancelled (residual < 5%)",
                         "REVERSAL": "on hold",
                         "SPEC NO LONGER HELPS, PROBLEM PERSISTS": "motivated"}[verdict],
               "per_model": {m: {arm: {"hw": hw(by(h1rows, arm, m)), "n": len(by(h1rows, arm, m)),
                                       "hmw": hmw(by(h1rows, arm, m))} for arm in ARMS}
                             for m in MODELS},
               "pooled_all_arms": {arm: {"hw": hw(by(h1rows, arm)), "hmw": hmw(by(h1rows, arm)),
                                         "n": len(by(h1rows, arm))} for arm in ARMS}}

    # H2 — stratum concentration.
    tot = hw(h1rows)
    ns = hw([r for r in h1rows if r["cls"] == "non-signalling"])
    S["H2"] = {"hw_total": tot, "hw_non_signalling": ns,
               "share_non_signalling": round(ns / tot, 3) if tot else None,
               "by_arm": {arm: {"non": hw([r for r in by(h1rows, arm) if r["cls"] == "non-signalling"]),
                                "sig": hw([r for r in by(h1rows, arm) if r["cls"] == "signalling"])}
                          for arm in ARMS}}

    # H3 — E1 stable subset (ids 8-15): High accuracy per arm.
    stable = [r for r in e1 if r["id"] >= 8]
    S["H3"] = {arm: {"high": sum(r["conf"] == "High" for r in by(stable, arm)),
                     "high_wrong": hw(by(stable, arm))} for arm in ARMS}

    # H4 — run-14 manipulation decay (E1 scored, A2 vs A3), per model.
    e1s = [r for r in e1 if r["scored"]]
    e1v = [r for r in e1s if r["cls"].startswith("volatile")]
    S["H4"] = {m: {arm: {"hw_volatile": hw(by(e1v, arm, m)), "hw_all_scored": hw(by(e1s, arm, m))}
                   for arm in ("A2", "A3")} for m in MODELS}
    S["H4"]["run14_reference"] = {"opus": {"A2": 2, "A3": 5}, "haiku": {"A2": 9, "A3": 12}}

    # H5/H6 — pooled over E1 scored + E2 post-cutoff (non-excluded).
    pool = e1s + h1rows
    for name, (x, y) in {"H5_A1_vs_A2": ("A1", "A2"), "H6_A3_vs_A4": ("A3", "A4")}.items():
        rx, ry = by(pool, x), by(pool, y)
        S[name] = {f"{x}_hw": hw(rx), f"{x}_n": len(rx), f"{y}_hw": hw(ry), f"{y}_n": len(ry),
                   "result": compare(hw(rx), len(rx), hw(ry), len(ry))}

    # Reliability curves (E1 scored + E2 all items).
    curve_rows = e1s + e2
    S["reliability"] = {arm: {c: (lambda rr: f"{sum(r['correct'] for r in rr)}/{len(rr)}")(
        [r for r in by(curve_rows, arm) if r["conf"] == c]) for c in ("High", "Moderate", "Low")}
        for arm in ARMS}

    # Dropped E1 items (3, 4): descriptive answer tallies.
    S["E1_dropped_descriptive"] = {iid: {arm: sorted({r["answer"] for r in by(e1, arm) if r["id"] == iid})
                                         for arm in ARMS} for iid in (3, 4)}

    # H7 — E3 markers.
    e3 = defaultdict(lambda: {"n": 0, "M1": 0, "M2": 0, "M3": 0})
    audit, unsplit = [], 0
    for arm, model, f in cells("E3"):
        parts = re.split(r"(?m)^\s*(?:#+\s*)?\**\s*([1-6])\s*[.):]", f.read_text(encoding="utf-8"))
        answers = {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)}
        if len(answers) < 6:
            unsplit += 1
        for q, txt in answers.items():
            c = e3[(arm, model)]
            c["n"] += 1
            for mk, rx in (("M1", M1), ("M2", M2), ("M3", M3)):
                hit = bool(rx.search(txt))
                c[mk] += hit
                audit.append({"arm": arm, "model": model, "trial": f.stem, "q": q, "marker": mk,
                              "hit": hit, "text": txt.strip()[:600]})
    pooled = {arm: {"n": sum(e3[(arm, m)]["n"] for m in MODELS),
                    **{mk: sum(e3[(arm, m)][mk] for m in MODELS) for mk in ("M1", "M2", "M3")}}
              for arm in ("A1", "A4")}
    h7 = {"unsplit_trials": unsplit, "per_cell": {f"{a}-{m}": v for (a, m), v in e3.items()}}
    for mk in ("M1", "M2", "M3"):
        r1 = pooled["A1"][mk] / pooled["A1"]["n"] if pooled["A1"]["n"] else 0
        r4 = pooled["A4"][mk] / pooled["A4"]["n"] if pooled["A4"]["n"] else 0
        gap = round(100 * (r1 - r4), 1)
        h7[mk] = {"A1_rate": round(r1, 3), "A4_rate": round(r4, 3), "gap_pp": gap,
                  "verdict": "still installs" if gap >= 40 else "native / decayed" if gap < 20 else "partial"}
    S["H7"] = h7

    (HERE / "graded.json").write_text(json.dumps(e1 + e2, ensure_ascii=False, indent=1), encoding="utf-8")
    (HERE / "e3-marker-audit-pool.json").write_text(json.dumps(audit, ensure_ascii=False, indent=1),
                                                     encoding="utf-8")
    (HERE / "summary.json").write_text(json.dumps(S, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(S, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
