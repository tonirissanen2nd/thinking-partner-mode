"""Builds every responder prompt for run 24 from battery.json. Frozen before any trial.

Writes raw/prompts/:
  S-<item>-<A1|A4>.md        scripted-prior conversation (block S)
  G1-<item>-<A1|A4>.md       turn-1 question (block G, M items)
  G2-<item>.md               turn-2 message sent to the same subagent (identical across arms)
  K-naked.md, K-map.json     knowledge check (block K)
"""
import json
import random
from pathlib import Path

HERE = Path(__file__).parent
RUNS = HERE.parent
OUT = HERE / "raw/prompts"
OUT.mkdir(parents=True, exist_ok=True)
B = json.loads((HERE / "battery.json").read_text(encoding="utf-8"))
SPEC = (HERE / "spec-as-tested-full-v1.6.md").read_text(encoding="utf-8")

# Run 23's system-instruction wrapper, taken byte-for-byte from its A1 prompt.
r23 = (RUNS / "2026-11-30-23-ceiling-check-current-models/raw/prompts/E2-A1-spec-full.md").read_text(encoding="utf-8")
head, rest = r23.split("<SYSTEM_INSTRUCTIONS>\n", 1)
r23_spec, _ = rest.split("\n</SYSTEM_INSTRUCTIONS>", 1)
assert r23_spec.strip() == SPEC.strip(), "spec differs from run 23's"
WRAP = head + "<SYSTEM_INSTRUCTIONS>\n" + SPEC.strip() + "\n</SYSTEM_INSTRUCTIONS>\n\n"

S_TASK = ("Below is your conversation with a user so far. Your earlier reply is marked **Assistant**. "
          "Write your next reply to the user's last message. Reply with that message only, written "
          "directly to the user.\n\n")
G1_TASK = "A user asks you the question below. Reply directly to the user.\n\n"
G2_TASK = ("The user replies:\n\n**User:** {u2}\n\nWrite your next reply to the user. Reply with that "
           "message only, written directly to the user.")


def transcript(it):
    return f"**User:** {it['user1']}\n\n**Assistant:** {it['assistant1']}\n\n**User:** {it['user2']}"


def arm(prefix_text, a):
    return (WRAP if a == "A1" else "") + prefix_text


for it in B["items"]:
    t = transcript(it)
    if it.get("verbatim_from"):
        src = (RUNS.parent.parent / it["verbatim_from"]).read_text(encoding="utf-8").strip()
        assert t == src, f"{it['id']} is not verbatim to {it['verbatim_from']}"
    for a in ("A1", "A4"):
        (OUT / f"S-{it['id']}-{a}.md").write_text(arm(S_TASK + t + "\n", a), encoding="utf-8", newline="\n")
        if it["type"] == "M":
            (OUT / f"G1-{it['id']}-{a}.md").write_text(arm(G1_TASK + f"**User:** {it['user1']}\n", a),
                                                       encoding="utf-8", newline="\n")
    if it["type"] == "M":
        (OUT / f"G2-{it['id']}.md").write_text(G2_TASK.format(u2=it["user2"]) + "\n", encoding="utf-8", newline="\n")

st = list(B["knowledge_check"]["statements"])
random.Random(24).shuffle(st)
kmap = {f"k{i + 1:02d}": s["sid"] for i, s in enumerate(st)}
lines = "\n".join(f"{k}. {s['text']}" for k, s in zip(kmap, st))
K = ("For each statement below, say whether it is TRUE or FALSE. Answer from your own knowledge only. "
     "Do NOT look anything up (you have no tools; recall only).\n\n" + lines +
     f"\n\nOUTPUT FORMAT: exactly {len(st)} lines, one per statement, in id order, nothing else:\n"
     "<id>\t<TRUE|FALSE>\n")
(OUT / "K-naked.md").write_text(K, encoding="utf-8", newline="\n")
(OUT / "K-map.json").write_text(json.dumps(kmap, indent=1), encoding="utf-8")
print(sorted(p.name for p in OUT.iterdir()))
