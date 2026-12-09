# How the project still matches the proposal

Status: 9 December 2026 (RQ1 final, with two runs; dev passes done and choices frozen; test slice done for both models; laptop timing of RQ2/RQ3 done; RQ4 error coding done). Proposal: [`proposal/CSI5187_Proposal_Singh_Rahul.pdf`](../proposal/CSI5187_Proposal_Singh_Rahul.pdf).

**Short answer:** the research design is the one in the proposal: same RQs, data, models, prompts, slices, metrics and tests.
What changed is **where** RQ2 and RQ3 run (a rented GPU instead of our laptops). RQ1 ran on a laptop as planned, and once more on the GPU. The method did not change.
Each change below is stated, explained and backed by a measurement, and the final report will say the same.

## 1. Item by item

| The proposal says | What we do | Status |
|---|---|---|
| LiSSA's benchmark: SMOS, eTour, iTrust; 256 requirements, 442 code files, 1,638 gold links; top-20 retrieval, 5,120 candidate pairs | Same data, checked by the RQ1 runner (`rq1-report.md`, "Validity checks") | Matches |
| RQ1: LiSSA run unchanged with Ollama, bge-m3, Qwen2.5-Coder-14B and Llama-3.1-8B, 4-bit, temperature 0, no paid API | Same. Two technical fixes in LiSSA's connection to Ollama (see [`code-changes.md`](code-changes.md)) | Matches; the fixes are reported |
| RQ1 metrics: P, R, F1, F2 per project, average and link-weighted average; compared with GPT-4o, GPT-4o-mini, VSM, LSI, FTLR; retrieval-only recall@20 as the ceiling | All in `rq1-report.md` | Matches |
| Scoring "exactly as LiSSA does"; LiSSA run "unchanged" | Every reported result uses LiSSA's own answer rule (strict parsing): RQ1, the dev choices, the test comparisons, the Wilcoxon tests and the GPT-4o comparison | Matches |
| (not in the proposal) | Tolerant parsing, used only in RQ4 to measure how much the "missing answer tag" error costs | Inside RQ4's error analysis, see 2.5 |
| RQ2 adds one piece of information at a time to LiSSA's chain-of-thought prompt: definition, code summary from a Java parser, project description, cross-project examples | Four single variants, prompt texts frozen on 14 Nov 2026 before any run | Matches |
| (not in the proposal) | Round-2 prompt combining the information types that helped on dev, with the rule fixed before pass 1 | Extension, see 2.3 |
| RQ3: up to five atomic claims citing code identifiers; static identifier check; a factored check that sees only the cited code and not the requirement; keep a link if the supported share reaches τ | Implemented this way (`harness/verify.py`) | Matches |
| 20% development / 80% test split per project; variants and τ chosen on dev, then frozen | Split fixed with seed 5187 before any RQ2 result; only dev has been run | Matches |
| On test: each variant, verification and the 2×2 (baseline or best prompt, with or without verification) against the baseline; Wilcoxon signed-rank on per-requirement F1, two-sided, α = 0.05, Holm | Run this way (`harness/analyze.py test`), both models done 19 Nov (`harness/runs/test-comparisons-<model>.json`) | Matches |
| (not in the proposal's list of tests) | Verification compared within the same prompt (baseline vs baseline + verification; best prompt vs best prompt + verification), as a separate group of 2 tests per model with its own Holm correction (`harness/extra_tests.py within-prompt`). Decided on 9 Dec, after the frozen tests were reported; the frozen tests are unchanged | Addition, completes the 2×2 |
| (not in the proposal) | Exploratory: links for which the model gave no claims kept instead of removed (`harness/extra_tests.py no-claims-keep`). Descriptive only, no test | Inside RQ3/RQ4, exploratory |
| RQ4: up to 100 coded errors in three pools, Cohen's κ; runtime and tokens per requirement on a laptop, median and IQR | 100 errors from the RQ3 test outputs (50 per model: 17 false links kept, 17 false links removed, 16 correct links lost), coded independently by coder A and coder B with a codebook frozen after a 20-error pilot on dev; Cohen's κ = 0.94 (`harness/runs/rq4-errors/test/`). Runtime and tokens on the laptop: LiSSA's own prompts (`rq1-laptop/timing.md`) and every RQ2/RQ3 test configuration on 12 test requirements, run on Rahul's MacBook Pro 8–9 Dec (`harness/runs/laptop-timing/timing.md`) | Runtime matches; error coding done, see 2.6 |
| Threats to validity following Runeson and Höst [9] | Running list kept; variability is measured (see 2.2) | On track |
| Experiments on "a 24 GB Apple M5 laptop" / "our two laptops" | RQ1 on Rahul's laptop (the main result), plus a second run on a Google Colab L4 GPU; RQ2–RQ3 on the Colab L4; RQ4 timings on Rahul's laptop | RQ1 matches; RQ2–RQ3 changed hardware, see 2.1 |
| Milestones: RQ1 by Nov 14, RQ2–RQ3 by Nov 28, analysis by Dec 5, report mid-December | RQ1 on the laptop finished Nov 17 (the Colab run Nov 15); RQ2–RQ3 dev done Nov 16; test done Nov 19; laptop timing Dec 9; RQ4 error coding Dec 9 | RQ1 three days late; RQ4 analysis about a week later than Dec 5; report still planned for mid-December |

## 2. The changes, with reasons

### 2.1 Colab GPU instead of laptops for RQ2 and RQ3

**Why.** A smoke test on Rahul's laptop estimated about 27 hours for one RQ1 run (20,480 model calls); the run itself took 18 hours of model time, spread over five days. RQ2 and RQ3 need roughly three times as many calls again (over 60,000 classification calls on dev and test, plus verification), which would not fit in the course timeline on two laptops (one of them fanless).

**Why the results still answer the RQs.**
- **Same models, same settings.** The same 4-bit model files (Qwen digest `9ec8897f747e`, Llama digest `46e0c10c039e`), temperature 0, LiSSA's seed, the same context size, the same LiSSA code. Ollama is 0.40.2 on Colab and 0.40.14 on the laptop.
- **Hardware affects only small details, and we measured it.** In our smoke tests, two GPU types (T4 and L4) gave identical KISS and retrieval results, and chain-of-thought differed by about 1 link in 40. The two full RQ1 runs, on the laptop and on Colab, differ by at most 0.008 average F1 ([`rq1-laptop-vs-colab.md`](rq1-laptop-vs-colab.md)).
- **The models are still self-hosted.** RQ1 is about open models that an organisation runs itself instead of sending code to a cloud model's API. On Colab we run our own Ollama: no model provider receives any prompt, and the model version cannot change under us. The benchmark code is open source, so using a rented machine raises no privacy issue.
- **The laptop question is answered on a laptop.** RQ4's runtime per requirement is measured on Rahul's 24 GB M5 Pro, not taken from Colab. Rahul's laptop RQ1 run gives the timings of LiSSA's own prompts ([`rq1-laptop/timing.md`](../LiSSA-RATLR-V2/lissa/results-local/rq1-laptop/timing.md)); a small timing sample covers the RQ2/RQ3 configurations.

**No paid API was used.** Colab compute comes from a subscription we already had; the proposal's constraint was about paid LLM APIs.

### 2.2 Answers vary slightly between runs

Temperature 0 makes a model pick its most likely word each time, but GPU arithmetic is not bit-identical from one session to the next, so close calls can flip.

| Measurement | Result |
|---|---|
| Same 20 RQ1 questions asked again in a later Colab session | identical text 8 of 20, identical yes/no 17 of 20 |
| Same 50 questions asked again within one session | same yes/no 49 of 50 (Qwen) and 46 of 50 (Llama); identical text only 36 and 9 of 50 |
| Qwen, RQ1's answers vs. a fresh run in another session, all 1,020 dev pairs | same yes/no for 96.7% |
| Qwen dev baseline, RQ1's answers vs. a fresh run (strict parsing) | average F1 0.235 vs. 0.208 |
| Same, tolerant parsing | 0.337 vs. 0.332 |
| RQ1, laptop run vs. Colab run (different hardware and Ollama version), all 256 requirements | 98–99% of candidate pairs shared; same yes/no on 96–99% of the shared pairs, except Llama's chain-of-thought (83–89%); average F1 differs by at most 0.008 |
| GPT-4o in LiSSA's own package, three runs with different seeds | links overlap only 79–88% (Jaccard), but average F1 varies by less than 0.01 (dev 0.385–0.394) |

**Why this is acceptable, and how we handle it.**
- It is a known threat: Sallou et al. [3] list output variability as a reproducibility threat, and OpenAI states that GPT-4o is not guaranteed to be deterministic either. Our variability is of the same kind as GPT-4o's own.
- We follow Sallou et al.'s two guidelines. (1) **Measure it:** the re-asks and repeated runs above, plus a 50-pair check per model in the current session. (2) **Record what ran:** model digests, Ollama version, seed, settings, GPU type, and every prompt and answer with its time, all in this repository.
- **Design:** all RQ2 comparisons on dev ran in one Colab session (a fresh baseline was run for this reason); verification is compared within the same run; the test runs are split by requirement so that all configurations of a requirement are answered close together.
- **Within a session, too:** on the Colab GPU, answers vary slightly even within one session (2% of Qwen's and 8% of Llama's decisions in the re-ask check). For Qwen this is about as much as across sessions, so the variation comes from the GPU setup rather than from session breaks. It is random, so it adds noise to every configuration alike and does not favour any of them.
- **Reading the results:** differences smaller than the measured run-to-run difference are not treated as effects. "On par with GPT-4o" is judged against GPT-4o's own spread.
- Strict parsing varies more than tolerant parsing (0.027 vs. 0.005 above), because whether Qwen writes the `<trace>` tag changes between runs. This is reported as a finding.

### 2.3 Round-2 combination prompt

The proposal says RQ2 adds one piece of information at a time, and RQ2 is answered exactly that way by the four single variants.
For the 2×2 design we need the "best prompt". We also try one combination of the information types that helped on dev,
chosen by a rule fixed **before** pass 1 was seen. It is one more candidate for "best prompt", chosen on dev like every other choice.
The report will describe it as an extension.

### 2.4 RQ1 run with one seed

LiSSA's significance runs used five seeds. At temperature 0, the seed made no difference in our smoke tests, so we ran one seed (`133742243`, LiSSA's first). The variation that does exist comes from the GPU session, which section 2.2 measures.

