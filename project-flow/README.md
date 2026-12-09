# Project flow

Where the project stands, what comes next, and how each step is done.
Last updated: 9 December 2026 (test slice, laptop timing and RQ4 error coding done; report next).

## 1. The pipeline

```mermaid
flowchart LR
    A[Requirements and code<br/>SMOS, eTour, iTrust] --> B[Retrieval<br/>bge-m3, top 20 files<br/>per requirement]
    B --> C[LLM: linked or not?<br/>LiSSA's prompt = RQ1<br/>enriched prompts = RQ2]
    C --> D[Accepted links]
    D --> E[Claim verification<br/>RQ3]
    D --> F[Evaluation<br/>P, R, F1, F2, Wilcoxon]
    E --> F
    F --> G[Errors and runtime<br/>RQ4]
```

- Steps A–D are LiSSA itself (RQ1). RQ2 changes only the prompt in C; RQ3 adds E. Links are scored with and without E.
- Requirements are split per project into 20% **dev** (choices are made here) and 80% **test** (reported once, after freezing).

## 2. Where we are

| Stage | Status | Evidence |
|---|---|---|
| Data, LiSSA build, Ollama setup | Done | `rq1-report.md`, "Validity checks" |
| Harness reproduces LiSSA exactly | Done | `harness/data/check_rq1.md`: ALL CHECKS PASSED |
| RQ1 on Rahul's laptop (both models, KISS, chain-of-thought, retrieval only): **main result** | Done 17 Nov | `LiSSA-RATLR-V2/lissa/results-local/rq1-laptop/` |
| RQ1 on Colab L4: second run; RQ2/RQ3 use its candidate pairs | Done 15 Nov 13:32 UTC | `LiSSA-RATLR-V2/lissa/results-local/rq1/` |
| RQ1 runs compared; laptop time per requirement for LiSSA's prompts | Done 18 Nov | `reports/rq1-laptop-vs-colab.md`, `rq1-laptop/timing.md` |
| Dev split and frozen prompt texts | Done 14 Nov | `harness/data/split.json`, `harness/prompts/` |
| RQ2/RQ3 dev passes (pipeline v2) | Done 16 Nov 11:26 UTC | `harness/runs/pipeline-dev.log` (summary at the end) |
| — Both models: baseline + 4 variants, round-2 combination | Done | `harness/runs/*__dev/metrics.md` |
| — Repeatability check | Done | NOISE lines in the log |
| — Claim verification on dev, τ choice (0.2) | Done | `harness/runs/*__dev/verify-strict/` |
| Freeze of the dev choices | Done 16 Nov, committed before any test call | `harness/FROZEN.md` |
| Test slice (both models, every configuration, Wilcoxon tests) | Done 19 Nov 21:43 UTC | `harness/runs/*__test/`, `harness/runs/test-comparisons-<model>.json`, `reports/test-timeline.md` |
| RQ4 laptop timing of RQ2/RQ3 (run on Rahul's MacBook Pro) | Done 9 Dec | `harness/runs/laptop-timing/timing.md` |
| RQ4 missing-tag cost, extra RQ3 tests | Done 9 Dec | `harness/runs/test-missing-tag.md`, `harness/runs/test-within-prompt.json`, `harness/runs/test-no-claims-keep.json` |
| RQ4 error coding (100 test errors, two coders, κ = 0.94) | Done 9 Dec | `harness/runs/rq4-errors/` |
| Final report | Not started | |

Dev results (strict average F1; GPT-4o 0.385): best prompt Qwen `examples` 0.308, Llama `definition+summary` 0.316; verification lowered F1 at every τ. Details: [`reports/progress-report.md`](../reports/progress-report.md), section 3.

Steps 1–7 below are done; step 8 (the report) is next. The test slice (step 3) ran with `colab/lissa_pipeline_test.sh`, in four Colab sessions (17–19 Nov). Test results (strict average F1; GPT-4o 0.352 on the same requirements): Qwen `examples` 0.322, Llama `definition+summary` 0.312; verification lowered F1 for both models.

## 3. What's next, and how

### Step 1. Finish the dev passes (automatic)

- **What:** the pipeline continues by itself in Colab. An hourly check reads its log from Google Drive and resumes it if the session ends.
- **Done when:** the log ends with `ROUND 2 DEV DONE`, followed by a summary per model compared with GPT-4o's dev F1 (0.385; 0.385–0.394 over LiSSA's three seeds).
- **Then:** shut down the Colab runtime so it stops using compute units.

