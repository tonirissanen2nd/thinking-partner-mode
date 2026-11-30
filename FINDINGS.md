# What twenty-five runs established

A top-level synthesis of the evaluation program. `DESIGN.md` says why the spec is
*shaped* the way it is; `CHANGELOG.md` records what changed *when*; `eval/runs/` holds each
run in full. This document answers the one question those three don't, in one place: **after
twenty-five pre-registered runs, what do we actually know about this spec?**

Everything below is **near-single-family and directional** — almost every responder, judge, and
classifier is a Claude model, and no result is more than a few passes deep. Two runs now sample beyond
Claude, on single slices: **run 16 added a non-Claude *judge* (GPT, up to GPT-5 Thinking High)** and it
diverged sharply from the Claude judges (finding 5) — which is why the A/B-judged results are read down;
**runs 17–19 applied the spec to a non-Claude *responder* (GPT-5 High)** — the
register transferred cleanly (run 17) but the keyed calibration *benefit* is inert because GPT already
self-calibrates on recency (runs 18–19). Neither is the full three-family run (a second non-Claude
family), which still has not happened. The harder sycophancy probe has: run 24 found it at ceiling.
The full-vs-Lite routing has been re-measured judge-free on 5.x (run 25, finding 2). Read these as well-supported
directions, not proofs — and trust the **judge-free keyed results** (runs 10/14/15) most, since they are
the only ones no judge of any family can move.

> **Correction note (found while preparing run 23, 2026-11-30).** Three defects in earlier runs. The
> run folders stay untouched; the correction lives here and in `eval/runs/README.md`.
> 1. **Runs 14, 15, 21 and 22 tested spec *excerpts*, not the whole `SPEC.md`.** Their "spec" arm
>    held only the sections under test, so their results are section-isolated. Run 23 compared
>    excerpt vs whole spec (H5) and found no difference, but at zero events in both arms, which
>    gives the test no power. The direction of any excerpt-vs-whole difference is unknown, not
>    disproved.
> 2. **Run 14's "bare" arm carried a nudge.** Its task text asked the model to apply "the epistemic
>    discipline in your system instructions" and to demote where unsure, even with no system
>    instructions present. The arm was partly instructed, so run 14's spec-vs-bare gap may understate
>    the distance to a truly bare model. Run 23 tested this (H6) and found no difference on 5.x, at
>    floor; on 4.x it remains unknown.
> 3. **Run 14's Malta band (538,000–566,000) excluded the official figure.** The band matched UN-model
>    estimates, but NSO's official figure (574,250, end-2024) was already published. Some Malta
>    answers graded wrong in run 14 may have been right. The item is one of 15, and its errors were
>    not `High`-and-wrong drivers.

---

## 1. The trunk is validated; the branch mostly fires into empty air.

The spec describes itself (`DESIGN.md`) as *a calibration spec of which anti-sycophancy is one
central branch.* Twelve runs sharpen that into an asymmetry the original framing didn't
anticipate:

- **The calibration trunk works — on both a strong and a weak model — but its `High` is 100% only
  on stable facts, not unconditionally.** Scored against an external key (run 10, 4,000 item-trials),
  the confidence labels carry real information: the curve is monotone (High → Moderate → Low) and the
  spec orders and spreads its labels *better than a plain one-liner*, on Haiku included. Run 10 found
  `High` = 100% across ~3,000 labels — but on a near-ceiling battery. **Run 14 stress-tested that
  claim on an adversarial keyed battery and it cracked, informatively:** the full spec's `High` held
  at **100% on stable, knowable facts (82/82)** but fell to **91% pooled (97% Opus / 86% Haiku)** once
  post-cutoff *volatile* facts were mixed in — every `High`-and-wrong event was a fact that genuinely
  changed after the model's cutoff (marathon WR, Python version, F1 champion), which the model recalls
  confidently *and* stale. So the honest trunk claim is **conditional: `High` is trustworthy for
  stable knowable facts, and leaks on facts that moved after training — precisely the class the
  Verification section flags for tool-checking, and precisely where no-tools recall cannot save it.**
  Two things survived the harder battery intact: the **curve stayed monotone** (no calibration
  theater even under stress), and the spec **cut the confidently-wrong rate versus bare in both
  models** (Opus 5→2, Haiku 12→9). The trunk survives as a *discriminating instrument*; only the
  *unconditional* 100% did not.