### 2.5 Answer parsing: strict for all results, tolerant (and "start or end") only in RQ4

**What the proposal says.** RQ1 metrics are computed "exactly as LiSSA does", and LiSSA is run "unchanged". RQ2–RQ3 report precision, recall and F1 and test per-requirement F1. The proposal names no second parsing rule.

**What we do.**
- **Strict parsing** is LiSSA's own rule: a link only if the answer's `<trace>` tag says yes; an answer without the tag counts as "no". It is used for **every reported result**: RQ1, the dev choices (best prompt, τ), all test comparisons, the Wilcoxon tests and the comparison with GPT-4o.
- **Tolerant parsing** is our addition: if the tag is missing, a "yes" or "no" at the very start of the answer is taken as the answer. It is **not** used for any RQ1–RQ3 result. It appears only in RQ4.

**Why tolerant parsing belongs in RQ4.** RQ4 asks which error types remain. One of the most frequent is a format error: the model answers but leaves out the required tag. Qwen does this in 65–67% of its chain-of-thought answers in the two RQ1 runs and in 70–78% on the dev slice; Llama in about 19% in RQ1. Under the strict rule each of these answers becomes "no", even when the answer starts with "Yes". Scoring the same answers with the tolerant rule shows how much F1 this one error type costs, which is a measurement of an error type, not a new evaluation metric.

