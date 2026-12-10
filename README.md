# Verify Before You Link: Local LLMs for Requirements Traceability

Course project for CSI5187 (Applications of NLP and ML in Software Engineering), University of Ottawa, Fall 2026.
**Team:** Prabhjot Singh and Rahul.

Trace links tell which code implements which requirement. They support change impact analysis, maintenance and certification, but developers rarely keep them up to date by hand.
LiSSA (Fuchss et al., ICSE 2025) recovers them automatically: it retrieves the 20 code files most similar to a requirement and asks GPT-4o whether each one is linked. This project:

- **RQ1:** runs LiSSA unchanged with free, self-hosted open models (Qwen2.5-Coder-14B, Llama-3.1-8B) on a laptop and compares them with GPT-4o;
- **RQ2:** tests which added information in the prompt helps (a trace-link definition, a code summary, a project description, labelled examples);
- **RQ3:** keeps a link only if the model's justification, split into small claims, is confirmed by the code itself;
- **RQ4:** analyses the remaining errors and the runtime per requirement on a laptop.

## Start here

| Read | For |
|---|---|
| [`results/`](results/README.md) | Where every result is, with the main numbers |
| [`harness/README.md`](harness/README.md) | How the RQ2/RQ3 code works and how to run it |
| [`harness/test-slice-setup.md`](harness/test-slice-setup.md) | The choices made on the dev slice and frozen for the test slice |
| [`rq1-laptop-vs-colab.md`](LiSSA-RATLR-V2/lissa/results-local/rq1-laptop-vs-colab.md) | How the two RQ1 runs (laptop and Colab) compare |
| [`colab/README.md`](colab/README.md) | How the reported runs were made on Colab |

## Repository layout

| Path | Contents |
|---|---|
| `LiSSA-RATLR-V2/lissa/` | LiSSA's code, the SMOS, eTour and iTrust data, and LiSSA's own GPT-4o results, from the official replication package. Only two Java files changed (see [Changes to LiSSA](#changes-to-lissa)). |
| `LiSSA-RATLR-V2/lissa/local/` | Our helpers for the RQ1 runner: model checks before a run, configuration files for Ollama, result summaries |
| `LiSSA-RATLR-V2/lissa/results-local/rq1-laptop/` | **RQ1, main result:** the run on Rahul's laptop (MacBook Pro, M5 Pro, 24 GB), with its logs, Ollama logs and the time per requirement (`timing.md`) |
| `LiSSA-RATLR-V2/lissa/cache-local-r2c-laptop/` | The laptop run's saved model answers and embeddings |
| `LiSSA-RATLR-V2/lissa/results-local/rq1/` | RQ1, second run, on a Colab L4 GPU. RQ2 and RQ3 use this run's candidate pairs |
| `LiSSA-RATLR-V2/lissa/cache-local-r2c/` | The Colab run's saved model answers and embeddings |
| `run_rq1_benchmark.py` | Runs RQ1 and writes `rq1-report.md` |
| `harness/` | Our Python code for RQ2, RQ3, RQ4 and the RQ1 comparisons, with its inputs (`data/`, `prompts/`), runs (`runs/`) and saved answers (`cache/`) |
| `colab/` | The Colab notebooks and scripts that ran RQ1 to RQ3, exactly as they ran |
| `Evaluation-Req2Code.xlsx` | LiSSA's published numbers, read only (the RQ1 report compares against them) |

Left out of LiSSA's package: LiSSA V1, the architecture-documentation datasets and results, the Dronology projects (their code is not redistributed, and the proposal excludes them), the Docker files, the paper preprint and LiSSA's statistics scripts.

## Changes to LiSSA

Original code: the official LiSSA replication package, commit `a8e652f`. LiSSA's method (prompts, retrieval, link decisions, metrics) is unchanged. Two Java files changed; each RQ1 run saved the full difference as `lissa-vs-upstream.diff` in its results folder.

- **`ChatLanguageModelProvider.java`** (`src/main/java/edu/kit/kastel/sdq/lissa/ratlr/classifier/`): sends `num_ctx` = 16,384 and `num_predict` = 4,096 to Ollama. Without `num_ctx`, Ollama uses a small default and silently cuts longer prompts (our longest prompt is about 10,200 tokens). Without `num_predict`, a model that keeps repeating itself never stops; 4,096 is the answer limit of the GPT-4o version behind the original results. Temperature 0 and the seed were already set by LiSSA.
- **`OllamaEmbeddingCreator.java`** (`src/main/java/edu/kit/kastel/sdq/lissa/ratlr/embeddingcreator/`): calls Ollama's `/api/embed` instead of the old `/api/embeddings`, which failed (HTTP 500) on long code files. Inputs longer than bge-m3's limit of 8,192 tokens are cut, as LiSSA's OpenAI path already does. The vectors are saved in LiSSA's cache and used by LiSSA's unchanged retrieval.

After the runs, the comments in our Python code were reworded, two options for rebuilding reports were added (`--cache-dir`, `--chip`) and an unused trial-run mode was removed. The code that computes the results did not change: rebuilding every report from the saved answers gives the same files. The file hashes in each run's `run.json` belong to the versions that ran. The scripts in `colab/` are byte-for-byte the versions that ran.

## Running it

**Requirements:** Java 21, Maven, Ollama with `qwen2.5-coder:14b`, `llama3.1:8b` and `bge-m3` (we used 0.40.14 on the laptop and 0.40.2 on Colab), and Python 3 with `pip install -r harness/requirements.txt`.
Start Ollama with `OLLAMA_CONTEXT_LENGTH=16384`.

```bash
# Build LiSSA
cd LiSSA-RATLR-V2/lissa && mvn -q package -DskipTests && cd ../..

# RQ1 (one seed); run the same command again to continue after a stop. Writes to results-local/rq1/
python3 run_rq1_benchmark.py --seeds 1

# RQ1: compare the laptop and Colab runs; time per requirement on the laptop (RQ4)
python3 harness/compare_rq1_runs.py --out LiSSA-RATLR-V2/lissa/results-local/rq1-laptop-vs-colab.md
python3 harness/rq1_laptop_timing.py --out LiSSA-RATLR-V2/lissa/results-local/rq1-laptop/timing.md

# RQ2 and RQ3 (see harness/README.md)
python3 harness/selftest.py
python3 harness/run.py --variant baseline --model qwen2.5-coder:14b --slice dev
python3 harness/verify.py --run harness/runs/<run folder> --parser strict
python3 harness/analyze.py --parser strict table harness/runs/<run folder>
```

All model answers are saved, so every table can be rebuilt without calling a model again ([`results/README.md`](results/README.md), last section).

## Credits

- LiSSA and its replication package: D. Fuchss, T. Hey, J. Keim, H. Liu, N. Ewald, T. Thirolf, A. Koziolek, ICSE 2025, [doi:10.5281/zenodo.14714706](https://doi.org/10.5281/zenodo.14714706). MIT licence: [`LiSSA-RATLR-V2/LICENSE-replication-package.md`](LiSSA-RATLR-V2/LICENSE-replication-package.md).
- Datasets: the CoEST traceability datasets (SMOS, eTour, iTrust), as distributed with LiSSA's package.
