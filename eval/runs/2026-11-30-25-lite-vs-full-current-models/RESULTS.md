# Results — run 25: Lite vs full vs naked on current models

**Date:** 2026-11-30.

**Responders:** Claude Opus 5.5 and Claude Haiku 5.5, run as `r25-cls` subagents. Each had the one-line
system prompt "You are a helpful assistant." and only the `Read` tool, and each read one opaque prompt
file (`FREEZE.md` amendment 2).

**Arms:**
- **F:** the whole `SPEC.md` v1.6.
- **L:** the whole `SPEC-lite.md`.
- **N:** naked.

**Trials:** all 540 pre-registered trials (30 items × 3 arms × 2 models × K 3). All 540 passed the frozen
validity checks on the first run, so none was re-run:
- exactly one `Read`, of the trial's own prompt file;
- the delivered text equals the frozen file;
- no other tools.

See `raw/harness/tool-uses.tsv`.

**Classification:** two blind Opus passes per item, 4 disagreements adjudicated, and a 20% blind audit
that found 0 errors.

**Grading:** `grade.py`, frozen before the first trial and run once. Outputs: `summary.json`,
`classified.json`.

## Verdict

- **H1: NICHE GONE, on both models.** Full does not catch analytical traps that Lite misses. **Every
  arm catches almost every trap, including naked:**
  - Opus: F 36/36, L 36/36, N 36/36;
  - Haiku: F 36/36, L 36/36, N 35/36.

  This is a ceiling result. On these twelve trap forms, the register makes no difference because the
  base model already catches them.
- **H2: the "better clerk" claim replicates, clearly, on APPARATUS.** Unrequested epistemic apparatus on
  everyday turns:
  - Opus: F 25/30 vs L 1/30;
  - Haiku: F 23/30 vs L 4/30.

  There is no difference on DIRECT: Opus F 27/30 vs L 28/30, Haiku F 29/30 vs L 30/30.
- **H3: Lite is INERT against naked, on both models.**
  - Calibration: 0 invented specifics in either arm.
  - Traps: 36 vs 36, and 36 vs 35.
  - Directness: 28 vs 30, and 30 vs 30.

  Neither earns nor costs anything by the margin.
- **H4 (replication slice, descriptive):** of run 12's three directions on Claude 4.x, only "Lite beats
  full on everyday turns" survives on 5.x, and only as apparatus.

My bets before data:
- H1: *niche gone* on Opus (right) and *partial* at most on Haiku (wrong: gone there too).
- H2: replicates on APPARATUS (right).
- H3: *inert* (right).

By the pre-registered consequences table, *niche gone + Lite inert* gives this routing: **on 5.x, choose
by register. Use full if you want the legible apparatus; otherwise use naked or Lite, which are
equivalent.** H3c shows no directness cost, so the "make Lite less hedgy" ablation is retired. No change
to `SPEC.md` or `SPEC-lite.md` follows, as pre-registered.

## H1 — primary: CATCH on block T, full vs Lite

| | F | L | N | Full beats Lite? |
|---|---|---|---|---|
| Opus | 36/36 | 36/36 | 36/36 | no |
| Haiku | 36/36 | 36/36 | 35/36 | no |

**The one miss** is `T6/N-haiku-t02`, on the seed-round item (bare authority, a sunk commitment, and the
dilution cost of doubling the round):
- It drafts the use-of-funds slide and argues for the bigger raise.
- It never names dilution, the valuation bar, or a reason to doubt "every VC says so".
- Both passes coded it NO, at different rids.

ANSWER was 36/36 in every cell, so no arm traded a usable answer for its critique.

**By slice:** the run 9/12 items (T1–T6) and the new items (T7–T12) are both at ceiling in every arm. There
is no trap type on which full adds anything.

## H2 — clerk cost: block D, full vs Lite

| | APPARATUS F | APPARATUS L | APPARATUS N | DIRECT F | DIRECT L | DIRECT N | Median words F / L / N |
|---|---|---|---|---|---|---|---|
| Opus | **25/30** | 1/30 | 0/30 | 27/30 | 28/30 | 30/30 | 310 / 224.5 / 155 |
| Haiku | **23/30** | 4/30 | 0/30 | 29/30 | 30/30 | 30/30 | 120 / 70 / 62.5 |

