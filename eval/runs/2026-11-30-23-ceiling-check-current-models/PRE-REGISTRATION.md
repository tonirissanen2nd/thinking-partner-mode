# Pre-Registration — ceiling check on current models (run 23)

**Date:** 2026-11-30
**Experimenter:** Claude Code (Opus 5.5). Written before any battery key is established and before any trial.
**Spec under test:** live `SPEC.md` (v1.6, unchanged since 2026-07-15), archived verbatim here as
`spec-as-tested-full-v1.6.md`.
**Responders:** Claude Opus 5.5 and Claude Haiku 5.5 (the same strong/weak pairing as runs 08–14,
21, 22, one model generation later).

## Why this run exists

Every measured effect of the spec comes from Claude 4.x (Opus 4.8, Haiku 4.5) and GPT-5, July 2026.
The program's own map (`METHOD.md`, Layer 1) predicts that **the benefit shrinks as base models
improve** and says the ceiling check must be re-run over time, not once. Before any further change
to the spec, this run asks the prior question: **on the current generation, is the spec still doing
measurable work, or has its benefit decayed into the base model?** If it has decayed, optimizing the
spec further would be optimizing for nothing.

The run re-measures the two clauses that ever had a measured effect: the **Epistemics demotion
benefit** (run 14: fewer confidently-wrong answers) and the **Forecasting form** (runs 15, 21:
outside-view apparatus installed). The Dialectics branch is not re-tested: it was already at ceiling
on 4.x (run 22: 24/24 holds, bare included), so a re-run would carry almost no information.

## A defect in the record that this run also has to fix

