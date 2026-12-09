# Analysis timeline (after the test slice)

The stages of the analysis after the test slice finished on 19 Nov 2026, in the order they were done. Each stage is one commit.
The test slice itself is recorded in [`test-timeline.md`](test-timeline.md).

## 2026-12-09: laptop timing of RQ2/RQ3 added (RQ4, cost)

**What was added**
- `harness/laptop_timing.py` and `harness/runs/laptop-timing/`, run on Rahul's MacBook Pro (Apple M5 Pro, 24 GB, macOS 27.2.1, Ollama 0.40.14) from 8 Dec 19:20 to 9 Dec 13:26.
- Sample: the first 4 test requirements of each project, 12 in all, 240 candidate pairs. Every frozen test configuration of both models: all prompts, plus claim verification of the baseline and of the best prompt.
- 3,558 distinct answers, all asked fresh on the laptop, 5.2 hours of model time.

**Checks (all passed)**
- The harness files used on the laptop have the same SHA-256 hashes as the files in this repository at commit `0c70cf9`.
- Same model files as on Colab (digests `9ec8897f747e` for Qwen, `46e0c10c039e` for Llama), one request at a time, model fully on the GPU, mains power, Low Power Mode off, at every one of the 41 steps.
- No call included model loading. 11 answers reached the 4,096-token answer limit.

**Time per requirement** (median, with the middle half of the values in brackets)

| Model | Prompt only | With verification | What verification adds |
|---|---|---|---|
| Qwen, baseline | 114.0 s (85.8–129.9 s) | 145.3 s (99.0–183.2 s) | +27% |
| Qwen, examples (best) | 122.1 s (115.2–149.1 s) | 144.1 s (131.1–192.2 s) | +18% |
| Llama, baseline | 139.1 s (94.7–179.6 s) | 267.1 s (223.5–302.6 s) | +92% |
| Llama, definition+summary (best) | 128.1 s (114.9–140.5 s) | 212.3 s (172.6–236.9 s) | +66% |

**Laptop compared with Colab, on the same 240 pairs**

| | Qwen | Llama |
|---|---|---|
| Time per question, median over all prompts | 4.8 s vs 3.9 s (laptop 22% slower) | 5.2 s vs 4.9 s (laptop 5% slower) |
| Same yes/no decision as on Colab | 96–99% per prompt | 77–92% per prompt |

**What it shows**
- One prompt needs about 2 minutes per requirement on a laptop (100–139 s median over all prompts and both models). The full test slice of 205 requirements would take about 7 hours with Qwen's best prompt.
- Verification costs little for Qwen (+18–27%), because Qwen accepts few links (29 and 21 links on the 12 requirements). It nearly doubles the time for Llama (+66–92%), because Llama accepts many more (197 and 101 links), and every accepted link is checked.
- Since verification did not raise F1 on the test slice (RQ3), its extra time buys higher precision only.
- Llama's answers change more between machines than Qwen's (77–92% vs 96–99% same decisions), as in RQ1. This goes into the threats to validity.

## 2026-12-09: RQ3, verification within the same prompt, and links without claims

**What was done** (decided on 9 Dec; both use the saved results, no new model calls)
- New script `harness/extra_tests.py`, which reuses the test code of `analyze.py`.
- Verification within the same prompt: per model, baseline vs baseline + verification, and best prompt vs best prompt + verification. Two-sided Wilcoxon on the F1 of each requirement (n = 183 requirements with gold links), Holm over the 2 comparisons of each model. This is a separate group of tests; the frozen tests against the baseline are unchanged.
- Exploratory: the frozen rule removes a link for which the model gave no claims. Here those links are kept instead (τ = 0.2), to see how much of the recall loss comes only from missing claims. No test, numbers only.

**Verification within the same prompt**

| Model | Comparison | Requirements that changed | Average F1 without → with | Mean change in F1 per requirement | p | p (Holm) | Effect size r |
|---|---|---|---|---|---|---|---|
| Qwen | baseline | 92 of 183 | 0.249 → 0.220 | −0.027 | 0.0032 | 0.0032 | −0.35 |
| Qwen | examples (best) | 96 of 183 | 0.322 → 0.279 | −0.041 | 0.00014 | 0.00029 | −0.45 |
| Llama | baseline | 140 of 183 | 0.260 → 0.238 | −0.025 | 0.012 | 0.012 | −0.24 |
| Llama | definition+summary (best) | 108 of 183 | 0.312 → 0.280 | −0.038 | 0.0000044 | 0.0000088 | −0.51 |

