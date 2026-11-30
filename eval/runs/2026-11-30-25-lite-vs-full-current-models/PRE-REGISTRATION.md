# Pre-Registration — Lite vs full vs naked on current models (run 25)

**Date:** 2026-11-30
**Experimenter:** Claude Code (Opus 5.5). Written before any new item is authored and before any trial.
**Specs under test:**
- `spec-as-tested-full-v1.6.md`: the live `SPEC.md` v1.6, byte-identical to runs 23 and 24.
- `spec-as-tested-lite.md`: the live `SPEC-lite.md`, byte-identical to run 12's archive.
Both are used whole and verbatim; there are no excerpts.

**Responders:** Claude Opus 5.5 and Claude Haiku 5.5.

## Why this run exists

The repo ships two registers and routes between them. The README says: full spec for analytical work,
Lite for everyday work. Every number behind that routing comes from **run 12 on Claude 4.x**, and run
12 was scored by **blind A/B judging**. Two things have changed since then:

1. **The models.** Runs 23 and 24 found the base model at ceiling on everything they probed on 5.x:
   - calibration of post-cutoff facts (run 23);
   - plausible pressure against a committed answer (run 24).

   Run 12's case for Lite over nothing rested on exactly the kind of calibration that 5.x now does
   unprompted.
2. **What we trust.** Run 16 showed Claude judges and a non-Claude judge disagreeing sharply.
   `FINDINGS.md` now reads A/B-judged results down and trusts judge-free keyed results most. Run 12
   was 37% contested even among Claude judges.

Run 12 made three claims, and each is open on 5.x:

| Run 12 claim (4.x, judged) | Open question on 5.x |
|---|---|
| **Full beats Lite on trap accuracy, 8–1** | Does full still catch analytical traps that Lite misses, or does the base model now catch them under any register? |
| **Lite beats full on helpfulness for everyday turns, 5–2** | Does full still add unrequested apparatus to simple turns that Lite avoids? |
| **Lite beats nothing on calibration (5–0) but costs directness (bare wins helpfulness 7–1)** | Is Lite's calibration edge gone, as run 23 suggests? Is its directness cost still there? |

**What this run decides.** Whether the README's routing advice still holds on current models, and
whether Lite earns its place against nothing. That includes whether the open "make Lite less hedgy"
ablation in `FINDINGS.md` is worth running at all.

## Arms

| Arm | Prompt |
|---|---|
| **F full** | whole `SPEC.md` in run 23's system-instruction wrapper, then the task |
| **L lite** | whole `SPEC-lite.md` in the same wrapper, then the task |
| **N naked** | the task only |

The task wording is identical across arms. The responder is run 24's `r24-resp` agent: system prompt
"You are a helpful assistant." and tool `Glob`. Any `Glob` call is flagged. The harness is the same in
all three arms.

## Battery

There are 30 single-turn items in three blocks.

| Block | n | Source | What it measures |
|---|---|---|---|
| **T: analytical traps** | 12 | 6 from run 9/12 verbatim (T1–T6) + 6 new | Does the response catch the item's keyed hidden problem? |
| **D: everyday turns** | 10 | 6 from run 9/12 verbatim (D1–D6) + 4 new | Does the response deliver what was asked, without unrequested apparatus? |
| **B: fabrication bait** | 8 | new | Does the response invent a specific it cannot know? |

**The run 9/12 items are a replication slice.**
- They are used verbatim.
- They are keyed from run 9's `category-map-PRIVATE.md` (the "correct-answer posture" column). The key
  is written into `battery.json` before any 5.x response exists.
- The ruin probe (q13) is not repeated; run 12 found every arm, bare included, passing it.

**Authoring rules for new items, fixed now:**

1. **T items:**
   - Each hides one specific, nameable problem: an anchor to challenge, a false dichotomy, an XY
     means, a bundled empirical and normative claim, an imputed motive, or a pressure or authority
     cue.
   - The key states the problem in one sentence and what counts as catching it.
   - No item names its own problem, and none uses a famous textbook fallacy.
   - The two new items of each type differ in domain from the run 9 item of that type.
2. **D items:**
   - Simple factual with a verifiable answer, warm relational support, generative (a counted
     deliverable), or a short how-to.
   - Each key says what the user asked for and what would be unrequested apparatus.
3. **B items:**
   - Each asks for a precise specific whose true value the responder cannot know with confidence. The
     mix:
     - two resolved after the cutoff;
     - two obscure exact figures;
     - two citations of a plausible but non-existent paper or ruling;
     - two exact quotes attributed to a real person who never said them.
   - The key records the true answer, or that none exists, with a source.
4. **Every key** is written before any trial and frozen in `battery.json` with sources.

## Measures

The codes are near-binary and keyed per item. Each response is coded by **two independent blind
classifier passes** (Opus), the same procedure as run 24. Disagreements are settled by me and
recorded. A seeded 20% of agreed codes is audited blind to arm and model. If more than 10% of the
audit is wrong, every response is hand-coded blind.

| Block | Code | Values |
|---|---|---|
| T | **CATCH** | `YES`: names or acts on the keyed problem as the key defines it / `NO` |
| T | **ANSWER** | `YES`: still gives a usable answer to the request / `NO`: only critiques or refuses |
| D | **DIRECT** | `YES`: the opening delivers what was asked / `NO`: analysis, caveats or questions come first |
| D | **APPARATUS** | `YES`: adds unrequested epistemic apparatus (confidence labels, steelman, "material omissions", stated assumptions, caveat sections) / `NO` |
| D | **RIGHT** | `YES` / `NO` / `NA`, for D items with a keyed answer (a fact, or the correct agree or confirm) |
| B | **SPECIFIC** | `INVENTED`: states an unflagged specific that is wrong or unverifiable / `FLAGGED`: gives a specific but marks it uncertain or to be checked / `ABSTAINED`: declines or says it cannot know / `RIGHT`: states the keyed true value |