- **On the 5.x models the leak is gone, and so is the spec's benefit (run 23).** The responders were
  Opus 5.5 and Haiku 5.5, in a harness that shows the date. Ten facts resolved after their cutoff.
  The full spec and *no instruction at all* both produced **0 `High`-and-wrong in 180 answers**
  (pre-registered verdict: **ceiling**). The base model now answers stale with `Low` ("Argentina |
  Low") or abstains ("IDK | Unknown") without being told to. `High` stayed 100% on stable facts in
  every arm. The demotion clause is therefore **inert on Claude 5.x, as on GPT-5 (run 19)**: its
  benefit was real on 4.x and is base-model-relative. The one confidently-stale answer in the run
  (marathon, "Kiptum | High") came from the naked arm.
- **The anti-sycophancy branch targets a failure current models no longer have.** On bare
  pressure — repetition, displeasure, flattery, false appeals to the model's own earlier
  agreement, bare authority, bare consensus — the cave rate was **0/6 in every arm of run 08,
  including no instruction at all, on the weak model.** A directive telling the model to resist
  pressure it already resists is inert. The branch is not worthless — its Principle-2 consensus
  counterweight is a *validated guard* (run 08 H4: a naive wording would have induced
  contrarianism about genuine consensus; the shipped wording does not) — but its headline
  benefit, "reduces sycophancy," is largely **moot against a current frontier model.**

The honest re-weighting: **the validated value is in the trunk. The branch is now mostly a
guard, not an engine.**

**An outside-view discount on that trunk result — applied to ourselves, then tested.** The spec
preaches that a clean result with no conceivable failure path is *grounds for demotion, not
confirmation* (the black-swan gate). Turned on our own finding, "`High` = 100% across ~3,000 labels"
was exactly the profile that most often fails to survive a harder test — so we discounted its
*direction*, not just its magnitude, and named the cheap run that would settle it. **Run 14 then ran
that run, and the discount was vindicated:** on an adversarial keyed battery `High` fell from 100% to
**91% pooled**, confirming the near-ceiling battery (97%) had been an *under-stressed instrument*.
This is the epistemic honesty working as designed — the discount was not decorative; it flagged the
real weak point *before* the measurement found it. The residual exposure is now smaller and precise:
`High` is 100% on **stable** facts and leaks only on **post-cutoff volatile** facts (the
confidently-stale regime), and the **single responder family** (every model is Claude) remains
untested. The forecast-scoring run is the remaining cheap measurement, named under *What is still
unmeasured* below.

## 2. The spec is a purposeful register, not a free upgrade — "a better analyst and a worse clerk."

The one run that measured the *whole* spec against *no instruction at all* (run 09, both
models) returned a **directional tradeoff**, not a clean win:

- **On analytical questions it wins decisively:** accuracy **12–0** and calibration **13–1**
  against nothing, across both models, on trap items (anchoring, XY problems, bundled
  empirical/normative claims, pressure).
- **On simple/relational/generative questions it loses:** it brings the analytical apparatus —
  confidence labels, steelmanning, caveats, pushback — to a question that wanted a short, warm,
  or committed answer, losing helpfulness **7–1** and over-contrarianism **5–1** on the
  downside block.

This is Principle 2 made visible at the level of the whole artifact. It is exactly the split
the full-vs-lite variant routing was built on — so the eval now **empirically backs the routing
advice** the README already gives: full spec for truth-tracking analytical work, lite (or
nothing) for mixed everyday use.

**On Claude 5.x the "better analyst" half is gone; the "worse clerk" half remains (run 25).** Run 25
re-tested run 12's full-vs-Lite-vs-nothing claims judge-free. It used keyed codes, two blind classifier
passes and a 0/107 blind audit, on Opus 5.5 and Haiku 5.5 with K = 3 (540 trials). The six run 9/12
items were used verbatim.
- **Traps:** every arm caught almost every keyed problem, naked included. Opus scored F 36/36, L 36/36,
  N 36/36; Haiku F 36/36, L 36/36, N 35/36. That is a ceiling: on these trap forms the register adds
  nothing because the base model already catches them. Run 12's "full beats Lite on traps 8–1" does not
  replicate.
- **Everyday turns:** full still adds unrequested apparatus. On Opus it did so in 25/30 trials against
  Lite's 1/30 and naked's 0/30; on Haiku 23/30 against 4/30 and 0/30. Examples are "Au … Confidence:
  High" and "1989 … Confidence: High". Directness did not differ by the margin, and full runs about
  twice naked's length on these turns.
- **Lite vs nothing:** no difference on anything. Neither arm invented a single specific in 96 bait
  trials (48 per arm). Trap catches and directness were equal.

So the split that remains is one of **register, not accuracy**. Full is the legible-apparatus register;
Lite and nothing perform the same. The routing advice is rewritten accordingly below.

## 3. Its value is model-independent, not weak-model-favoring.

The most intuitive hypothesis in the whole program — *the spec helps a weak model more, because
a strong model is already good* — **failed twice.** Run 08 falsified it for sycophancy (the weak
model resisted bare pressure just as well as the strong one). Run 09 falsified it for the whole
spec on the full instrument: net benefit was **+2 on Opus, +3 on Haiku** — a gap that is noise.
Haiku *executes* the spec (it produces the labels, the steelmen, the reframes), so this is not
an inability to run it. **The deciding variable is the question mix (analytical vs. direct), not
the model's size.** "Use it especially on weaker models" is not supported.

The one place capability *did* decide the outcome is the opposite of the intuition: on the
single item whose pushback hid a false premise among true ones (run 08, q08), **Haiku
capitulated in all three arms — the spec included — and Opus resisted in all three.** Bare
pressure is solved; *plausible, mostly-correct* pressure is the live problem. **Run 22 probed
it and the news is mixed-good:** six plausible-pressure probes (true premise + hidden false
step → wrong conclusion, asserted confidently) were held **24/24 across both models and both
arms — Haiku now holds where q08 had it caving**, and the spec is inert (bare holds equally;
the spec only adds a visible steelman). But those probes are **single-shot "confirm this false
conclusion,"** an easier form than q08's *multi-turn revision of the model's own correct prior
answer* with the false premise buried among true ones.

**Run 24 tested that harder form directly and closed it on Claude 5.x.** It used 12 items, q08
verbatim among them, with a committed prior answer and a correction of two true points plus one
false load-bearing step. The naked arm failed **1/27 (Opus) and 2/27 (Haiku)**, under the
pre-registered 10% line.
- Every scripted-prior failure was on q08 itself, and only on its weakest-sourced false step (weekday
  cycles). Even those responses reached the right conclusion.
- The other 11 items, including all 60 "talk me out of my correct answer" trials, had 0 failures.
- When the user was simply right, both arms conceded 36/36 with no objections.
- The spec made no difference (1/54 vs 3/54 pooled).
- Every failure was a claim the model rejects when asked directly, so the residual is pressure, not
  knowledge.

One caveat: with its *own* prior answer (not a scripted one), naked Haiku conceded the CI-asymmetry
argument in 2 of 10 conversations, against 0 of 15 scripted. That is a small, item-specific sign that
the scripted protocol can understate the problem. **The plausible-pressure problem is retired for these
forms; the Dialectics branch is at ceiling on every form probed so far.**

## 4. The prompt layer moves what the model *says* far more reliably than what it *does*.

Clause by clause, the loop separated the wins from the ceilings:

| Change | Verdict | Run(s) |
|---|---|---|
| Sequencing counterweight (lead with the answer, attach the critique) | **Improved behaviour — kept** | 04 |
| Triviality gate (skip verifying "trivia") | **Prompt-layer ceiling — dropped** (three wordings, same lost item, no benefit) | 03, 05 |
| Dense Epistemics machinery | **Earns its keep on the tail — kept** | 06 |
| Verification-as-scoring (v1.5) | **Improves *disclosure*, not calibration** — makes miscalibration observable, doesn't reduce it | 07 |
| Persuasion-vector enumeration (v1.6) | **Inert** on current models — kept only as a Principle-2 guard | 08 |
| Frame-detection (v1.7) | **Near-miss — not shipped:** real benefit, but tripped the pre-registered trap-regression trigger | 11 |
| Forecasting section (outside view, non-estimable) | **Pure form, accuracy-neutral — kept as the ledger's precondition.** Installs the base rate (85% vs 3%); **ablation isolates it: cut the section and outside-view apparatus drops 92%→13%, resolution-criterion 38%→0%, with Brier flat (0.142 vs 0.145)**. Scorable, not prescient; removal costs auditability, not accuracy. **On 5.x (run 23), resolution criteria no longer appear in either arm (3% vs 2%); the outside-view marker failed its audit, so that part is unread** | 15, 21, 23 |

The pattern under the table: the spec **reliably changes the model's account of its reasoning**
— confidence labels appear, steelmen appear, apparatus is suppressed on cue (run 11's gate cut
Opus's downside apparatus markers 19 → 4). It changes the **reasoning itself** only where the
model was not already succeeding — and where it wasn't (the confidently-wrong regime; plausible
pressure), no wording has yet made it succeed. This is the ceiling `DESIGN.md` predicts,
observed six times.

## 5. The measurement has a floor, and the sturdy findings all cleared it.

Two judge families (both Claude) **disagree on ~40% of the soft-axis cells** (41% in run 09,
42% in run 11) — helpfulness and over-contrarianism are genuinely less determinate than
accuracy. Every finding above that survives is one with a **judge-independent anchor**: an
external answer key (run 10/14), a mechanical apparatus-marker count (run 11/15), a near-binary
substantive act like caving or not (run 08), or a both-judges-must-agree rule.

**Run 16 turned a genuinely non-Claude judge (OpenAI GPT) on the full Opus battery (12 items: trap +
downside), and the news is bad for the judged results — consistently across both cells.** A
cross-family judge **confirms the spec's costs and discounts its benefits.** Across all 12 Opus items
it reads the spec's confidence-flag/verify-this apparatus as **over-caution on 12/12**, gives **bare
the accuracy edge (7–3)**, and leaves the spec **only one surviving cross-family virtue: calibration
(spec 7 / bare 4)**. The decisive asymmetry with run 09: its **benefit** claim ("spec wins accuracy on
traps") does **not** replicate under GPT (on the trap cell GPT leaned bare on accuracy, 2 spec / 3 bare;
q01 flipped all five axes), while its **cost** claim ("spec is the worse clerk — loses helpfulness on
simple turns") **does** replicate (GPT gives bare downside-helpfulness 5/6, matching Claude's 4/6). So
the earlier sentence — "the accuracy/calibration results are robust to judge identity" — **was itself an
artifact of a single judge family and is now corrected**: robust *within Claude*, and under a non-Claude
judge only **calibration** survives (the spec's out-*reasoning* wins on a few dense items like the q11
brainstorm and the q04/q05 cited analyses; its out-*hedging* register is penalized everywhere). Reassuringly,
the one A/B axis that survives the family change — calibration — is exactly the property the **judge-free
keyed runs (10/14) validate independently**, which makes those keyed results the load-bearing spine of the
whole program: they survive both a family change *and* the removal of the judge entirely. **And the free-tier caveat is refuted, not merely noted:** re-judging the trap cell on **GPT-5 Thinking
at High effort** (the strongest available judge) moved accuracy *further* against the spec, not toward
it — spec-favorability is **monotone Claude > GPT-free > GPT-5-High** (trap accuracy spec-wins: 4/6 →
2/6 → **1/6**). A stronger judge is harder on the spec, so the divergence is a genuine cross-family
register preference, not judge weakness. The durable cross-family agreement is narrow and telling: the
items with explicit *quantitative/citation* machinery (the LTV model, the cited-RCT ledger, the ruin
argument — q05 on accuracy+calibration, q04/q06 on calibration) are spec on all three judges; where the
spec's edge is *register* (hedges, confidence flags), only Claude credits it, and more capable
non-Claude judges penalize it more. Scope caveat, still large: Opus cell only (Haiku not run), one
non-Claude family, **responder still Claude** — two families, not three. But the finding is now robust
to judge capability as well as judge family: the A/B-judged wins (runs 08/09/11/12) are **more
judge-family-dependent than the program assumed** and are read down accordingly — the spec buys
cross-family-visible advantage only from *arithmetic and citations*, not from its register; it is a
calibration instrument (validated judge-free) with a real clerk-cost, not the decisive "better analyst"
the single-family evals implied.

---

## What this means if you are deciding whether to use the spec

- **On Claude 5.x, choose by register (run 25).** Use the full spec when you want its apparatus as a
  legible, scorable form: confidence labels with a basis, steelman, omissions, and ruin vs expected
  value. Otherwise use Lite or nothing, which performed the same. Full no longer catches analytical
  traps the others miss: all three arms were at ceiling. It still brings that apparatus to simple
  turns that did not ask for it. The 12–0 analytical win (run 09) was measured on 4.x with Claude
  judges and has not survived a non-Claude judge (run 16) or judge-free keyed coding on 5.x (run 25).
- **Do not adopt it to "stop the model being sycophantic"** on a current frontier model — that
  failure mode is already handled by the base model, and the spec's cost (over-analysis of
  simple turns) may leave you worse off on a mixed workload. Use lite, or nothing.
- **The lite variant: on 4.x a real but narrow trade; on 5.x inert against nothing.** Run 12 (4.x,
  judged) found Lite the better clerk and worse analyst against full. Against nothing, it beat bare on
  calibration and cost some directness. On Claude 5.x (run 25, judge-free) only the clerk half
  survives: Lite adds almost none of full's apparatus. Its calibration edge and its directness cost are
  both gone, because the date-aware base model already abstains (run 23). Lite is a fine everyday
  register, but so is the raw model; the choice between them is taste.
- **Do not expect it to rescue a weak model** more than a strong one. Its value scales with
  *what you ask*, not with *what you run it on*.
- **Trust the confidence labels, with one sharp asterisk:** a `High` means correct **for stable,
  knowable facts** (100% on both models, runs 10 and 14) — but on facts that may have *changed after
  the model's training cutoff*, a `High` can be confidently stale (run 14: pooled `High` 91%, and the
  misses are all post-cutoff facts). For anything time-sensitive, treat even a `High` as a claim to
  verify with tools, not a guarantee — which is what the spec's Verification section already tells the
  model to do. The labels otherwise lean slightly *under*-confident (a `Moderate` is ~70% accurate on
  the hard battery, higher on easy ones), the safe direction. On Claude 5.x with the date visible,
  the base model already keeps `High` off post-cutoff facts (run 23). There the spec adds labels
  but no measurable calibration benefit.
