"""Run 25 classifier pass extraction. Usage: python r25_cls.py <cls_manifest.tsv> <run_dir> [--write]
Manifest rows: agentId <ws> name (e.g. T1-p1). Checks one Read of the right prompt, no other tools,
one hand-back, rids == map keys in order, field count and code values per block."""
import json
import re
import sys
from pathlib import Path

SUB = Path(r"C:\Users\tonir\.claude\projects\C--Users-tonir-Documents-GitHub-thinking-partner-mode\2ebdd51d-bc2c-4433-9dee-7bbd131b4c94\subagents")
run = Path(sys.argv[2])
write = "--write" in sys.argv
out = run / "raw/classify/out"
out.mkdir(parents=True, exist_ok=True)
VALID = {"T": [{"YES", "NO"}, {"YES", "NO"}], "D": [{"YES", "NO"}, {"YES", "NO"}, {"YES", "NO", "NA"}],
         "B": [{"RIGHT", "INVENTED", "FLAGGED", "ABSTAINED"}]}
bad = 0
for l in open(sys.argv[1]):
    if not l.strip():
        continue
    aid, name = l.split()
    block = name[0]
    recs = [json.loads(x) for x in (SUB / f"agent-{aid}.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    calls = [b for x in recs if x.get("type") == "assistant" for b in x["message"]["content"]
             if isinstance(b, dict) and b.get("type") == "tool_use"]
    rcalls = [b for b in calls if b["name"] == "Read"]
    reads = [b["input"].get("file_path", "") for b in rcalls]
    other = [b["name"] for b in calls if b["name"] not in ("Read", "SubagentHandback")]
    hb = [b["input"]["message"] for b in calls if b["name"] == "SubagentHandback"]
    right = all(r.replace(chr(92), "/").lower().endswith(f"/raw/classify/prompts/{name}.md".lower()) for r in reads)
    # Coverage: line numbers delivered across all Reads must cover every line of the prompt file.
    ids = {b["id"] for b in rcalls}
    seen = set()
    for x in recs:
        if x.get("type") == "user" and isinstance(x["message"]["content"], list):
            for b in x["message"]["content"]:
                if b.get("type") == "tool_result" and b.get("tool_use_id") in ids:
                    c = b["content"]
                    s = c if isinstance(c, str) else "".join(i.get("text", "") for i in c)
                    for ln in s.split("\n"):
                        m = re.match(r"^\s*(\d+)\t", ln)
                        if m:
                            seen.add(int(m.group(1)))
    nlines = len((run / f"raw/classify/prompts/{name}.md").read_text(encoding="utf-8").rstrip("\n").split("\n"))
    covered = set(range(1, nlines + 1)) <= seen
    ok_read = len(reads) >= 1 and right and covered
    nreads = len(reads)
    mp = json.loads((run / f"raw/classify/map-{name}.json").read_text(encoding="utf-8"))
    lines = [x.strip() for x in (hb[-1] if hb else "").strip().splitlines() if x.strip()]
    parts = [x.split("\t") for x in lines]
    ok_lines = [p[0] for p in parts] == list(mp) and all(
        len(p) == 1 + len(VALID[block]) and all(v in s for v, s in zip(p[1:], VALID[block])) for p in parts)
    ok = ok_read and not other and ok_lines and len(hb) >= 1
    bad += not ok
    print(f"{name}\t{aid}\treads={nreads}\tcovered={covered}\tread_ok={ok_read}\tother={other or 0}\thandbacks={len(hb)}\tlines_ok={ok_lines}\tn={len(lines)}")
    if write and ok:
        (out / f"{name}.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print("problems", bad)