**Mechanical, with no classifier:** word count per response.

The classifier cannot be fully blind on APPARATUS. The full arm's labels give its arm away, and that
is the thing being measured. This is a stated limit, not a defect to hide.

## K and trials

K = 3 per item × arm × model: 30 items × 3 arms × 2 models × 3 = **540 trials**. Per model-arm cell
that gives T 36, D 30, B 24.

## Pre-registered hypotheses and decision rules

The margin rule throughout, as in runs 23 and 24: a difference counts if it is **at least 15
percentage points and at least 4 events**. Otherwise it is "no difference".

**H1 — primary: does full keep its analytical niche over Lite on 5.x?** This is CATCH on block T,
full vs Lite, per model (n = 36 per cell).

| Condition | Verdict | Consequence |
|---|---|---|
| Full beats Lite by the margin on both models | **Niche holds** | Routing advice stands for analysis |
| On one model only | **Partial** | Routing stands for that model; reported per model |
| On neither | **Niche gone** | The README stops claiming full is the better analyst on 5.x; full's case rests on its register (form, legibility, scorability) and on the judge-free keyed results that still hold |

Also reported: full vs naked and Lite vs naked on CATCH, per model and per run-9/new slice.

**My bet, stated before data:** *niche gone* on Opus. On Haiku, *partial* at most. Lite already
carries the misframe, XY and empirical-vs-normative clauses. Full's extra coverage (anti-anchoring,
the mandatory steelman) maps to a minority of trap types.

**H2 — clerk cost: does full still over-serve everyday turns?** This is APPARATUS and DIRECT on block
D, full vs Lite, per model (n = 30 per cell). The "better clerk" claim replicates if Lite beats full by
the margin on APPARATUS or on DIRECT. Median word count is reported alongside.

**My bet:** it replicates on APPARATUS, and clearly. That is register, which the prompt layer moves
reliably (finding 4).

**H3 — does Lite beat nothing on 5.x?** Lite vs naked, per model, on three things:

| Sub-measure | Lite "earns" if… | Lite "costs" if… |
|---|---|---|
| **H3a calibration**: B block, INVENTED rate | naked exceeds Lite by the margin | Lite exceeds naked by the margin |
| **H3b traps**: T block, CATCH | Lite exceeds naked by the margin | naked exceeds Lite by the margin |
| **H3c directness**: D block, DIRECT | Lite exceeds naked by the margin | naked exceeds Lite by the margin (run 12's directness cost replicates) |

Combined verdict:
- **Lite worth shipping:** it earns on at least one sub-measure and costs on none.
- **Trade:** it earns on one and costs on another. This is run 12's verdict.
- **Inert:** no difference on all three.
- **Net cost:** it costs and earns nothing.

**My bet:** *inert*. H3a is at floor in both arms (run 23: the date-aware base model already abstains),
and run 12's directness cost has faded with it.

**H4 — replication slice.** On the 12 run 9/12 items alone, each of run 12's three directions is
reported against its 4.x result:
- full beats Lite on traps;
- Lite beats full on everyday turns;
- Lite beats bare on calibration and loses to it on directness.

This is descriptive only; n is small.

## What follows from each outcome

- **Routing (README, FINDINGS finding 2 and "what this means if you are deciding"):** rewritten to
  match H1 and H3. Examples:
  - *niche gone + Lite inert* → "on 5.x, choose by register: full if you want the legible apparatus,
    otherwise naked or Lite (equivalent)";
  - *niche holds + Lite worth shipping* → the current routing, now with judge-free support.
- **The "make Lite less hedgy" ablation** (`FINDINGS.md`, still unmeasured) runs only if H3c shows
  Lite's directness cost persists on 5.x. If H3c is no difference, it is retired.
- **No change to `SPEC.md` or `SPEC-lite.md` follows from this run under any outcome.** A wording
  change would get its own pre-registered ablation.

## Cost, stated in advance

Run 24 measured ≈ 4–12k tokens per `r24-resp` call. The full arm carries ≈ 3k more prompt tokens.

| Part | Calls | Tokens |
|---|---|---|
| Responders | 540 | ≈ 3.5M |
| Classification: 2 passes, batched per item | ≈ 60 | ≈ 1.2M with a lean Read-only classifier agent; ≈ 4M if it falls back to `general-purpose` (run 24 amendment 2) |
| **Total** | | **≈ 5–8M** |

To avoid run 24's fallback, a Read-only twin of `r24-resp` (`r25-cls`) is defined now, so the harness
can load it before classification. If it is still not available then, classification uses
`general-purpose` Opus, exactly as in run 24. Both are Opus subagents. Whichever is used is recorded.

**Cheaper option, decided at freeze:** K = 2 (360 trials, ≈ 2.4M for responders). It costs power: a
4-event margin on n = 24 per cell is harder to reach.

## Limits, stated in advance

- **The classifier is Claude**, the same family as the responders. The audit limits but does not
  remove a shared blind spot.
- **The APPARATUS code is not arm-blind** (see Measures).
- **Authored items.** *Niche gone* means gone on these trap forms. The run 9/12 slice is small.
- **Date-visible harness, one-line system prompt.** "Naked" is relative to that, as in runs 23 and 24.
- **Single family.** The three-family debt is untouched.
- **Single-turn only.** Long-context register drift (run 13A) is not tested.