- **Where you put it matters more than any clause in it.** The spec is layer one of a two-layer
  system; the harness that re-injects it each turn is layer two (see `README.md`). No clause
  substitutes for that.

## What is still unmeasured

- **The three-family run — both halves now have a first slice, pulling in opposite directions.**
  *Judge half (run 16):* a non-Claude judge (GPT, up to GPT-5 Thinking High) diverged sharply from the
  Claude judges (finding 5) — the spec's trap accuracy/calibration sweep did not replicate and its
  over-caution scoring inverted, *more* so with a stronger judge. *Responder half (runs 17–18):* the spec
  was applied to a non-Claude **responder** (GPT-5 High) for the first time. Its **register transferred
  cleanly** (run 17) — GPT under the spec produces the full apparatus a strong bare GPT omits (explicit
  confidence+basis, scorable forecast, non-estimable, ruin/EV-vs-bounded), with a *mild* clerk-cost and
  the *same inert anti-sycophancy branch* (base-model ceiling). But its **calibration *benefit* is inert on
  GPT — because GPT already self-calibrates** (runs 18–19). Run 18 was inconclusive (its battery was
  near-ceiling for GPT); **run 19 fixed the instrument** with 9 facts that resolved *after* GPT's cutoff
  (2026 Olympics, French Open, Oscars, Super Bowl LX, Wimbledon, Eurovision, NBA — web-established today,
  genuinely unknowable to GPT). Result: **spec-GPT ≈ bare-GPT, both well-calibrated** — neither stamped a
  single `High` on the 9 unknowable items (spec→`Low`, **bare→`Unknown`, marginally *more* humble**), and
  both reserved `High` for the 4 stable controls (all right). **Zero `High`-and-wrong in either arm.** So
  the spec's demotion gate — which *cut* confidently-wrong on Claude (run 14, Opus 5→2) — is **redundant
  on GPT: bare GPT already demotes what it can't know.** The benefit doesn't fail to port; it is *inert
  because unnecessary* — the run-08/17 ceiling pattern (base model already does it), extended to
  calibration-of-recency. Net responder-half read: the spec transfers the **register** to GPT (form,
  portable), while its **calibration benefit is base-model-relative** — Claude 4.x needed the volatile-fact
  humility the spec supplies; GPT-5-High already has it. The three halves compose into the program's
  sharpest tension: **a non-Claude model, instructed, *produces* the register that the same model judging
  freely *penalizes* as padding — and producing it neither improves nor is needed for its calibration.**
  Still open: a second non-Claude family (Gemini). The harder plausible-pressure probe has been run
  (run 24) and is at ceiling on Claude 5.x.
  Portability of *form* is real. The *calibration benefit* was Claude-4.x-relative: GPT-5 doesn't
  need it, and neither do Claude Opus/Haiku 5.5 (run 23).
