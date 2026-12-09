# Results: where they are

The results stay where the code writes them, so every script works on them in place. This page is the index.
State: 9 December 2026. RQ1 is final (two runs). RQ2/RQ3 are complete on the dev and test slices for both models. The laptop timing of RQ2/RQ3 (for RQ4) is in. The RQ4 error coding is done (agreement between the two coders: Cohen's κ = 0.94).

**RQ1 has two runs.** The main result is the run on Rahul's laptop (MacBook Pro, M5 Pro, 24 GB; Ollama 0.40.14), as the proposal planned. The second run, on a Colab L4 GPU (Ollama 0.40.2), shows how much a repeat run differs; RQ2 and RQ3 use its candidate pairs. The two runs agree to within 0.008 average F1: [`reports/rq1-laptop-vs-colab.md`](../reports/rq1-laptop-vs-colab.md).

| What | Location |
|---|---|
| RQ1 report, main run (all tables, checks, model and hardware details) | [`LiSSA-RATLR-V2/lissa/results-local/rq1-laptop/rq1-report.md`](../LiSSA-RATLR-V2/lissa/results-local/rq1-laptop/rq1-report.md) |
| RQ1 numbers as CSV, main run | [`.../rq1-laptop/rq1-results.csv`](../LiSSA-RATLR-V2/lissa/results-local/rq1-laptop/rq1-results.csv) |
| RQ1 links, LiSSA's result files, configs, logs, Ollama logs | `LiSSA-RATLR-V2/lissa/results-local/rq1-laptop/` (`traceLinks-*.csv`, `results-*.md`, `configs/`, `logs/`, `ollama-logs/`) |
| RQ1 time per question and per requirement on the laptop (for RQ4) | [`.../rq1-laptop/timing.md`](../LiSSA-RATLR-V2/lissa/results-local/rq1-laptop/timing.md) |
| RQ1 saved answers and embeddings, main run | `LiSSA-RATLR-V2/lissa/cache-local-r2c-laptop/<project>-133742243/` |
| RQ1 second run (Colab): report, links, logs, saved answers | [`.../rq1/rq1-report.md`](../LiSSA-RATLR-V2/lissa/results-local/rq1/rq1-report.md), `.../rq1/`, `LiSSA-RATLR-V2/lissa/cache-local-r2c/` |
| RQ1 code version and differences from the original LiSSA (the same Java changes in both runs) | `.../rq1-laptop/code-version.txt`, `.../rq1-laptop/lissa-vs-upstream.diff` (and the same files in `.../rq1/`) |
| Harness reproduces RQ1 exactly (against the Colab run) | [`harness/data/check_rq1.md`](../harness/data/check_rq1.md) |
| RQ2/RQ3 candidates, split, code summaries, examples | `harness/data/` |
| RQ2/RQ3 prompt texts (frozen 14 Nov) | `harness/prompts/` |
| RQ2/RQ3 runs on dev (decisions, links, metrics, settings) | `harness/runs/<variant>__<model>__colab-l4__dev/` |
| RQ2/RQ3 pipeline log | [`harness/runs/pipeline-dev.log`](../harness/runs/pipeline-dev.log) |
| RQ2/RQ3 runs on test | `harness/runs/<variant>__<model>__colab-l4__test/`, comparisons in `harness/runs/test-comparisons-<model>.json`, log in `harness/runs/pipeline-test.log`, stages in [`reports/test-timeline.md`](../reports/test-timeline.md) |
| RQ2/RQ3 saved answers (every prompt's answer, with timing and token counts) | `harness/cache/<model>__colab-l4.jsonl` |
| RQ2/RQ3 time per requirement on a laptop (for RQ4): run on Rahul's MacBook Pro (M5 Pro, 24 GB; Ollama 0.40.14), 8–9 Dec, every test configuration on 12 test requirements | [`harness/runs/laptop-timing/timing.md`](../harness/runs/laptop-timing/timing.md); per call and per requirement in `calls.csv` and `requirements.csv`; saved answers in `answers/`; script `harness/laptop_timing.py` |
| RQ3 extra tests (verification within the same prompt; links without claims) and RQ4 missing-tag cost | `harness/runs/test-within-prompt.json`, `harness/runs/test-no-claims-keep.json`, [`harness/runs/test-missing-tag.md`](../harness/runs/test-missing-tag.md); stages in [`reports/analysis-timeline.md`](../reports/analysis-timeline.md) |
| RQ4 error types: codebook, 20-error pilot on dev, 100 test errors coded by two coders, agreement, final codes | [`harness/runs/rq4-errors/codebook.md`](../harness/runs/rq4-errors/codebook.md), `harness/runs/rq4-errors/pilot-dev/`, [`.../test/agreement.md`](../harness/runs/rq4-errors/test/agreement.md), [`.../test/results.md`](../harness/runs/rq4-errors/test/results.md), [`.../test/coder-b-notes.md`](../harness/runs/rq4-errors/test/coder-b-notes.md), [`.../test/names.md`](../harness/runs/rq4-errors/test/names.md); script `harness/error_sample.py` |
| GPT-4o results used for comparison (LiSSA's own) | `LiSSA-RATLR-V2/lissa/results-r2c/`, `Evaluation-Req2Code.xlsx` |

Each run folder has `metrics.md` (readable tables), `metrics.json`, `decisions.csv` (one row per candidate pair, with the model's answer) and `run.json` (model digest, settings, file hashes, time).

## Main numbers so far

**RQ1**, average F1 over SMOS, eTour and iTrust (published rows recomputed over the same three projects):

| Run | Qwen KISS | Qwen CoT | Llama KISS | Llama CoT | GPT-4o KISS | GPT-4o CoT |
|---|---|---|---|---|---|---|
| **Laptop (main)** | **0.346** | **0.243** | **0.265** | **0.257** | 0.356 | 0.365 |
| Colab (second run) | 0.348 | 0.247 | 0.264 | 0.265 | | |

**RQ2/RQ3, dev slice**, average F1 with LiSSA's strict rule (the reported result; GPT-4o chain-of-thought on the same slice: 0.385):

| Prompt | Qwen2.5-Coder-14B | Llama-3.1-8B |
|---|---|---|
| Baseline | 0.208 | 0.281 |
| + definition | 0.203 | 0.312 |
| + summary | 0.167 | 0.285 |
| + project | 0.156 | 0.268 |
| + examples | **0.308** | 0.157 |
| Round-2 combination | definition+examples 0.307 | **definition+summary 0.316** |
| Best prompt + verification, τ = 0.2 | 0.267 | 0.265 |

Claim verification lowered F1 at every τ for both models. Full tables: `harness/runs/*__dev/metrics.md` and `.../verify-strict/metrics.md`; the summary is at the end of `harness/runs/pipeline-dev.log`. The choices frozen for the test slice are in [`harness/FROZEN.md`](../harness/FROZEN.md).

**RQ2/RQ3, test slice** (205 requirements), average F1 with LiSSA's strict rule; GPT-4o chain-of-thought on the same requirements: 0.352. Wilcoxon signed-rank test against the baseline, Holm-corrected within each model.

| Prompt | Qwen2.5-Coder-14B | Wilcoxon (Holm) | Llama-3.1-8B | Wilcoxon (Holm) |
|---|---|---|---|---|
| Baseline | 0.249 | | 0.260 | |
| + definition | 0.199 | worse, p 0.016 | 0.313 | better, p < 0.001 |
| + summary | 0.220 | no difference | 0.257 | no difference |
| + project | 0.213 | no difference | 0.254 | no difference |
| + examples | **0.322** (frozen best) | better, p 0.0002 | 0.158 | worse, p < 0.001 |
| + definition+summary | | | **0.312** (frozen best) | better, p < 0.001 |
| Baseline + verification, τ = 0.2 | 0.220 | worse, p 0.016 | 0.238 | worse, p 0.048 |
| Best prompt + verification, τ = 0.2 | 0.279 | no difference | 0.280 | no difference |

Full tables, exact p-values and the stage-by-stage record: [`reports/test-timeline.md`](../reports/test-timeline.md) (last section).

**RQ3, verification within the same prompt** (added 9 Dec as a separate group of tests; Holm over the 2 comparisons of each model; n = 183 requirements with gold links). Verification lowers F1 significantly for every prompt of both models:

| Model | Prompt | F1 without → with verification | p (Holm) |
|---|---|---|---|
| Qwen2.5-Coder-14B | baseline | 0.249 → 0.220 | 0.003 |
| Qwen2.5-Coder-14B | examples (best) | 0.322 → 0.279 | 0.0003 |
| Llama-3.1-8B | baseline | 0.260 → 0.238 | 0.012 |
| Llama-3.1-8B | definition+summary (best) | 0.312 → 0.280 | < 0.001 |

**Exploratory: links without claims.** Qwen gave no claims for 157 of 720 accepted links (baseline) and 87 of 552 (examples); 36 and 18 of these were correct links. Keeping them instead of removing them wins back about half (baseline) and a quarter (examples) of the recall that verification loses, but F1 stays below the unverified prompt (0.234 vs 0.249; 0.285 vs 0.322). Llama almost always gave claims (1 link without claims in 4,602), so its recall loss comes from claims judged not supported. Files: `harness/runs/test-within-prompt.json`, `harness/runs/test-no-claims-keep.json` (`python3 harness/extra_tests.py within-prompt` / `no-claims-keep`).

**RQ4, time per requirement on a laptop** (Rahul's MacBook Pro, M5 Pro, 24 GB, Ollama 0.40.14; the first 4 test requirements of each project, 12 in all; every answer asked fresh on the laptop; model loading left out). Median, with the middle half of the values (interquartile range) in brackets:

| Model | Prompt only | With verification |
|---|---|---|
| Qwen2.5-Coder-14B, baseline | 114.0 s (85.8–129.9 s) | 145.3 s (99.0–183.2 s) |
| Qwen2.5-Coder-14B, examples (best) | 122.1 s (115.2–149.1 s) | 144.1 s (131.1–192.2 s) |
| Llama-3.1-8B, baseline | 139.1 s (94.7–179.6 s) | 267.1 s (223.5–302.6 s) |
| Llama-3.1-8B, definition+summary (best) | 128.1 s (114.9–140.5 s) | 212.3 s (172.6–236.9 s) |

Every other prompt, the time per call, the tokens and the per-project times are in [`harness/runs/laptop-timing/timing.md`](../harness/runs/laptop-timing/timing.md).

**RQ4, missing answer tag** (test slice; [`harness/runs/test-missing-tag.md`](../harness/runs/test-missing-tag.md), made by `python3 harness/missing_tag_cost.py`). Average F1 with LiSSA's strict rule, and when the decision is also read from answers without the tag. These readings are used only in RQ4 (see [`reports/proposal-compliance.md`](../reports/proposal-compliance.md), section 2.5):

| Prompt | Qwen: no tag | Qwen: strict → tag error read | Llama: no tag | Llama: strict → tag error read |
|---|---|---|---|---|
| Baseline | 65% | 0.249 → 0.350 | 17% | 0.260 → 0.265 |
| + definition | 75% | 0.199 → 0.338 | 5% | 0.313 → 0.313 |
| + summary | 76% | 0.220 → 0.350 | 25% | 0.257 → 0.267 |
| + project | 79% | 0.213 → 0.361 | 8% | 0.254 → 0.261 |
| + examples | 46% | 0.322 → 0.323 | 0% | 0.158 → 0.158 |
| + definition+summary | | | 7% | 0.312 → 0.314 |

Qwen's answers without the tag all start with "Yes" or "No" (the tolerant rule reads them). Llama's put the decision on the last line as `<yes>` or `<no>` (the "start or end" reading). The tag error costs Qwen 0.10–0.15 F1 without examples, and Llama at most 0.010.

**RQ4, error types** (test slice; best prompt with verification, τ = 0.2: Qwen `examples`, Llama `definition+summary`). For each model, 50 errors were drawn at random (seed 5187): 17 false links kept by verification, 17 false links removed by it, 16 correct links lost by it. Two coders coded all 100 independently with a codebook frozen after a 20-error pilot on dev. They gave the same code to 95 of 100 errors: Cohen's κ = 0.94 (false links 0.90, correct links lost 1.00; [`agreement.md`](../harness/runs/rq4-errors/test/agreement.md)). The 5 differences were settled with the codebook's rules ([`coder-b-notes.md`](../harness/runs/rq4-errors/test/coder-b-notes.md)). Final codes, Qwen / Llama, 16–17 errors per model and group ([`results.md`](../harness/runs/rq4-errors/test/results.md)):

| Code | What it means | False link kept | False link removed |
|---|---|---|---|
| A4, no link | the file neither works on the requirement's object nor carries out its action; shared words or a guess | 3 / 9 | 6 / 6 |
| A3, same object | the file works on the requirement's object or holds its data, but does not carry out its main action | 6 / 5 | 5 / 5 |
| A2, gold-standard gap | the file carries out the requirement's main action on its object, yet is not a gold link | 7 / 2 | 2 / 1 |
| A1, general code | code not about any object of the application: a test, helper, base class, constants, configuration | 1 / 1 | 4 / 5 |

| Code (correct links lost) | What it means | Qwen | Llama |
|---|---|---|---|
| B2, not a name | most claims cite something not declared in the file (a local variable, an expression, another class's name), so the name check (no LLM) rejects them | 12 | 16 |
| B1, no claims | the model returned no claims, or no valid JSON | 3 | 0 |
| B4, claims too strong | the claims say more than the code shows | 1 | 0 |

What this shows:

- **Correct links are lost at the name check, not at the LLM check.** 28 of 32 lost links fail because their claims cite names that are not declared in the file. The model hardly invents names: at most 0.5% of all claims cite a name found nowhere in the project ([`names.md`](../harness/runs/rq4-errors/test/names.md)); most failing claims cite real local variables or expressions. No lost link was mainly caused by a claim about the wrong code (B3) or by a too-strict LLM check (B5).
- **The two models' kept false links differ.** Qwen's are mostly near misses: 13 of 17 work on the requirement's object (A3) or carry out its main action (A2). Llama's are mostly links with no real connection (9 of 17, A4): its claims state true but unrelated facts about the file, and the LLM check supports them (e.g. LL-K04, a health-record data class kept for a requirement about logging each access, with all 5 claims supported).
- **Verification removes general code more than it keeps it** (A1: 9 removed, 2 kept) and keeps probable gold-standard gaps more than it removes them (A2: 9 kept, 3 removed).
- **Probable gold-standard gaps:** 12 of 68 false links (both coders sure for 5), so part of the measured precision loss is not a real error.
- The proposal's start codes map onto the codebook: word overlap only → A4; helper class → A1 (an interface of an application object is A2 or A3, never A1); gold-standard gap → A2; invented identifier → rare (above); input cut short → not in the sample, because a cut answer has no tag and is never an accepted link. A3 and B2 are new.
- The shares are rough: 16–17 errors per model and group. The sample takes the same number from each model, although Llama's groups are larger (`sample-info.json`).

## Recomputing a table

```bash
python3 harness/analyze.py --parser strict table harness/runs/baseline__qwen2.5-coder-14b__colab-l4__dev
python3 harness/evaluate.py --slice dev --links SMOS=<traceLinks-SMOS…csv> eTour_en=<…> iTrust=<…>
python3 harness/error_sample.py agree --out harness/runs/rq4-errors/test    # RQ4 agreement (κ)
python3 harness/error_sample.py results --out harness/runs/rq4-errors/test  # RQ4 final code counts
python3 run_rq1_benchmark.py --report-only --run-id rq1-laptop --seeds 1 --cache-dir cache-local-r2c-laptop  # RQ1 report, laptop run
python3 run_rq1_benchmark.py --report-only --run-id rq1 --seeds 1  # RQ1 report, Colab run
python3 harness/laptop_timing.py --report-only --chip apple-m5-pro  # RQ4 laptop times, on any Mac
```