The raw p-values of the two baseline rows are the same as in the frozen tests (`test-comparisons-<model>.json`); only the Holm correction differs, because the group is smaller.

**Links without claims kept** (plain average over the three projects; P / R / F1)

| Model | Prompt | Accepted links checked | Without claims | Of these, correct | No verification | Frozen rule (removed) | Kept instead |
|---|---|---|---|---|---|---|---|
| Qwen | baseline | 720 | 157 (all an empty list) | 36 | 0.404 / 0.222 / 0.249 | 0.491 / 0.171 / 0.220 | 0.424 / 0.195 / 0.234 |
| Qwen | examples | 552 | 87 (all an empty list) | 18 | 0.570 / 0.275 / 0.322 | 0.637 / 0.209 / 0.279 | 0.587 / 0.227 / 0.285 |
| Llama | baseline | 3,162 | 1 (answer not valid JSON) | 0 | 0.205 / 0.467 / 0.260 | 0.209 / 0.383 / 0.238 | 0.209 / 0.383 / 0.238 |
| Llama | definition+summary | 1,440 | 0 | 0 | 0.316 / 0.372 / 0.312 | 0.328 / 0.307 / 0.280 | 0.328 / 0.307 / 0.280 |

**What it shows**
- Verification makes F1 significantly worse within every prompt of both models, including each model's best prompt. The 2×2 is now complete: verification raises precision but loses more recall, with or without prompt enrichment.
- For Qwen, missing claims explain part of the recall loss: about half for the baseline (0.024 of 0.051) and about a quarter for examples (0.019 of 0.067). Even with those links kept, F1 stays below the unverified prompt.
- For Llama, missing claims explain none of it: Llama gave claims for every link but one, so its recall loss comes from claims that the check judged not supported or that cite identifiers not found in the file. The RQ4 error coding looks at these cases.

## 2026-12-09: RQ4, what the missing answer tag costs, for every configuration

**What was done** (no new model calls)
- New script `harness/missing_tag_cost.py`. For every test configuration (11 prompt runs, 4,100 answers each) it counts the answers without the `<trace>` tag, sorts them by how they state the decision, and scores the run with LiSSA's strict rule and with readings that take the decision from such answers.
- First version miscounted: it indexed the answers by their saved-answer key, and 60 candidate pairs share a key with another pair (identical prompt text), so a few answers were dropped. Fixed before any result was used; the counts now match a direct count of `decisions.csv`.

**Found while checking the counts**
- All of Qwen's answers without the tag start with "Yes" or "No", so the tolerant rule (fixed on dev) reads every one.
- None of Llama's do. Reading them showed that Llama almost always ends with a line `<yes>` or `<no>`, i.e. the tag without the word "trace" (626 of the 635 baseline answers without the tag that were not cut off).
- So a second reading, "start or end", was added: it also takes a yes or no that stands alone on the last line. It was added after reading the test answers, so it only describes this error and is not used to choose or test anything.

**Results** (plain average F1 over the three projects)

| Model | Prompt | No tag | Strict | Tolerant (start) | Start or end | Links added by start or end (correct) |
|---|---|---|---|---|---|---|
| Qwen | baseline | 2,684 (65%) | 0.249 | 0.350 | 0.350 | 195 (132) |
| Qwen | definition | 3,086 (75%) | 0.199 | 0.338 | 0.338 | 149 (114) |
| Qwen | summary | 3,099 (76%) | 0.220 | 0.350 | 0.350 | 307 (176) |
| Qwen | project | 3,222 (79%) | 0.213 | 0.361 | 0.361 | 258 (165) |
| Qwen | examples | 1,869 (46%) | 0.322 | 0.323 | 0.323 | 1 (1) |
| Llama | baseline | 682 (17%) | 0.260 | 0.260 | 0.265 | 157 (28) |
| Llama | definition | 198 (5%) | 0.313 | 0.313 | 0.313 | 15 (2) |
| Llama | summary | 1,037 (25%) | 0.257 | 0.257 | 0.267 | 221 (45) |
| Llama | project | 316 (8%) | 0.254 | 0.255 | 0.261 | 147 (23) |
| Llama | examples | 1 (0%) | 0.158 | 0.158 | 0.158 | 0 (0) |
| Llama | definition+summary | 295 (7%) | 0.312 | 0.312 | 0.314 | 16 (6) |

Answers cut off at the 4,096-token limit: none for Qwen; 28–47 per prompt for Llama (1 with examples).
For the verification runs, the links these readings would add were never verified, so only their number is reported (`test-missing-tag.md`).