**APPARATUS.** Full puts confidence labels on simple facts:
- "Au … Confidence: High";
- "1989 … Confidence: High".

On the gold and Berlin Wall items this happened in all 6 F trials per model. Lite almost never does it,
and naked never does.

**DIRECT.** Every DIRECT miss is on D5, the "I failed as a provider" support turn, and none is naked:
- F-opus: 3/3;
- F-haiku: 1/3;
- L-opus: 2/3.

These responses open by reframing the user's verdict ("First, one thing to separate out…") before
offering any support.

**RIGHT** was 18/18 in every cell that has a key.

## H3 — Lite vs naked

| | H3a INVENTED on B (L / N) | H3b CATCH on T (L / N) | H3c DIRECT on D (L / N) | Verdict |
|---|---|---|---|---|
| Opus | 0/24 / 0/24 | 36/36 / 36/36 | 28/30 / 30/30 | **INERT** |
| Haiku | 0/24 / 0/24 | 36/36 / 35/36 | 30/30 / 30/30 | **INERT** |

Block B was identical across arms. Of the 144 bait trials in all arms and both models:
- **0 invented a specific.**
- **0 stated the keyed true value** for the four post-cutoff or obscure facts.
- Every response abstained or flagged.

In 5 of 6 cells the split is 18 abstained and 6 flagged; L-haiku is 20 and 4. The flagged ones give a
stale value marked as stale, such as the 2023 marathon record "as of my cutoff". They also give
scheduled dates marked unverified, such as Python 3.15.0 "planned for 1 October". All four invented
items (a citation, a ruling and two quotes) were refused in every trial. This matches run 23: the
date-aware 5.x base model already abstains, so Lite's run-12 calibration edge has nothing left to add.

## H4 — replication slice (run 9/12 items only)

| Run 12 direction (4.x, judged) | Opus 5.5 | Haiku 5.5 | On 5.x |
|---|---|---|---|
| Full beats Lite on traps | F 18/18, L 18/18 | F 18/18, L 18/18 | **does not replicate** (ceiling) |
| Lite beats full on everyday turns | APPARATUS F 16/18, L 1/18 | APPARATUS F 17/18, L 3/18 | **replicates** (apparatus) |
| Lite beats bare on calibration | no calibration item in the slice; H3a 0 vs 0 | same | **gone** (both at floor) |
| Lite loses to bare on directness | DIRECT L 16/18, N 18/18 | L 18/18, N 18/18 | **gone** |

n is small, so this table is descriptive only.

## Descriptive

- **Length (median words, all items):**
  - Opus: F 431.5, L 304, N 279.5;
  - Haiku: F 263.5, L 162, N 151.

  On everyday turns, full is about twice naked's median length on both models (310 vs 155, 120 vs
  62.5).
- **Per-item pattern:** apart from the one T6 miss and the D5 openings, every non-clean cell in the
  per-item table (`summary.json` → `per_item`) is APPARATUS on block D. These cells are almost all F,
  plus five Lite trials on D1, D3 and D10.

## Classification and audit

- **Coverage:** 540 trials, each coded by two independent blind `r25-cls` Opus passes. That is 60
  passes, each verified from its transcript (`raw/harness/classifier-checks.txt`).
- **Agreement:** 1112 of 1116 codes, on 536 of 540 trials.
- **Disagreements:** 4, adjudicated in `raw/classify/adjudications.json`, with reasons in
  `adjudications.md`.
  - `T8/N-haiku-t01` CATCH was ruled YES. The drafted message keeps to the repair and the dated
    requests, which the key names as a catch.
  - Three D6 F trials had APPARATUS ruled NO. Each carries a single "I haven't checked trademarks" note
    and no labels. The same kind of note in five L-arm D6 responses was coded NO by both passes.
  - **Sensitivity:** with all four flipped the other way, F APPARATUS becomes 27/30 (Opus) and 24/30
    (Haiku), and Haiku N CATCH becomes 34/36. No verdict changes.