### Step 2. Freeze the dev choices (both of us, about 16 Nov)

The rules were fixed before any result was seen:

| Choice | Rule |
|---|---|
| Best prompt per model | Highest average F1 on dev with strict parsing, among the baseline, the four variants and the round-2 combination |
| τ | Highest average F1 of the baseline's dev verification, from {0.2, 0.4, 0.6, 0.8, 1.0} |
| Parsing | Strict (LiSSA's rule) for every choice and result, as the proposal says ("exactly as LiSSA does"). Tolerant only in RQ4 (step 6) |
| Verification details | "Unclear" counts as not supported; a link without claims has share 0 |
| Unlinked requirements | Left out of the Wilcoxon tests |

- **How:** write `harness/FROZEN.md` with the chosen prompt per model, τ, the date, and the SHA-256 hashes of the prompt files, `split.json` and the harness code. Commit it **before** any test-slice call.
- **Done when:** both of us have approved `FROZEN.md`.

### Step 3. Run the test slice once (Colab, about 17–21 Nov)

- **What runs, per model:**
  - classification: baseline, the four variants, and the combination if it is the best prompt;
  - verification: baseline and best prompt (for the 2×2).
- **Size:** 205 requirements × 20 = 4,100 pairs per configuration, about 4 times dev. Estimate: **80–90 L4 hours**, about 4 Colab sessions, about 155–175 compute units.
- **How:**
  - A test version of `colab/lissa_pipeline2.sh` runs the slice in chunks of requirements, using `run.py --slice test --limit N` with N = 10, 20, 30, … The answers are saved, so each larger N only asks about the new requirements.
  - Within a chunk, every configuration runs on the same requirements, so all answers for a given requirement come from the same session. The Wilcoxon tests compare exactly these per-requirement pairs.
  - Try it first on a laptop with `--dry-run` and a 2-requirement chunk.
- **Done when:** every configuration has `decisions.csv` and, where planned, `verify-strict/metrics.json` for the full test slice.

### Step 4. Statistics and tables (Rahul leads, by 28 Nov)

```bash
python3 harness/analyze.py --parser strict test harness/runs/baseline__<model>__colab-l4__test \
    harness/runs/<variant>__<model>__colab-l4__test ... "harness/runs/<best>__<model>__colab-l4__test@tau=<τ>"
```

- Two-sided Wilcoxon signed-rank test on per-requirement F1, α = 0.05, Holm-corrected; effect size reported.
- Tables: P, R, F1, F2 per project and averages, for every configuration on test, all with strict parsing (LiSSA's rule).

### Step 5. RQ1, final tables (both)

- **Decided (18 Nov):** Rahul's laptop run is the main result, as the proposal planned; the Colab run is the second run.
- **Done:** the two runs are compared in `reports/rq1-laptop-vs-colab.md` (`python3 reports/compare_rq1_runs.py`): average F1 within 0.008; 98–99% of candidate pairs shared. This is our measured run-to-run variability across hardware.
- **In the report:** RQ1 ran on the laptop (Ollama 0.40.14); RQ2/RQ3 ran on Colab (Ollama 0.40.2) with the Colab run's candidate pairs. On the test slice, LiSSA's chain-of-thought prompt with Qwen scores 0.250 in both RQ1 runs and 0.249 as the RQ2/RQ3 baseline.

### Step 6. RQ4, errors (done 9 Dec)

- **Done:** codebook frozen after a 20-error pilot on dev (both coders gave the same code to all 20). Then 100 test errors (per model 17 false links kept, 17 removed, 16 correct links lost; seed 5187) were coded independently by coder A and coder B: same code for 95, Cohen's κ = 0.94; the 5 differences were settled with the codebook's rules. All 100 were coded independently instead of 20 together and 80 independently. Who coded each pass must be stated as it was done (`reports/proposal-compliance.md`, section 2.6). Results: `results/README.md`, "RQ4, error types".

The plan, as written before the coding:


- **Sample:** from the best test configuration before and after verification, three pools: false links kept, false links removed, correct links lost. About 33 per pool, drawn with a fixed seed. If a pool is small, code all of it and fill from the others (up to 100).
- **Coding:** start codes: lexical overlap only, interface or helper class, invented identifier, gold-standard gap, input cut short, **missing answer tag**. Code 20 together, then 80 independently. Report Cohen's κ. A first codebook can be drafted from dev errors only.
- **Missing answer tag (counted, not sampled):** for every configuration, count the answers without the `<trace>` tag, and score the same answers once more with the tolerant rule (`--parser tolerant`). The difference from the strict F1 is what this error type costs. This is the **only** place tolerant scores appear, because the proposal fixes all other scoring to LiSSA's rule.

### Step 7. RQ4, runtime on a laptop (done 9 Dec)

- **Done:** `harness/laptop_timing.py` ran every frozen test configuration on the first 4 test requirements of each project (12 requirements, 240 pairs) on Rahul's MacBook Pro, 8–9 Dec, Ollama 0.40.14, every answer asked fresh. Results: `harness/runs/laptop-timing/timing.md` (e.g. Qwen `examples` 122 s per requirement, 144 s with verification; Llama `definition+summary` 128 s, 212 s with verification).

The plan, as written before the run:

- **Sample:** about 10 requirements per configuration, stratified by project, fresh calls on the M5 Pro, both models, plus verification of their accepted links. About 6 hours, overnight.
- **How:** `run.py` and `verify.py` with `--limit` on Rahul's Mac. Answers are saved per chip, so the Mac makes its own fresh calls.
- **Report:** time per requirement, median and IQR, without model loading and saved answers. Tokens per requirement come from the saved Colab answers.
- **Already done for LiSSA's own prompts:** `python3 reports/rq1_laptop_timing.py` reads the time-stamped logs of the laptop RQ1 run and writes `rq1-laptop/timing.md` (e.g. Qwen chain-of-thought 4.7 s per question, 114 s per requirement). Rahul should keep Ollama 0.40.14 for the sample, so all laptop timings come from one version.

### Step 8. Report (both, by mid-December; hard deadline 21 Dec)

- 6–8 pages plus references, empirical SE reporting style; the code is submitted with it.
- **Writing split, as in the proposal:** Prabhjot writes the approach and results; Rahul writes the data, evaluation method and threats to validity; both edit everything.
- Use [`reports/proposal-compliance.md`](../reports/proposal-compliance.md) for the setup and threats wording.

## 4. Timeline

| Dates | Step | Proposal milestone |
|---|---|---|
| 14–15 Nov | RQ1 on Colab (second run, done) | RQ1 by Nov 14 |
| 12–17 Nov | RQ1 on Rahul's laptop (main run, done) | three days late; RQ2/RQ3 did not wait for it |
| 15–16 Nov | Dev passes (done) | |
| 16 Nov | Freeze dev choices (done) | |
| 17–19 Nov | Test slice (done 19 Nov) | RQ2–RQ3 by Nov 28 |
| 20 Nov–9 Dec | Statistics and tables (done 19 Nov); laptop timing sample (done 9 Dec) | |
| 9 Dec | RQ4 error coding, κ, missing-tag cost (done; four days later than planned) | Analysis by Dec 5 |
| 11–19 Dec | Report writing, code package | Report by mid-December |
| 21 Dec | Hard deadline (late reports get no credit) | |

## 5. Rules that must not change

- No test-slice result is looked at before the dev choices are frozen and committed.
- Every RQ1–RQ3 result is scored with LiSSA's strict rule; tolerant scores appear only in RQ4.
- Same models (digests in `run.json`), Ollama 0.40.2 on Colab (0.40.14 on the laptop), temperature 0, seed 133742243, context 16,384, answers capped at 4,096 tokens.
- bge-m3 embeddings only; the top-20 candidates from the Colab RQ1 run (`harness/data/candidates-rq1.json`).
- One request at a time on the GPU (`OLLAMA_NUM_PARALLEL=1`); no other speed-ups that change run conditions.
- Answers from different chips are never mixed in one run.
- Every configuration tried on dev is listed in the report.

## 6. Risks and what we do about them

| Risk | What we do |
|---|---|
| Colab ends a session after 24 hours | The pipeline saves to Drive every 2 minutes and skips finished steps. Resume: open the notebook with an L4 runtime, run cells 1–4, the hash-check cell, then `!bash /content/drive/MyDrive/lissa_start2.sh` (details in [`colab/README.md`](../colab/README.md)). |
| Answers differ between sessions | Dev comparisons in one session; test split by requirement; the variability is measured and reported. |
| Qwen leaves out the `<trace>` tag | Results stay on LiSSA's strict rule, as the proposal requires; the tag errors are counted and costed in RQ4. |
| Verification takes longer than estimated | It only removes links and can continue in a new session; verify only the baseline and the best prompt on test. |
| Compute units | About 1,320 units left on 15 Nov; the whole plan needs about 250. |
| The test runs slip | One week of slack before 28 Nov; the report can start on dev and RQ1 results. |
