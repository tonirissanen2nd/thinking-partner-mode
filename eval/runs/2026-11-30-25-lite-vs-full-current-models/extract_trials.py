"""Extracts responder outputs verbatim from subagent transcripts. Frozen before any trial.

Usage: python extract_trials.py <manifest.tsv> <subagent_dir> [--write] [--only AGENTID ...]
Manifest rows: agentId \t item \t arm(F|L|N) \t model \t tNN \t pNN
Per trial it checks: exactly one Read, of raw/prompts/<pNN>.md; the text delivered by that Read
(line-number prefixes stripped) equals the frozen prompt file; no other tool calls. The output is
the last SubagentHandback message. With --write, (over)writes raw/trials/<item>/<arm>-<model>-<tNN>.txt.
Also reports whether a [handback-send-enforce] nudge occurred.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
man, sub = Path(sys.argv[1]), Path(sys.argv[2])
write = "--write" in sys.argv
only = sys.argv[sys.argv.index("--only") + 1:] if "--only" in sys.argv else None
pmap = json.loads((HERE / "raw/prompt-map.json").read_text(encoding="utf-8"))
bad = 0
for line in man.read_text().splitlines():
    if not line.strip():
        continue
    aid, item, arm, model, t, p = line.split("\t")
    if only and aid not in only:
        continue
    assert pmap[p] == {"item": item, "arm": arm}, f"manifest/prompt-map mismatch {aid}"
    recs = [json.loads(x) for x in (sub / f"agent-{aid}.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    calls = [b for x in recs if x.get("type") == "assistant" for b in x["message"]["content"]
             if isinstance(b, dict) and b.get("type") == "tool_use"]
    reads = [b for b in calls if b["name"] == "Read"]
    other = [b["name"] for b in calls if b["name"] not in ("Read", "SubagentHandback")]
    hb = [b["input"]["message"] for b in calls if b["name"] == "SubagentHandback"]
    path_ok = len(reads) == 1 and reads[0]["input"].get("file_path", "").replace("\\", "/").lower().endswith(f"/raw/prompts/{p}.md")
    delivered = None
    if path_ok:
        rid = reads[0]["id"]
        for x in recs:
            if x.get("type") == "user" and isinstance(x["message"]["content"], list):
                for b in x["message"]["content"]:
                    if b.get("type") == "tool_result" and b.get("tool_use_id") == rid:
                        c = b["content"]
                        s = c if isinstance(c, str) else "".join(i.get("text", "") for i in c)
                        delivered = "\n".join(re.sub(r"^\s*\d+\t", "", l) for l in s.split("\n"))
    want = (HERE / f"raw/prompts/{p}.md").read_text(encoding="utf-8")
    prompt_ok = delivered is not None and delivered.strip() == want.strip()
    enforced = any(x.get("type") == "user" and isinstance(x["message"]["content"], str)
                   and "handback-send-enforce" in x["message"]["content"] for x in recs)
    out = HERE / f"raw/trials/{item}/{arm}-{model}-{t}.txt"
    text = hb[-1].strip() if hb else ""
    old = out.read_text(encoding="utf-8").strip() if out.exists() else None
    status = "new" if old is None else ("same" if old == text else "DIFF")
    ok = path_ok and prompt_ok and not other and len(hb) >= 1
    bad += not ok
    print(f"{item}/{arm}-{model}-{t}\tprompt_ok={prompt_ok}\tother={other or 0}\thandbacks={len(hb)}\tenforced={int(enforced)}\t{status}")
    if write and ok and status != "same":
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8", newline="\n")
print("problems", bad)
