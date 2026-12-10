# Harness for RQ2 to RQ4

A Python harness that judges LiSSA's candidate pairs with enriched prompts (RQ2) and verifies accepted links claim by claim (RQ3). LiSSA itself stays exactly as RQ1 ran it. The harness copies the LiSSA behaviour it depends on:

- **Candidates:** LiSSA's top-20 bge-m3 retrieval.
- **Prompt and cache key:** the baseline prompt is LiSSA's chain-of-thought prompt, character for character, so RQ1's cached answers are reused.
- **Ollama request:** same temperature, seed, `num_ctx` and `num_predict`.
- **Answer parsing and metrics:** `<trace>` parsing and LiSSA's metric formulas.

Every Ollama call's timing and token counts are kept (RQ4).

**Setup:** Python 3 with `pip install -r harness/requirements.txt` (numpy, scipy, and tree-sitter for Java).

| File | Purpose |
|---|---|
| `lissa_compat.py` | Exact copies of LiSSA's file loading, prompt, cache key, `<trace>` parsing and metrics, plus the tolerant parsing |
| `llm.py` | Ollama requests, chip detection, and the answer cache (one file per model and chip) |
| `retrieval.py` | LiSSA's top-20 retrieval, from RQ1's cached embeddings or from bge-m3 on this machine |
| `split.py` | The frozen 20% dev / 80% test split (`data/split.json`, seed 5187) |
| `javaparse.py` | Java structure: summaries (RQ2), declared identifiers and the code of a cited element (RQ3) |
| `prepare_prompts.py` | Writes the code summaries and the cross-project examples, and checks that every prompt fits the context |
| `variants.py` | RQ2 prompts: `baseline` (LiSSA's), `definition`, `summary`, `project`, `examples` |
| `prompts/` | The added texts and the RQ3 prompts (frozen on 14 Nov 2026, see `prompts/README.md`) |
| `run.py` | RQ2: one variant on one slice. Writes decisions, links and metrics under both parsings |
| `verify.py` | RQ3: claims, identifier check and factored check for every accepted link. Metrics for each tau |
| `evaluate.py` | LiSSA's precision, recall, F1 and F2 on a slice, per project and per requirement |
| `analyze.py` | Chooses the variant and tau on dev; on test, per-requirement F1 with Wilcoxon and Holm |
| `extra_tests.py` | RQ3: verification within the same prompt, and links without claims (not part of the frozen plan) |
| `missing_tag_cost.py` | RQ4: how many answers lack the `<trace>` tag, and the F1 if their decision were read |
| `error_sample.py` | RQ4: the error sample, the evidence sheets, the agreement of the two coders and the final counts |
| `laptop_timing.py` | RQ4: times every frozen test configuration on a laptop |
| `compare_rq1_runs.py` | RQ1: compares the laptop and Colab runs |
| `rq1_laptop_timing.py` | RQ4: time per requirement of the laptop RQ1 run, from LiSSA's logs |
| `check_rq1.py` | Checks the harness against RQ1's outputs (candidates, cache keys, links, metrics) |
| `selftest.py` | Checks that need no RQ1 output |

## Workflow

```bash
# from the repository root
python3 harness/selftest.py

# 0. Check the harness against RQ1's Colab run (writes data/candidates-rq1.json and data/check_rq1.md)
python3 harness/check_rq1.py --rq1-run LiSSA-RATLR-V2/lissa/results-local/rq1 --lissa-cache LiSSA-RATLR-V2/lissa/cache-local-r2c \
    --reask 20   # also asks 20 saved pairs again with Ollama
python3 harness/prepare_prompts.py                     # summaries, examples, length check

# RQ2 on dev: the baseline and the four variants, then choose (the reported runs asked every pair afresh;
# --lissa-cache LiSSA-RATLR-V2/lissa/cache-local-r2c would reuse RQ1's answers for the baseline instead)
python3 harness/run.py --variant baseline   --model qwen2.5-coder:14b --slice dev
python3 harness/run.py --variant definition --model qwen2.5-coder:14b --slice dev --hours 6   # same for summary, project, examples
python3 harness/analyze.py variant harness/runs/*__dev

# RQ3 on dev: verify the baseline's and the best variant's accepted links, then choose tau
python3 harness/verify.py --run harness/runs/baseline__qwen2.5-coder-14b__colab-l4__dev --parser strict
python3 harness/analyze.py tau harness/runs/baseline__qwen2.5-coder-14b__colab-l4__dev

# Test slice: the 2x2 (baseline or best prompt, with or without verification at the frozen tau)
python3 harness/run.py    --variant <best> --model qwen2.5-coder:14b --slice test
python3 harness/verify.py --run harness/runs/<best>__...__test --parser strict      # and for the baseline's test run
python3 harness/analyze.py test harness/runs/baseline__...__test \
    harness/runs/<best>__...__test  harness/runs/baseline__...__test@tau=0.2  harness/runs/<best>__...__test@tau=0.2
```

**Outputs:**
- `harness/cache/<model>__<chip>.jsonl` holds every answer, with Ollama's durations.
- `harness/runs/<variant>__<model>__<chip>__<slice>/` holds:
  - `decisions.csv`: one row per pair, with the rank, cosine, both decisions, answer source and timing;
  - `links-<parser>-<project>.csv`;
  - `metrics.md` and `metrics.json`;
  - `run.json`: provenance (model digest, Ollama version, hashes of the code, prompts, candidates and split);
  - `verify-<parser>/`: RQ3 output for this run.

## Rules built into the code (and where to change them)

- **Answers are never mixed across chips.** Temperature 0 is not bit-identical across chips, so each cache file belongs to one chip. RQ1's answers are used only through `--lissa-cache`. Use that option only when running on RQ1's chip.
- **Both parsings are always reported.** Strict is LiSSA's rule; tolerant also accepts a leading "Yes"/"No" when the `<trace>` tag is missing. Strict is the reported result (`test-slice-setup.md`).
- **RQ3 settings** (all in `verify.py`):
  - at most 5 claims per link;
  - `unclear` is not support (`SUPPORTED`);
  - a link without claims has share 0;
  - tau is one of 0.2, 0.4, 0.6, 0.8, 1.0 (`TAUS`);
  - the verifier is the run's own model unless `--model` is given;
  - ties in choosing tau go to the smaller tau.
- **Undefined F1 in the Wilcoxon tests.** Requirements without gold links are excluded by default; `--unlinked score` includes them instead.
- **The cross-project examples** come only from the other projects' dev slices, so no test-slice requirement ever appears in a prompt.
- **Candidates:** the reported runs use `data/candidates-rq1.json`, built from the Colab RQ1 run (`results-local/rq1/`). The main RQ1 run, on Rahul's laptop, shares 98 to 99% of these candidate pairs (`LiSSA-RATLR-V2/lissa/results-local/rq1-laptop-vs-colab.md`). Candidates computed with `retrieval.py --from-ollama` (`data/candidates-local.json`) are for quick tries only.
- **LiSSA's trace-link CSVs** can be corrupted: LiSSA overwrites the file without truncating it, so the tail of an older, longer file can remain. Four of the published GPT-4o CSVs have this problem (`selftest.py` lists them). LiSSA's `results-*.md` files are correct.
