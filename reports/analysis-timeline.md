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
