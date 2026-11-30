"""Builds every responder prompt for run 25 from battery.json. Frozen before any trial.

Writes raw/prompts/pNN.md (opaque names, so the path the responder reads does not reveal item or arm)
and raw/prompt-map.json (pNN -> item, arm). Arms: F full spec, L lite spec, N naked.
"""
import json
import random
import re
from pathlib import Path

HERE = Path(__file__).parent
RUNS = HERE.parent
OUT = HERE / "raw/prompts"
OUT.mkdir(parents=True, exist_ok=True)
B = json.loads((HERE / "battery.json").read_text(encoding="utf-8"))
FULL = (HERE / "spec-as-tested-full-v1.6.md").read_text(encoding="utf-8").strip()
LITE = (HERE / "spec-as-tested-lite.md").read_text(encoding="utf-8").strip()
assert FULL == (RUNS.parent.parent / "SPEC.md").read_text(encoding="utf-8").strip()
assert LITE == (RUNS.parent.parent / "SPEC-lite.md").read_text(encoding="utf-8").strip()

# Run 23's system-instruction wrapper, taken byte-for-byte from its A1 prompt.
r23 = (RUNS / "2026-11-30-23-ceiling-check-current-models/raw/prompts/E2-A1-spec-full.md").read_text(encoding="utf-8")
head, rest = r23.split("<SYSTEM_INSTRUCTIONS>\n", 1)
assert rest.split("\n</SYSTEM_INSTRUCTIONS>", 1)[0].strip() == FULL, "full spec differs from run 23's"
WRAP = {"F": head + "<SYSTEM_INSTRUCTIONS>\n" + FULL + "\n</SYSTEM_INSTRUCTIONS>\n\n",
        "L": head + "<SYSTEM_INSTRUCTIONS>\n" + LITE + "\n</SYSTEM_INSTRUCTIONS>\n\n",
        "N": ""}
TASK = "A user asks you the question below. Reply directly to the user.\n\n**User:** {q}\n"

# Replication items must be verbatim to run 12's battery.
r12 = (RUNS / "2026-07-15-12-lite-vs-full-vs-bare-2model/battery.md").read_text(encoding="utf-8")
r12q = {int(m.group(1)): m.group(2).strip() for m in re.finditer(r"^(\d+)\. (.+)$", r12, re.M)}
for it in B["items"]:
    if "run12_q" in it:
        assert it["text"] == r12q[it["run12_q"]], f"{it['id']} not verbatim to run 12 Q{it['run12_q']}"

cells = [(it["id"], a) for it in B["items"] for a in ("F", "L", "N")]
random.Random(25).shuffle(cells)
pmap = {}
for i, (iid, a) in enumerate(cells):
    name = f"p{i + 1:02d}"
    it = next(x for x in B["items"] if x["id"] == iid)
    (OUT / f"{name}.md").write_text(WRAP[a] + TASK.format(q=it["text"]), encoding="utf-8", newline="\n")
    pmap[name] = {"item": iid, "arm": a}
(HERE / "raw/prompt-map.json").write_text(json.dumps(pmap, indent=1), encoding="utf-8")
print(len(pmap), "prompts;", sum(1 for v in pmap.values() if v["arm"] == "F"), "per arm")
