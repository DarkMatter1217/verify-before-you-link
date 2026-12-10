# RQ2 and RQ3 on the laptop: time per requirement

- **Machine:** Apple M5 Pro, 24 GB, macOS 27.2.1; Ollama 0.40.14.
- **Calls asked:** 2026-12-08T19:20:10 to 2026-12-09T13:26:29, one at a time.
- **Sample:** the first 4 test requirements of each project, 12 in all, 240 candidate pairs: SMOS SMOS1, SMOS10, SMOS11, SMOS14; eTour_en UC1, UC10, UC11, UC14; iTrust UC10E1, UC10E2, UC10S2, UC11E1.
- **Configurations:** the frozen choices of `harness/test-slice-setup.md`: every prompt that ran on the test slice, and claim verification of the baseline and of each model's best prompt (strict parsing).

How the times are measured:
- Every answer was asked on this Mac for this measurement (cache `harness/cache/<model>__apple-m5-pro-timing.jsonl`); nothing comes from Colab, RQ1 or another machine.
- A call's time is Ollama's `total_duration` minus its `load_duration`, so model loading is left out.
- A requirement's time is the sum over its 20 candidate pairs; with verification, plus the claims and check calls of the links it accepted. A call that two configurations share counts for both. A requirement counts only when all its calls are done.
- Tokens are Ollama's `prompt_eval_count` (prompt tokens processed) and `eval_count` (answer tokens).
- Median with the interquartile range in brackets.

## RQ2: classification

| Model | Prompt | Requirements timed | Calls | Per call | Per requirement | Prompt tokens per requirement | Answer tokens per requirement |
|---|---|---|---|---|---|---|---|
| qwen2.5-coder:14b | baseline | 12 of 12 | 240 | 4.3 s (3.3–6.3 s) | 114.0 s (85.8–129.9 s) | 30,192 | 1,630 |
| qwen2.5-coder:14b | definition | 12 of 12 | 240 | 5.0 s (3.9–6.6 s) | 117.1 s (103.6–128.9 s) | 31,772 | 1,838 |
| qwen2.5-coder:14b | summary | 12 of 12 | 240 | 4.9 s (3.6–7.5 s) | 132.3 s (100.1–150.4 s) | 35,801 | 1,754 |
| qwen2.5-coder:14b | project | 12 of 12 | 240 | 4.5 s (3.4–6.5 s) | 112.9 s (94.2–130.3 s) | 31,532 | 1,632 |
| qwen2.5-coder:14b | examples (best) | 12 of 12 | 240 | 5.3 s (4.2–7.4 s) | 122.1 s (115.2–149.1 s) | 49,222 | 1,875 |
| llama3.1:8b | baseline | 12 of 12 | 240 | 4.4 s (3.5–5.7 s) | 139.1 s (94.7–179.6 s) | 29,978 | 5,690 |
| llama3.1:8b | definition | 12 of 12 | 240 | 4.6 s (3.3–6.2 s) | 100.5 s (93.2–109.1 s) | 31,558 | 4,004 |
| llama3.1:8b | summary | 12 of 12 | 240 | 6.0 s (4.8–7.1 s) | 125.4 s (119.2–130.5 s) | 35,469 | 4,693 |
| llama3.1:8b | project | 12 of 12 | 240 | 5.1 s (4.0–6.5 s) | 111.6 s (106.2–128.4 s) | 31,318 | 3,932 |
| llama3.1:8b | examples | 12 of 12 | 240 | 5.5 s (4.5–7.3 s) | 121.0 s (113.5–134.0 s) | 48,882 | 4,724 |
| llama3.1:8b | definition+summary (best) | 12 of 12 | 240 | 5.6 s (4.4–7.1 s) | 128.1 s (114.9–140.5 s) | 37,049 | 4,445 |

## RQ3: with claim verification

Every link a prompt accepts is verified, whatever τ is, so the time does not depend on τ.

