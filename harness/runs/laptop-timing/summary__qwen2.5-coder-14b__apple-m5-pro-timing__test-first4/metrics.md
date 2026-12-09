# summary with qwen2.5-coder:14b on apple-m5-pro-timing, test slice (first 4 per project)

## Strict parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 10 | 7 | 3 | 58 | 0.700 | 0.108 | 0.187 | 0.130 |
| eTour_en | 4 | 18 | 16 | 6 | 10 | 12 | 0.375 | 0.333 | 0.353 | 0.341 |
| iTrust | 4 | 7 | 3 | 0 | 3 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.358 | 0.147 | 0.180 | 0.157 |
| w. Avg. |  |  |  |  |  |  | 0.581 | 0.144 | 0.205 | 0.162 |

## Tolerant parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 18 | 13 | 5 | 52 | 0.722 | 0.200 | 0.313 | 0.234 |
| eTour_en | 4 | 18 | 25 | 12 | 13 | 6 | 0.480 | 0.667 | 0.558 | 0.619 |
| iTrust | 4 | 7 | 5 | 0 | 5 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.401 | 0.289 | 0.290 | 0.284 |
| w. Avg. |  |  |  |  |  |  | 0.618 | 0.278 | 0.338 | 0.293 |

- Pairs: 240; answers from {'ollama': 0, 'harness-cache': 240, 'lissa-rq1': 0}
- Without a <trace> tag: 186; cut at 4096 answer tokens: 0
- Per call: median 4.9 s (IQR 3.6-7.5 s, n = 240)
- Per requirement: median 132.3 s (IQR 100.1-150.4 s, n = 12)