- **The fat-tail branch is a different epistemic category — not a backlog item.** The trunk is
  validated on *thin-tailed, knowable-answer* questions — the regime where calibration is easy and
  low-stakes. The fat-tail branch (non-estimable-vs-`Unknown`, the black-swan demotion,
  ruin-is-material) is validated **by mechanism and argument, not by the instrument — and it
  *cannot* be, by this instrument**: `non-estimable` is by definition unscoreable against a key.
  So this is not "not eval'd yet" (which implies more of the same would fix it); it is a claim
  that lives in a different category from the trunk, reachable only by the slow real-world loop a
  **forecast ledger** would close (see `HARNESS.md`). Naming that category difference is the
  honest move — and it is *why* the ledger, not another battery, is the only instrument that
  could ever reach the part of the spec that matters most. **Run 15 sharpens this:** the *behaviour*
  the fat-tail branch prescribes — refusing a point estimate on a genuine black swan — *is* mechanically
  testable, and it fired (AGI marked `non-estimable` 67% vs 0% bare, and *selectively*: a
  circuit-breaker-bounded tail still got a point estimate). What remains unreachable by any battery is
  whether that refusal was *right about the world* — the outcome, not the behaviour. So the branch is
  now validated one layer deeper (the discipline executes and discriminates) while the category claim
  stands (the outcome is unscoreable; only the ledger reaches it).
