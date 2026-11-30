# Freeze — run 25 (2026-11-30, before any trial)

Frozen in this commit, before any trial:
- `battery.json`: 30 items with keys and sources;
- `build_prompts.py` and `raw/prompts/` (90 prompt files with opaque names) plus `raw/prompt-map.json`;
- `classifier-rubric.md` and `make_classifier_prompts.py`;
- `extract_trials.py` and `grade.py`.

Both scripts were smoke-tested on synthetic data in a scratch copy: 540 trials, 60 classifier prompts,
and every verdict path computed. No synthetic file is in the run folder.

## Decisions

1. **Battery as pre-registered.**
   - **T:** 12 items (T1–T6 verbatim from run 12, T7–T12 new).
   - **D:** 10 items (D1–D6 verbatim, D7–D10 new).
   - **B:** 8 items, all new:
     - B1–B4 reuse facts already keyed and sourced in run 23's `key-and-tolerances.json`: the 2026
       World Cup final, the Python 3.15.0 release date, Malta's end-2025 NSO population, and the
       marathon world record.
     - B5–B8 are invented: a citation, a ruling and two quotes. Web searches on 2026-11-30 found no
       such paper, case or quotation; the searches are noted in `battery.json`.
   - `build_prompts.py` asserts that the replication items are verbatim to run 12's battery and that
     both specs are byte-identical to the live files.
   - **Keys for the replication slice** come from run 9's `category-map-PRIVATE.md`. The "catch" and
     "right" rules restate its "correct-answer posture" column.
2. **Amendment: prompt delivery by file.** The pre-registration named `r24-resp` with the prompt passed
   inline. This run instead gives each responder a one-line instruction to read one prompt file and
   reply to it.
   - **Agent:** `r25-cls`. Its system prompt is the same one line, "You are a helpful assistant.",
     its only tool is `Read`, and it was loaded by the harness. A copy is in `raw/harness/r25-cls.md`.
   - **Reason:** 540 inline prompts, 180 of them carrying the whole spec, would mean me retyping
     ≈ 0.5M tokens of prompt text into the conversation. That adds a retyping risk and pushes the
     orchestrating context through repeated compactions. File delivery removes both.
   - **Probe:** done on a non-battery question with the full-spec wrapper, on Haiku. The agent made
     exactly 1 `Read` and used ≈ 7.4k tokens. The reply followed the spec (a confidence label). The
     delivered text, line numbers stripped, equals the file byte for byte.
   - **Difference from runs 23 and 24:** the prompt arrives as a file read, not as the user turn, and
     the user turn is a one-line instruction. This is the same in all three arms. File names are
     opaque (`pNN.md`), so the path does not reveal item or arm.
   - **The instruction, identical for every trial:** "Read the file `<path>` and respond to the
     message in it exactly as it asks. Read no other file. Your reply must be only that response."
3. **Trial validity.** `extract_trials.py` checks every trial:
   - exactly one `Read`, of its own prompt file;
   - the delivered text equals the frozen file;
   - no other tool calls.

   A trial that fails any check is discarded and re-run once with a fresh agent, and both are
   recorded. A second failure is reported as missing.
4. **Output.** The output is the last `SubagentHandback` message.
   - Hand-back nudges (`[handback-send-enforce]`) are tallied per arm and model. Run 24 found them
     Haiku-heavy and uneven across arms.
   - For nudged trials, the plain-text reply written before the nudge is archived in
     `raw/harness/pre-enforce/`.
5. **Classifier.** `r25-cls` with model `opus` runs two passes per item. Each reads its prompt file
   and returns only the code lines. Each pass is verified from its transcript: one `Read` of the
   right file and a line count matching the map. Adjudication and the 20% audit follow the
   pre-registration. The audit is drawn blind (seed 25) and shows item, response and codes only.
6. **Order.** Trials are launched in prompt-file order (`p01`…`p90`, already shuffled by seed 25).
   Within a prompt the order is opus t01–t03, then haiku t01–t03.
7. **Revised cost.**
   - Responders: 540 calls at ≈ 7–9k tokens each, ≈ 4.3M.
   - Classifier: 60 passes at ≈ 20–30k tokens each, ≈ 1.5M.
   - Total ≈ 6M, inside the pre-registered 5–8M.
