# summary with llama3.1:8b on apple-m5-pro-timing, test slice (first 4 per project)

## Strict parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 63 | 24 | 39 | 41 | 0.381 | 0.369 | 0.375 | 0.372 |
| eTour_en | 4 | 18 | 58 | 9 | 49 | 9 | 0.155 | 0.500 | 0.237 | 0.346 |
| iTrust | 4 | 7 | 49 | 0 | 49 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.179 | 0.290 | 0.204 | 0.239 |
| w. Avg. |  |  |  |  |  |  | 0.306 | 0.367 | 0.318 | 0.338 |

## Tolerant parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 63 | 24 | 39 | 41 | 0.381 | 0.369 | 0.375 | 0.372 |
| eTour_en | 4 | 18 | 58 | 9 | 49 | 9 | 0.155 | 0.500 | 0.237 | 0.346 |
| iTrust | 4 | 7 | 49 | 0 | 49 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.179 | 0.290 | 0.204 | 0.239 |
| w. Avg. |  |  |  |  |  |  | 0.306 | 0.367 | 0.318 | 0.338 |

- Pairs: 240; answers from {'ollama': 0, 'harness-cache': 240, 'lissa-rq1': 0}
- Without a <trace> tag: 57; cut at 4096 answer tokens: 1
- Per call: median 6.0 s (IQR 4.8-7.1 s, n = 240)
- Per requirement: median 125.4 s (IQR 119.3-130.5 s, n = 12)