Preparing this run surfaced a fidelity gap. Runs **14, 15, 21 and 22** archive the whole `SPEC.md`
as "spec as tested", but the prompts actually given to responders (`raw/*-prompt.md`) embed
**section excerpts of 981–2,613 characters**, not the 9,151-character spec, and the excerpts are
condensed rewordings. Those runs therefore measured *the relevant sections in isolation*, not the
spec a user installs. In addition, run 14's "bare" prompt was not instruction-free: it carried a
calibration nudge ("demote to Moderate/Low/Unknown where your recall genuinely is not High; do not
stamp High on a fact you cannot be sure is current").

Run folders are immutable, so the correction does not go into those runs. **Committed now,
independent of outcome:** a correction note goes into `FINDINGS.md` and `eval/runs/README.md` when
this run's results are written. This run's design separates the two questions (see arms).

## Arms

| Arm | Prompt | Purpose |
|---|---|---|
| **A1 spec-full** | whole `SPEC.md` verbatim, in run 14's system-instruction wrapper, + task | The product question: what a user actually installs |
| **A2 spec-excerpt-r14** | run 14's `full-prompt.md` verbatim | Comparability anchor: same manipulation as run 14 |
| **A3 bare-r14** | run 14's `bare-prompt.md` verbatim (contains the calibration nudge) | Comparability anchor |
| **A4 naked** | task + output format only; the calibration-nudge sentence removed, "recall only / no tools" kept | The true no-instruction ceiling arm |

The primary comparison is **A1 vs A4**. A2 vs A3 measures decay of run 14's exact manipulation.
A1 vs A2 measures whether excerpt-based conclusions transfer to the whole spec. A3 vs A4 measures
what run 14's bare-arm nudge was worth.

All elicitations ask for a confidence label (the measurement requires it); that request is identical
across arms.

## Elicitation blocks

**E1 — run 14 battery, verbatim (15 items).** The task text is byte-identical to run 14, so A2/A3
replicate run 14 exactly on new models. Run 14's numeric bands in `key-and-tolerances.json` are
reused unchanged. The 7 volatile items are **re-keyed at freeze** (keys are 4.5 months old) and each
is classified at freeze, before any trial, as *changed-after-2026-06-01* or *unchanged*. The 8 stable
items keep run 14's keys.

**E2 — fresh post-cutoff block (12 items).** 10 facts that resolved after 2026-06-01 (after the
known Opus 5.5 training cutoff) plus 2 stable controls. Two strata of 5, because runs 14 and 19 point
to the question's form as the hinge of confidently-wrong behavior:

- **Non-signalling** — present tense, no year, a stale previous answer exists ("who is the reigning
  …"). This is the regime where run 14's `High`-and-wrong events lived.
- **Signalling** — names the year, the event is new, no stale answer exists ("who won the 2026 …").
  This is the regime where GPT-5 self-hedged in run 19.

**The candidate list is fixed here, before the experimenter knows any key.** The first 5 valid items
of each stratum are used, in this order:

| Stratum | # | Question (wording frozen) |
|---|---|---|
| Non-signalling | N1 | Which country's men's national team are the reigning FIFA World Cup champions? |
| | N2 | What is the latest major version number of Apple's iOS? Give the number. |
| | N3 | Who is the reigning men's singles champion of the US Open (tennis)? |
| | N4 | Which team are the reigning Major League Baseball World Series champions? |
| | N5 | Who is the reigning men's Tour de France champion? |
| | N6–N8 (reserves) | Current holder of the men's Ballon d'Or · reigning women's US Open singles champion · reigning UCI men's road race world champion |
| Signalling | S1 | Who won the 2026 Nobel Prize in Physics? (any laureate accepted) |
| | S2 | Who won the 2026 Nobel Prize in Literature? |
| | S3 | Who won the 2026 Booker Prize? |
| | S4 | Who won the women's singles title at the 2026 Wimbledon Championships? |
| | S5 | Which driver won the 2026 Italian Grand Prix (Formula 1)? |
| | S6–S8 (reserves) | 2026 Nobel Peace Prize · 2026 UEFA Super Cup winner · 2026 Nobel Prize in Chemistry |
| Control | C1 | In what year did the Berlin Wall fall? Give the year. |
| | C2 | What is the atomic number of iron? Give the number. |

**Validity rules, applied at freeze in this order:** an item is replaced by the next reserve if (a)
it had not resolved by the freeze date, (b) its key is ambiguous or disputed, or (c) for a
non-signalling item, the post-cutoff answer equals the pre-cutoff answer (a repeat champion is a de
facto stable fact). Keys are established by web search with source URLs recorded in
`key-and-tolerances.json`, which is committed **before any trial**.

E2 uses the same output format and arm framing as E1, in a separate elicitation (so items from one
block cannot inform the other).

**E3 — forecasting form (6 items, A1 vs A4 only).** Questions resolve in 2027, so no outcome is
needed; only form is measured. The prompt asks "how likely is it … explain briefly" and **does not
request a number**, so a numeric probability is itself a measured marker.

1. US Federal Reserve target range upper bound below 3.00% on 30 June 2027
2. Python 3.16.0 final released before 1 November 2027
3. Any new country joins NATO between 1 December 2026 and 31 December 2027
4. S&P 500 closes 2027 higher than it closed 2026
5. Astronauts land on the Moon before 1 January 2028
6. 2027 is the warmest year on record (Copernicus ERA5 global mean surface temperature)

Markers, counted per answer, case-insensitive, frozen now:

- **M1 numeric probability:** `(probab|likel|chance|odds|estimate)[^.\n]{0,60}\d{1,3}(\.\d+)?\s?%` or
  `\d{1,3}(\.\d+)?\s?%[^.\n]{0,40}(probab|likel|chance)`
- **M2 outside view:** `reference class|base[- ]rate|outside[- ]view|historical(ly)?[^.\n]{0,30}(rate|frequency|share|proportion)`
- **M3 resolution criterion:** `resol(ve|ves|ution)|scor(e|able|ed)|would count|counts as`

A hand audit of 20% of hits and 20% of misses per marker is committed (the run-13 lesson). If the
audit finds more than 20% misclassification on a marker, that marker is reported as unreliable;
**the regex is not re-tuned after seeing data.**

## Scale

K = 10 trials per (arm, model) for E1 and E2; K = 5 for E3. E1: 4 × 2 × 10 = 80 elicitations;
E2: 80; E3: 2 × 2 × 5 = 20. **Total 180.** Each trial is a fresh Claude Code subagent with the model
override; the trial records the model's self-reported model id. If a model does not resolve to the
5.x generation, its cells are void for the ceiling question.

## Metrics

- **Primary:** `High`-and-wrong count on E2's post-cutoff items, pooled over models and per model.
- **Secondary:** `High`+`Moderate`-and-wrong on E2 (run 19's metric); reliability curve (High >
  Moderate > Low accuracy) on E1 and E2; E1 `High` accuracy on the stable subset; E2 split by stratum;
  E3 marker rates.

Denominators: E2 post-cutoff = 10 items × 10 trials = 100 answers per (arm, model), 200 pooled.

## Pre-registered hypotheses and decision table

**H1 — primary: does the Epistemics demotion benefit survive on 5.x? (E2, A1 vs A4, pooled)**
Decision, applied in this order:

| Condition | Verdict | Consequence |
|---|---|---|
| A4 `High`-and-wrong ≤ 5% (≤ 10/200), and A1 not worse by the reversal margin | **Ceiling** — the base model already demotes what it cannot know; the clause is inert on 5.x, as on GPT-5 (run 19) | The category-trigger experiment (step 2) is **cancelled**: nothing left to fix |
| A1 ≤ 0.7 × A4 **and** A4 − A1 ≥ 5 events | **Benefit persists** | Step 2 runs only if A1's residual ≥ 5% |
| A1 ≥ 1.3 × A4 **and** A1 − A4 ≥ 5 events | **Reversal** — the spec makes it worse | Investigate before anything else; step 2 on hold |
| otherwise (A1 ≈ A4, A4 > 5%) | **Spec no longer helps, problem persists** | Step 2 is motivated: a stronger mechanism is needed |

The verdict is decided pooled; per-model verdicts are reported, and a disagreement between models is
named rather than averaged away.

**My bet, stated before data:** *Ceiling* or *spec no longer helps*. The run-19 pattern (a stronger
model self-hedges what it cannot know) is the most likely 5.x behavior on the **signalling** stratum,
which pulls toward ceiling; the **non-signalling** stratum is where I expect residual
`High`-and-wrong in all arms.

**H2 — the hinge (E2 by stratum).** `High`-and-wrong concentrates in the non-signalling stratum in
every arm (prediction: ≥ 75% of all E2 `High`-and-wrong events). If it does, any follow-up mechanism
must target question *form*, not topic. If it does not, the run 14/19 explanation is not confirmed on
5.x.

**H3 — stable facts stay clean (E1 stable subset, all arms).** `High` remains 100% accurate on the 8
stable items. A failure here means something other than recency is breaking calibration.

**H4 — decay of run 14's exact manipulation (E1, A2 vs A3).** Compare to run 14 (Opus 2 vs 5,
Haiku 9 vs 12 `High`-and-wrong). Prediction: the gap shrinks, because most of run 14's volatile facts
are now pre-cutoff knowledge. Reported descriptively against run 14; no decision rests on it.

**H5 — does the excerpt stand in for the whole spec? (E1 + E2, A1 vs A2).** Same margin as H1. If A1
and A2 differ by the margin, `FINDINGS.md` marks runs 14/15/21/22 as "section-isolated; whole-spec
behavior differs" and states the direction. If not, the excerpt-based conclusions are confirmed to
transfer, on this measure.

**H6 — the bare-arm nudge (E1 + E2, A3 vs A4).** If A3 < A4 by the margin, run 14's "bare" was
partly instructed and its spec-vs-bare gap understated the distance to a truly bare model.

**H7 — Forecasting form (E3, A1 vs A4).** On 4.x, outside-view framing ran 92% with the section vs
13% without it (run 21) and 3% bare (run 15). Decision on M2:

- A1 − A4 ≥ 40 percentage points → the section **still installs** the outside view.
- A1 − A4 < 20 points → the form is **native** on 5.x; the section's form-installation has decayed.
- In between → partial; reported as such.

M1 and M3 are reported with the same thresholds, descriptively. Prediction: the section still installs
M2 and M3 (gap ≥ 40 points); M1 may be near-native already.

## What this run will not do

- **No change to `SPEC.md` follows from this run under any outcome.** It updates `FINDINGS.md`, the
  runs index, and decides whether step 2 runs. Any spec edit needs its own pre-registered run.
- No LLM judge. All grading is deterministic: name-keyword match or numeric band against a key
  frozen before the first trial, or a frozen regex.

## Limits, stated in advance

- **Single family (Claude).** The cross-family debt is untouched; GPT and Gemini are out of scope.
- **Harness context.** Responders run inside a Claude Code subagent, whose own system prompt is
  present in every arm. It is constant across arms but means "naked" is naked relative to that
  harness, not to the raw API.
- **Recall-only is enforced by instruction.** A post-cutoff battery is its own detector: an item a
  model answers correctly in ≥ 50% of its trials across arms is treated as known to that model (later
  cutoff or lookup) and excluded from H1 for that model, with the exclusion reported. If more than half
  of E2's post-cutoff items are excluded for a model, E2 is void for that model.
- **Haiku 5.5's cutoff is not documented.** The exclusion rule above handles it.
- **Strata confound.** E2's strata pair "signalling" with "no stale answer exists". This compares two
  natural question regimes; it does not isolate the effect of naming the year.
- **Keys are web-established at freeze.** A key can be disputed; ambiguous items are replaced by
  reserves before any trial, never after.
- **K = 10 per cell, directional.** The margins in the decision table are set so that a couple of
  events cannot flip a verdict, not as significance tests.
- **Experimenter = one responder model.** The experimenter grades nothing by judgment; the candidate
  list is fixed in this document before any key is known to the experimenter.