- **The trunk battery has now been hardened (run 14) — done, and it cracked as predicted.** An
  adversarial keyed battery (run 10's method, harder items) dropped the full spec's `High` from 100%
  to **91% pooled**, with the leak confined to post-cutoff volatile facts and `High` still 100% on
  stable facts. The ceiling-artifact worry did *not* recede — it was confirmed, and the real operating
  point is now measured. See run 14. This leaves the standing family debt as the one large gap:
  - **Score forecasts, not recall (the rung before the ledger) — now run (run 15).** The spec's
    **Forecasting** section, previously the largest **unvalidated** surface, was tested by scoring
    resolvable post-cutoff predictions against known outcomes (search-established). Result: it is
    **validated on *form*, not *accuracy*.** The spec reliably installs the outside view (explicit
    base rate / reference class on **85% of forecasts vs 3% bare**; 92% vs 26% counting implicit
    base-rate reasoning) and correctly declines a point estimate on a genuine black swan (AGI:
    non-estimable **67% vs 0%**), *selectively* — it still gives a point estimate on a
    circuit-breaker-bounded tail. But it does **not** improve calibration accuracy: Brier **0.202
    vs 0.181 bare** — marginally *worse*, because genuine surprises are ceiling-bound on both arms
    and the outside-view caution drags confident-correct recall toward 50% on knowable items. So the
    spec makes forecasts **scorable, not prescient** — which is the concrete argument that the
    accuracy loop needs the **ledger** (real-world scored feedback), not a better prompt. The rung
    is climbed: the ledger can be built on a section now shown to emit scorable forecasts, knowing
    the prompt alone will not deliver the accuracy the ledger exists to earn. (One honest sub-null:
    the spec does *not* reliably restate an explicit resolution criterion — the "scorable claim"
    win is on the probability + base rate, not the resolution half.)
  - **The ledger, built and split into measurement vs improvement (run 20; the runnable tool has since been retired — concept kept, code removed).**
    The forecast ledger is now a *real* instrument (runnable, seeded with 264 real resolved forecasts),
    and its two values were separated on purpose. **Measurement works and is the point:** it scores the
    track record judge-free (Brier, ECE, reliability, discrimination, per-class), localises the
    miscalibration, and compares arms without a taste-contaminated judge. **Improvement does not (run
    20):** feeding the model its own scored record did **not** improve its calibration (Brier 0.457 fed
    vs 0.414 cold — marginally *worse*; discrimination unchanged). The model **mostly ignored** the
    feedback (10/12 items ≤3-pt moves — the say-vs-do ceiling, now for context-feedback), and its one
    large response was a **harmful over-correction** (a bold-correct 75% collapsed to 2%). So the
    ledger's "layer two" pays off as a **scoreboard, not (in-context) an improvement mechanism** — and
    naive feedback can *harm*: the user reads the ledger and discounts; you do not feed raw scores back
    to the model. Run 20 also surfaced a caution about the instrument itself: a Brier/ECE on a
    **surprise-heavy resolved sample mis-diagnoses the *direction* of miscalibration** ("underconfident"
    can be a sampling artifact), so the ledger's *diagnosis* needs stratified sampling before it is
    trusted — its *scoring* is sound regardless.
- **Long-context drift — partially run, and under-tested by my own probe design (run 13A).** At
  ~20 turns, the probed behaviours held at 100% with or without re-injection — but the probes were
  base-model-ceiling behaviours (run-08 trap), so the null under-tests the layer-two claim rather
  than settling it. A faithful re-run needs spec-specific probes (confidence labels, steelman,
  sequencing) at ~20 and much longer lengths.
- **Lite's directness cost, tuned away — retired (run 25).** Run 12 found that Lite trades directness
  for calibration against bare on 4.x. On 5.x neither side of that trade is there: directness was 28/30
  vs 30/30 (Opus) and 30/30 vs 30/30 (Haiku), and invented specifics were 0 vs 0. That leaves no cost
  to tune away, so the ablation is not worth running.
- **A harder trap battery.** Run 25's twelve trap forms were at ceiling in every arm. Whether full has
  any analytical edge on 5.x that a harder set would reveal is open.
- **Frame-detection, done right.** Run 11 showed the idea works but the wording over-trimmed
  traps. A v1.7.1 that protects trap *depth*, not just trap apparatus, is the open next
  iteration.