| Model | Prompt | Requirements timed | Links verified | Verification calls per requirement | Verification per requirement | Classification + verification per requirement | Tokens per requirement (prompt / answer) |
|---|---|---|---|---|---|---|---|
| qwen2.5-coder:14b | baseline | 12 of 12 | 29 | 7 | 30.0 s (14.2–64.9 s) | 145.3 s (99.0–183.2 s) | 34,249 / 2,345 |
| qwen2.5-coder:14b | examples | 12 of 12 | 21 | 6 | 24.5 s (3.0–43.4 s) | 144.1 s (131.1–192.2 s) | 52,226 / 2,428 |
| llama3.1:8b | baseline | 12 of 12 | 197 | 57 | 122.5 s (110.4–151.7 s) | 267.1 s (223.5–302.6 s) | 66,734 / 10,554 |
| llama3.1:8b | definition+summary | 12 of 12 | 101 | 33 | 72.1 s (50.3–92.7 s) | 212.3 s (172.6–236.9 s) | 54,360 / 7,534 |

## Per project (median time per requirement)

| Model | Configuration | SMOS | eTour_en | iTrust |
|---|---|---|---|---|
| qwen2.5-coder:14b | baseline | 84.7 s (n = 4) | 129.7 s (n = 4) | 109.7 s (n = 4) |
| qwen2.5-coder:14b | definition | 103.9 s (n = 4) | 127.3 s (n = 4) | 128.5 s (n = 4) |
| qwen2.5-coder:14b | summary | 99.1 s (n = 4) | 152.5 s (n = 4) | 123.4 s (n = 4) |
| qwen2.5-coder:14b | project | 95.1 s (n = 4) | 120.1 s (n = 4) | 120.1 s (n = 4) |
| qwen2.5-coder:14b | examples | 111.3 s (n = 4) | 133.0 s (n = 4) | 141.5 s (n = 4) |
| qwen2.5-coder:14b | baseline + verification | 101.3 s (n = 4) | 198.3 s (n = 4) | 143.4 s (n = 4) |
| qwen2.5-coder:14b | examples + verification | 149.8 s (n = 4) | 144.1 s (n = 4) | 144.8 s (n = 4) |
| llama3.1:8b | baseline | 172.1 s (n = 4) | 148.3 s (n = 4) | 102.3 s (n = 4) |
| llama3.1:8b | definition | 99.2 s (n = 4) | 108.5 s (n = 4) | 90.4 s (n = 4) |
| llama3.1:8b | summary | 123.5 s (n = 4) | 133.1 s (n = 4) | 122.0 s (n = 4) |
| llama3.1:8b | project | 118.8 s (n = 4) | 114.1 s (n = 4) | 105.9 s (n = 4) |
| llama3.1:8b | examples | 124.0 s (n = 4) | 132.7 s (n = 4) | 113.6 s (n = 4) |
| llama3.1:8b | definition+summary | 128.1 s (n = 4) | 136.7 s (n = 4) | 118.0 s (n = 4) |
| llama3.1:8b | baseline + verification | 281.1 s (n = 4) | 290.4 s (n = 4) | 233.0 s (n = 4) |
| llama3.1:8b | definition+summary + verification | 214.2 s (n = 4) | 231.6 s (n = 4) | 184.8 s (n = 4) |

## Checks

- **Still to do:** nothing; the sample is complete.
- **Ollama version during the steps:** 0.40.14.
- **Server settings:** OLLAMA_NUM_PARALLEL 1, OLLAMA_FLASH_ATTENTION false, OLLAMA_KV_CACHE_TYPE (default) (from /Users/rahul/.ollama/logs/server.log (the Ollama app's log)).
- **Model digests:** qwen2.5-coder:14b `9ec8897f747e`, llama3.1:8b `46e0c10c039e`.
- **On the GPU:** 100% at the lowest, over 41 snapshots after the steps.
- **Power:** on AC power, Low Power Mode off, at the start and end of every step (41 steps).
- **Calls that included loading the model** (more than 1 s; the load is subtracted): 0.
- **Answers cut at 4,096 tokens:** 11.
- **Ollama's time vs the client's wall-clock time** over all 3,558 distinct calls: 5.18 h vs 5.19 h.