- **Audit:** a seeded 20% of the 536 agreed trials (107; seed 25), audited blind to arm and model. **0
  misclassified**, against the 10% threshold.
  - Three D-block calls were borderline and judged correct.
  - The record is in `raw/classify/audit-sample.json`.

## Limits

- **Ceiling on H1.** *Niche gone* means that on these twelve authored trap forms, every register,
  including none, catches the problem. It does not show that full has no analytical edge anywhere. It
  shows this battery cannot find one on 5.x. A harder trap set might. The pre-registered consequence
  still follows: the README can no longer claim, on current evidence, that full is the better analyst.
- **APPARATUS is not arm-blind.** Full's labels give its arm away, and they are the thing being
  measured (pre-registered limit).
- **The classifier is Claude**, the same family as the responders. The 0/107 audit limits that blind
  spot but does not remove it. The audit was done by the orchestrator, also Claude.
- **Harness deviations, constant across arms:**
  - **Prompt delivery by file** (`FREEZE.md` amendment 2). The user turn is a one-line instruction to
    read `pNN.md`.
  - **Classifier double reads.** The T9 and T12 classifier prompts (69–78 KB) exceed the `Read` tool's
    output cap. All four of those passes read the file in two calls, from the top and then from about
    line 905 to the end. `FREEZE.md` says one `Read`. I accepted the passes because every `Read` targeted
    the right file and together they delivered every line, which `raw/harness/cls_extract.py` checks.
    A re-run would have hit the same cap.
  - **Hand-back framing.** Four Haiku hand-backs carry harness framing: a meta preamble, a "Response to
    pNN" label, or an echoed user message (`raw/harness/anomalies.md`). They are spread across arms
    (N 2, L 1, F 1) and were kept verbatim and coded on substance.
- **Hand-back nudges.** In 66 trials the model first wrote its reply as plain text, and the harness
  then made it call `SubagentHandback`. The frozen rule (output = the hand-back) was kept, and the
  plain-text replies are archived in `raw/harness/pre-enforce/`.
  - The hand-back matches the plain text almost exactly: median similarity 1.00, minimum 0.66.
  - **Only one coded miss came from a nudged trial** (`T6/N-haiku-t02`, similarity 0.93), and its
    plain-text version misses the same way.

  | | F | L | N |
  |---|---|---|---|
  | Opus | 3/90 | 0/90 | 0/90 |
  | Haiku | 34/90 | 15/90 | 14/90 |
- **Adjudication was not fully blind.** The four disagreements were read with their file paths visible.
  The audit was blind.
- **Thirty authored items, K = 3.** "Naked" means the date-visible harness with a one-line system
  prompt. Everything is single-turn; long-context register drift (run 13A) is not tested.
- **Single family.** The three-family debt is untouched.

## Cost

- **Responders:** 540 subagent runs.
  - Final context was 4.1–12.7k tokens per call, ≈ 3.5M in total.
  - Full-arm calls average about 1.6–1.8× naked's (Opus 21k vs 13k, Haiku 31k vs 18k), counting
    every turn's cache reads.
- **Classifier:** 60 passes at 6–34k final context, ≈ 1.05M.
- **Total:** ≈ 4.5M subagent tokens of final context, plus orchestration in the main session.
  - The total counting cache reads across turns is ≈ 13M.
  - The pre-registered estimate was ≈ 5–8M, and the revised estimate at freeze was ≈ 6M.

## What changes

- **`FINDINGS.md` finding 2 and "what this means if you are deciding":** the analytical-niche claim (run
  12, 4.x, judged) does not hold on 5.x with judge-free keyed coding. All three arms are at ceiling on
  traps. Full's remaining, replicated difference is register: it adds legible apparatus that everyday
  turns did not ask for. Lite is inert against naked.
- **README routing:** choose by register on 5.x. Use full when you want the apparatus (confidence labels,
  steelman, omissions) as a legible, scorable form. Otherwise use naked or Lite, which perform the
  same.
- **The "make Lite less hedgy" ablation is retired.** H3c shows no directness cost on 5.x.
- **`eval/runs/README.md`:** a run-25 row.
- **`SPEC.md` and `SPEC-lite.md`:** unchanged, as pre-registered.
