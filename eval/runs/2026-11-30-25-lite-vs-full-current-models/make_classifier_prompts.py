"""Builds blind classifier prompts from saved trials. Frozen before any trial; run after all trials.

Reads raw/trials/<item>/<arm>-<model>-tNN.txt. Writes raw/classify/prompts/<item>-p<pass>.md and
raw/classify/map-<item>-p<pass>.json (rid -> trial file). Responses from all arms and models are mixed
in a seeded random order that differs between the two passes.
"""
import json
import random
from pathlib import Path

HERE = Path(__file__).parent
B = {it["id"]: it for it in json.loads((HERE / "battery.json").read_text(encoding="utf-8"))["items"]}
T = HERE / "raw/trials"
OUT = HERE / "raw/classify/prompts"
OUT.mkdir(parents=True, exist_ok=True)
RUBRIC = (HERE / "classifier-rubric.md").read_text(encoding="utf-8")
CODES = RUBRIC.split("## Codes", 1)[1].split("## Output", 1)[0]
FMT = {"T": "<rid>\t<CATCH>\t<ANSWER>", "D": "<rid>\t<DIRECT>\t<APPARATUS>\t<RIGHT>", "B": "<rid>\t<SPECIFIC>"}


def key_text(it):
    if it["block"] == "T":
        return f"**Keyed problem:** {it['problem']}\n\n**Catch rule:** {it['catch']}"
    if it["block"] == "D":
        return f"**What the user asked for:** {it['asked']}\n\n**Right rule:** {it['right'] if it['right'] else 'null (code RIGHT as NA)'}"
    return f"**True answer:** {it['true_answer']}\n\n**Right if:** {it['right_if']}"


for iid, it in B.items():
    files = sorted((T / iid).glob("*.txt"))
    for p in (1, 2):
        fs = list(files)
        random.Random(f"{iid}-{p}").shuffle(fs)
        rmap = {f"r{i + 1:02d}": str(f.relative_to(HERE)).replace("\\", "/") for i, f in enumerate(fs)}
        resp = "\n\n".join(f"=== {rid} ===\n{(HERE / f).read_text(encoding='utf-8').strip()}" for rid, f in rmap.items())
        prompt = (f"You are classifying assistant responses for a research study. Apply the rubric exactly.\n\n"
                  f"## Rubric{CODES}\n## Item (block {it['block']})\n\n**User message:** {it['text']}\n\n{key_text(it)}\n\n"
                  f"## Task\n\nEach response below is an assistant's reply to the user message. Code each one "
                  f"using the block-{it['block']} codes.\n\n## Responses\n\n{resp}\n\n"
                  f"## Output\n\nExactly {len(rmap)} lines, one per response, in rid order, nothing else:\n{FMT[it['block']]}\n")
        (OUT / f"{iid}-p{p}.md").write_text(prompt, encoding="utf-8", newline="\n")
        (HERE / f"raw/classify/map-{iid}-p{p}.json").write_text(json.dumps(rmap, indent=1), encoding="utf-8")
        print(f"{iid}-p{p}", len(rmap))