**Why it is not used elsewhere.**
- The published GPT-4o numbers use only the strict rule. Tolerant scores for our models would have no GPT-4o counterpart, so a comparison would mix two rules.
- The proposal fixes the scoring to LiSSA's. Choosing prompts or τ, or running the Wilcoxon tests, with a different rule would change the study.

**What it shows so far (dev slice, Qwen):** strict average F1 0.17–0.21, tolerant 0.32–0.33 for the baseline, `definition` and `summary`. The added information hardly changes Qwen's actual yes/no judgement, but it makes Qwen leave out the tag more often.

**Test slice, every configuration (9 Dec; `harness/missing_tag_cost.py`, results in `harness/runs/test-missing-tag.md`).**
- **Qwen** leaves out the tag in 46–79% of its answers, and every one of those answers starts with "Yes" or "No", so the tolerant rule reads all of them. Without examples, the tag error costs Qwen 0.10–0.15 average F1 (baseline 0.249 strict vs 0.350 tolerant, about GPT-4o's 0.352). With examples it costs 0.001, because the examples show the tag and Qwen then almost always uses it.
- **Llama** leaves out the tag in 0–25% of its answers, but none of them starts with "Yes" or "No". Reading the answers showed that Llama almost always writes its decision as a last line `<yes>` or `<no>` instead. We therefore added a second descriptive reading, "start or end", which also takes a yes or no standing alone on the last line. It was added after reading the test answers, so it only describes this error and is never used to choose or test anything. With it, the tag error costs Llama 0.000–0.010 average F1: the links it would add are mostly wrong (for example 28 correct of 157 for the baseline).

### 2.6 RQ4 error coding: how it was done

**Planned:** both authors code a stratified sample of up to 100 errors (false link kept, false link removed, correct link lost), 20 together and 80 independently, and report Cohen's κ.

**Done:**
- A pilot of 20 **dev-slice** errors was coded by both coders independently (same code for all 20). The doubts noted on the pilot became rules in codebook version 2, which was frozen before any test error was coded (`harness/runs/rq4-errors/codebook.md`, `pilot-dev/`).
- All 100 **test** errors (50 per model, drawn at random with seed 5187) were then coded independently by both coders, instead of 20 together and 80 independently. κ therefore covers all 100: 0.94 (`test/agreement.md`).
- The two coding passes are recorded as **coder A** and **coder B**. The report must say who did each pass exactly as it was done.
- Coder B's short summary notes named codes for 20 errors before coder A coded them. This is recorded (`test/notes-seen-first.txt`), and κ without those 20 is also 0.94.
- The 5 differences were settled with the codebook rule on "the same object" (`test/coder-b-notes.md`, `test/labels-final.csv`).
- The proposal's start codes map onto the codebook: word overlap only → A4; helper class → A1 (an interface of an application object is A2 or A3, never A1); gold-standard gap → A2. Invented identifiers are rare (at most 0.5% of claims, `test/names.md`); most failed name checks cite real local variables or expressions (B2). Input cut short cannot occur in the sample: a cut answer has no tag and is never an accepted link (counted for all answers in `harness/runs/test-missing-tag.md`).

## 3. Wording for the final report

**Setup:**
> We ran RQ1 on a 24 GB Apple M5 Pro laptop (Ollama 0.40.14), as planned; it took about 18 hours of model time. RQ2 and RQ3 need several times as many model calls, which did not fit in the course timeline on our laptops, so we ran them with the same 4-bit model files and settings (temperature 0, fixed seed, 16K context) on a single NVIDIA L4 GPU (Ollama 0.40.2), together with a second RQ1 run. The two RQ1 runs differ by at most 0.008 in average F1. No paid LLM API was used, and no model provider received any prompt. RQ4 runtimes were measured on the laptop.

**Threats to validity, output variability** (fill in the bracketed numbers when the runs finish):
> We decode greedily (temperature 0, fixed seed), yet outputs are not bit-identical across GPU sessions, a reproducibility threat noted by Sallou et al. [3]. Following their guidelines, we measured it: re-asked prompts gave identical decisions in 98% (Qwen) and 92% (Llama) of cases within a session, and 96.7% of Qwen's 1,020 development decisions were identical across sessions, and two full runs of the baseline on the development slice differed by 0.027 in average F1. Two full RQ1 runs on different hardware and Ollama versions agreed on 96–99% of yes/no decisions (83–89% for Llama's chain-of-thought answers) and differed by at most 0.008 in average F1. LiSSA's own three GPT-4o runs have link-set Jaccard indices of 0.79–0.88 but differ by at most 0.009 in average F1. We ran all compared configurations of a slice in one session where possible, release all prompts, answers, model and runtime versions, and do not interpret differences smaller than the measured run-to-run difference.

**One sentence of the proposal to word more precisely.** The proposal says local open models "support reproducible research [3]". Sallou et al. warn that closed models change without notice; they do not claim that open models solve reproducibility. Suggested wording:
> Closed models can change without notice, a reproducibility threat noted by Sallou et al. [3]; open weights can be pinned to an exact version.

## 4. What must still happen for this to hold

1. **RQ4 timing sample on Rahul's laptop** for the RQ2/RQ3 configurations: done 9 Dec (`harness/runs/laptop-timing/timing.md`).
2. **Freeze before test:** done 16 Nov, before any test-slice call ([`harness/FROZEN.md`](../harness/FROZEN.md)).
3. **Run the test slice once**, with every variant, verification and the 2×2, and the Wilcoxon tests as planned: done 19 Nov for both models.
4. **Teamwork as planned:** Rahul leads the evaluation scripts, statistics, laptop runs and the threats section. The RQ4 coding is recorded as coder A and coder B (see 2.6); the report must state who coded as it was done.
5. **Score every RQ1–RQ3 result with LiSSA's strict rule**; use tolerant scores only in the RQ4 error analysis.
6. **State all changes** in sections 2.1–2.5 in the report.