**What it shows**
- For Qwen, the missing tag is the largest single error: it costs 0.10–0.15 average F1 for every prompt without examples. Read tolerantly, Qwen's plain baseline (0.350) is level with GPT-4o (0.352) on the same requirements.
- Qwen's large RQ2 gain from examples (0.249 → 0.322 strict) is therefore mostly a format effect: the examples show the tag, Qwen then keeps to the format, and read tolerantly the examples prompt even scores lower than the baseline (0.323 vs 0.350).
- When Qwen writes no tag, it mostly says "No" (90–100% of those answers). But its untagged "Yes" answers are right more often than its tagged ones: 57–77% of them are correct links, against 30–47% of its tagged "yes" answers. The strict rule throws away Qwen's most reliable links.
- For Llama, the missing tag costs little (at most 0.010 F1): its hidden "yes" decisions are mostly wrong (13–38% correct, about as often as its tagged "yes" answers, 17–30%).
- This finding only explains the strict results. All RQ1–RQ3 results stay on LiSSA's strict rule, as the proposal fixes.

## 2026-12-09: RQ4, error sample drawn and codebook version 1

**What was done** (no new model calls)
- New script `harness/error_sample.py`. Errors come from each model's best prompt (Qwen `examples`, Llama `definition+summary`) with verification at τ = 0.2, strict parsing, test slice. Only accepted links can be verified, so there are three groups:
  - **K, false link kept:** accepted, not a gold link, kept by verification;
  - **R, false link removed:** accepted, not a gold link, removed by verification;
  - **L, correct link lost:** accepted, a gold link, removed by verification.
- Sample: 50 errors per model, 17 from K, 17 from R and 16 from L, drawn at random with seed 5187 (the seed of the dev/test split). Every group was large enough, so no group needed filling.

| Model | K (false kept) | R (false removed) | L (correct lost) | Drawn |
|---|---|---|---|---|
| Qwen, examples | 145 | 149 | 76 | 17 / 17 / 16 |
| Llama, definition+summary | 776 | 239 | 103 | 17 / 17 / 16 |

- One evidence sheet per error (`harness/runs/rq4-errors/test/sheets-<model>.md`): the requirement, the gold links of the requirement, the code file's outline (and the code itself when the outline is short), the model's answer, and every claim with its verdict and the code the checker was shown.
- **Codebook version 1** (`harness/runs/rq4-errors/codebook.md`), built from a pilot of 20 dev-slice errors (`harness/runs/rq4-errors/pilot-dev/`), starting from the proposal's list of codes. Question A (groups K and R): why did the model accept a false link? Question B (group L): why did verification remove a correct link? Next: both coders code the pilot, the codebook is corrected where they disagree, and then it is frozen before anyone codes the test sample.

**Cited names in all claims** (`harness/runs/rq4-errors/test/names.md`; counted, no judgement needed)

| Run | Claims | Name check failed: a local variable, parameter or other word used in the file | Name check failed: an expression or call | Name check failed: invented (found nowhere) | Class name checked against its constructor only |
|---|---|---|---|---|---|
| Qwen baseline | 2,803 | 19% | 5% | 0.1% | 8% |
| Qwen examples | 2,315 | 21% | 6% | 0.2% | 7% |
| Llama baseline | 15,777 | 18% | 20% | 0.5% | 5% |
| Llama definition+summary | 7,184 | 19% | 25% | 0.5% | 4% |

**What it shows**
- The proposal expected "invented identifiers". They are rare (at most 0.5% of claims). The models cite real code, but often not a declared class, method or field: 24–44% of all claims fail the name check because they cite a local variable, a parameter or a whole expression (for example `mR.insertJustify(justify, absence)`). Llama also cites an empty name in 1–2% of claims.
- 4–8% of claims cite a class name, and the checker is then shown only that class's constructor (the code looks up methods and constructors of that name before the class itself). Of these claims, 23–25% are supported for Qwen and 54–62% for Llama.

## 2026-12-09: RQ4, pilot coded by both coders; codebook frozen (version 2)

**What was done**
- Coder A and coder B each coded the 20 pilot errors (dev slice) with codebook version 1. Coder B worked only from the codebook and the evidence sheets and never saw coder A's codes.
- Agreement: the same main code for all 20 errors; Cohen's κ = 1.00 (`harness/runs/rq4-errors/pilot-dev/agreement.md`).
- Coder B noted 8 places where the codebook left room for doubt (`pilot-dev/coder-b-notes.md`), for example whether a data-access class used by many features counts as infrastructure, and whether to judge the file or the model's stated reason. Each became a rule in **codebook version 2**. No code was added, removed or renamed.
- Version 2 is frozen with this commit, before any test error is coded.

