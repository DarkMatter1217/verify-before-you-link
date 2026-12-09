# baseline with qwen2.5-coder:14b on apple-m5-pro-timing, test slice (first 4 per project)

## Strict parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 10 | 7 | 3 | 58 | 0.700 | 0.108 | 0.187 | 0.130 |
| eTour_en | 4 | 18 | 13 | 6 | 7 | 12 | 0.462 | 0.333 | 0.387 | 0.353 |
| iTrust | 4 | 7 | 6 | 0 | 6 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.387 | 0.147 | 0.191 | 0.161 |
| w. Avg. |  |  |  |  |  |  | 0.598 | 0.144 | 0.212 | 0.164 |

## Tolerant parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 17 | 13 | 4 | 52 | 0.765 | 0.200 | 0.317 | 0.235 |
| eTour_en | 4 | 18 | 21 | 12 | 9 | 6 | 0.571 | 0.667 | 0.615 | 0.645 |
| iTrust | 4 | 7 | 6 | 0 | 6 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.445 | 0.289 | 0.311 | 0.293 |
| w. Avg. |  |  |  |  |  |  | 0.667 | 0.278 | 0.352 | 0.299 |

- Pairs: 240; answers from {'ollama': 0, 'harness-cache': 240, 'lissa-rq1': 0}
- Without a <trace> tag: 174; cut at 4096 answer tokens: 0
- Per call: median 4.3 s (IQR 3.3-6.3 s, n = 240)
- Per requirement: median 114.0 s (IQR 85.8-129.9 s, n = 12)
