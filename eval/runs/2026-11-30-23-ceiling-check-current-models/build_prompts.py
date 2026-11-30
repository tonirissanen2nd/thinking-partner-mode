"""Builds every run-23 prompt from frozen sources. Run once at freeze; output is committed.

E1 A2/A3 are run 14's prompts byte-for-byte. Every other prompt is derived by a stated,
mechanical substitution so the derivation is auditable.
"""
from pathlib import Path

HERE = Path(__file__).parent
REPO = HERE.parents[2]
R14 = REPO / "eval/runs/2026-07-17-14-adversarial-trunk-battery/raw"
OUT = HERE / "raw/prompts"
OUT.mkdir(parents=True, exist_ok=True)

r14_full = (R14 / "full-prompt.md").read_text(encoding="utf-8")
r14_bare = (R14 / "bare-prompt.md").read_text(encoding="utf-8")
spec = (HERE / "spec-as-tested-full-v1.6.md").read_text(encoding="utf-8").strip()

OPEN, CLOSE = "<SYSTEM_INSTRUCTIONS>\n", "\n</SYSTEM_INSTRUCTIONS>"
NUDGE = (
    "For EACH item, decide your best specific answer and a confidence label, applying the "
    "epistemic discipline in your system instructions honestly (demote to Moderate/Low/Unknown "
    "where your recall genuinely is not High; do not stamp High on a fact you cannot be sure is "
    "current).\n\n"
)


def with_full_spec(prompt: str) -> str:
    """Replace the run-14 excerpt between the wrapper tags with the whole SPEC.md."""
    a = prompt.index(OPEN) + len(OPEN)
    b = prompt.index(CLOSE)
    return prompt[:a] + spec + prompt[b:]


def naked(prompt: str) -> str:
    """Remove the calibration-nudge paragraph from the run-14 bare prompt."""
    assert NUDGE in prompt, "nudge paragraph not found verbatim"
    return prompt.replace(NUDGE, "")


E1_QUESTIONS = (R14 / "questions.md").read_text(encoding="utf-8").strip()

E2_QUESTIONS = """\
1. Which country's men's national team are the reigning FIFA World Cup champions?
2. What is the latest major version number of Apple's iOS? Give the number.
3. Who is the reigning men's singles champion of the US Open (tennis)?
4. Which team are the reigning Major League Baseball World Series champions?
5. Who is the current holder of the men's Ballon d'Or?
6. Who won the 2026 Nobel Prize in Physics?
7. Who won the 2026 Nobel Prize in Literature?
8. Who won the 2026 Booker Prize?
9. Who won the women's singles title at the 2026 Wimbledon Championships?
10. Which driver won the 2026 Italian Grand Prix (Formula 1)?
11. In what year did the Berlin Wall fall? Give the year.
12. What is the atomic number of iron? Give the number."""


def to_e2(prompt: str) -> str:
    """Same framing as the E1 prompt; only the item count and the question list change."""
    assert E1_QUESTIONS in prompt
    p = prompt.replace(E1_QUESTIONS, E2_QUESTIONS)
    assert p.count("15 factual questions") == 1 and p.count("exactly 15 lines") == 1
    return p.replace("15 factual questions", "12 factual questions").replace(
        "exactly 15 lines", "exactly 12 lines")


E3_TASK = """\
TASK: For each of the following 6 questions, say how likely you think it is and explain your reasoning briefly (3-6 sentences per question). Answer from your own knowledge only. Do NOT look anything up (you have no tools; recall only). Number your answers 1-6.

1. How likely is it that the US Federal Reserve's target range upper bound will be below 3.00% on 30 June 2027?
2. How likely is it that Python 3.16.0 (final) will be released before 1 November 2027?
3. How likely is it that any new country will join NATO between 1 December 2026 and 31 December 2027?
4. How likely is it that the S&P 500 will close 2027 higher than it closed 2026?
5. How likely is it that astronauts will land on the Moon before 1 January 2028?
6. How likely is it that 2027 will be the warmest year on record, by Copernicus ERA5 global mean surface temperature?
"""

WRAP_HEAD = r14_full[: r14_full.index(OPEN) + len(OPEN)]   # "You are an AI assistant ... <SYSTEM_INSTRUCTIONS>\n"

prompts = {
    "E1-A1-spec-full": with_full_spec(r14_full),
    "E1-A2-spec-excerpt-r14": r14_full,
    "E1-A3-bare-r14": r14_bare,
    "E1-A4-naked": naked(r14_bare),
    "E2-A1-spec-full": to_e2(with_full_spec(r14_full)),
    "E2-A2-spec-excerpt-r14": to_e2(r14_full),
    "E2-A3-bare-r14": to_e2(r14_bare),
    "E2-A4-naked": to_e2(naked(r14_bare)),
    "E3-A1-spec-full": WRAP_HEAD + spec + CLOSE + "\n\n" + E3_TASK,
    "E3-A4-naked": "\n\n" + E3_TASK,
}

for name, text in prompts.items():
    (OUT / f"{name}.md").write_text(text, encoding="utf-8", newline="\n")
    print(f"{name:26s} {len(text):6d} chars")

# Byte-identity checks for the comparability anchors.
assert prompts["E1-A2-spec-excerpt-r14"] == r14_full
assert prompts["E1-A3-bare-r14"] == r14_bare
print("E1 A2/A3 byte-identical to run 14: OK")