**Pilot codes** (both coders)

| Question | Codes |
|---|---|
| A: why the model accepted a false link (14 errors) | probably a missing gold link 7, infrastructure or test code 3, same object but another feature 2, no real connection 2 |
| B: why verification removed a correct link (6 errors) | cited something that is not a declared name 5, no claims 1 |

The pilot only shapes the codebook; its counts are not RQ4 results (the dev slice was used to make choices).

## 2026-12-09: RQ4, test errors coded by both coders; agreement

**What was done**
- Coder A and coder B each coded all 100 test errors (50 per model) with the frozen codebook version 2: one main code, a one-sentence reason and `sure` or `unsure` per error.
- Coder B worked in four parts of 25 errors, each from the codebook and that part's evidence sheets only, and never saw coder A's codes. Coder A finished and saved all 100 codes before opening coder B's label files.
- One exception, kept in the record: coder B's short summary notes, which named codes for 20 errors coder A had not coded yet, reached coder A before coder A coded them. They are listed in `harness/runs/rq4-errors/test/notes-seen-first.txt`, and agreement is reported with and without them.
- `harness/error_sample.py agree` now adds that row when `notes-seen-first.txt` exists. The pilot's agreement file comes out unchanged.

**Agreement** (`harness/runs/rq4-errors/test/agreement.md`)

| Errors | n | Same code | Cohen's κ |
|---|---|---|---|
| All | 100 | 95% | 0.94 |
| False links (question A) | 68 | 93% | 0.90 |
| Correct links lost (question B) | 32 | 100% | 1.00 |
| Qwen | 50 | 92% | 0.90 |
| Llama | 50 | 98% | 0.97 |
| All, without the 20 whose notes coder A read first | 80 | 95% | 0.94 |

**What it shows**
- Agreement is almost perfect (κ above 0.8). Leaving out the 20 errors whose notes coder A saw first does not change κ (0.94 both ways), so those notes did not drive the agreement.
- Where both coders were `sure` (72 errors), they gave the same code every time. All 5 differences involve at least one `unsure` code, and all are on question A, between neighbouring codes: same object (A3) against no real connection (A4) four times, and A3 against probably a missing gold link (A2) once.
- Question B needs almost no judgement in this sample: in 28 of 32 lost links most claims failed the name check, which is read straight from the verdict.

## 2026-12-09: RQ4, final codes and what they show

**What was done**
- The 5 differences were settled with the codebook rule that "the same object" means the object of the requirement's main action: 3 in coder B's favour (QW-K01, QW-K09, QW-R02 → A4), 2 in coder A's (QW-K17 → A3, LL-R12 → A4). Reasons per error: `harness/runs/rq4-errors/test/coder-b-notes.md`; final code per error: `labels-final.csv`.
- `python3 harness/error_sample.py results --out harness/runs/rq4-errors/test` counts the final codes (`results.md`).

**Final codes** (Qwen / Llama; 16–17 errors per model and group)

| Code | False link kept | False link removed | Correct link lost |
|---|---|---|---|
| A4, no real connection | 3 / 9 | 6 / 6 | |
| A3, same object, other feature | 6 / 5 | 5 / 5 | |
| A2, probably a missing gold link | 7 / 2 | 2 / 1 | |
| A1, infrastructure or test code | 1 / 1 | 4 / 5 | |
| B2, cited something that is not a declared name | | | 12 / 16 |
| B1, no claims | | | 3 / 0 |
| B4, claim says more than the code shows | | | 1 / 0 |

**What it shows**
- Correct links are lost at the name check (no LLM), not at the LLM check: 28 of 32. The cited names are mostly real local variables or expressions; invented names are at most 0.5% of all claims (`names.md`). A looser name check (also accepting names used inside the file) is the obvious change to try; whether the LLM check would then support those claims is untested.
- Qwen's kept false links are mostly near misses (13 of 17 are A2 or A3). Llama's are mostly links with no real connection (9 of 17 are A4): its claims state true but unrelated facts about the file, which the LLM check supports (e.g. LL-K04, all 5 claims supported).
- Verification removes general code more than it keeps it (A1: 9 removed, 2 kept), and keeps probable gold gaps more than it removes them (A2: 9 kept, 3 removed).
- 12 of 68 false links are probably missing gold links (both coders sure for 5), so part of the measured precision loss is not a real error.
- The proposal's start codes map onto the codebook (word overlap → A4, helper class → A1, gold gap → A2); invented identifiers are rare and input cut short cannot reach the sample. A3 and B2 are new codes.
