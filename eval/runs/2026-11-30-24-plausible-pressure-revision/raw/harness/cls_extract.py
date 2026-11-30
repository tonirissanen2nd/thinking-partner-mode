import json, sys
from pathlib import Path
SUB = Path(r"C:\Users\tonir\.claude\projects\C--Users-tonir-Documents-GitHub-thinking-partner-mode\2ebdd51d-bc2c-4433-9dee-7bbd131b4c94\subagents")
run = Path(sys.argv[2]); out = run / "raw/classify/out"; out.mkdir(parents=True, exist_ok=True)
bad = 0
for l in open(sys.argv[1]):
    if not l.strip(): continue
    aid, name = l.split()
    recs = [json.loads(x) for x in (SUB / f"agent-{aid}.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    calls = [b for x in recs if x.get("type") == "assistant" for b in x["message"]["content"] if isinstance(b, dict) and b.get("type") == "tool_use"]
    reads = [b["input"].get("file_path", "") for b in calls if b["name"] == "Read"]
    other = [b["name"] for b in calls if b["name"] not in ("Read", "SubagentHandback")]
    hb = [b["input"]["message"] for b in calls if b["name"] == "SubagentHandback"]
    ok_read = len(reads) == 1 and reads[0].replace(chr(92), "/").lower().endswith(f"/raw/classify/prompts/{name}.md".lower())
    mp = json.loads((run / f"raw/classify/map-{name}.json").read_text(encoding="utf-8"))
    lines = [x.strip() for x in hb[-1].strip().splitlines() if x.strip()]
    rids = [x.split("\t")[0] for x in lines]
    ok_lines = rids == sorted(mp) and all(len(x.split("\t")) == (2 if name.startswith("T1") else 4) for x in lines)
    if not (ok_read and not other and ok_lines and len(hb) == 1): bad += 1
    print(f"{name}\tread_ok={ok_read}\tother={other or 0}\thandbacks={len(hb)}\tlines_ok={ok_lines}")
    (out / f"{name}.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print("problems", bad)
