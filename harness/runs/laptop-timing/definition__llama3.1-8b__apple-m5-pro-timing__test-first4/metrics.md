# definition with llama3.1:8b on apple-m5-pro-timing, test slice (first 4 per project)

## Strict parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 42 | 18 | 24 | 47 | 0.429 | 0.277 | 0.336 | 0.298 |
| eTour_en | 4 | 18 | 40 | 12 | 28 | 6 | 0.300 | 0.667 | 0.414 | 0.536 |
| iTrust | 4 | 7 | 23 | 0 | 23 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.243 | 0.315 | 0.250 | 0.278 |
| w. Avg. |  |  |  |  |  |  | 0.370 | 0.333 | 0.326 | 0.322 |

## Tolerant parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 42 | 18 | 24 | 47 | 0.429 | 0.277 | 0.336 | 0.298 |
| eTour_en | 4 | 18 | 40 | 12 | 28 | 6 | 0.300 | 0.667 | 0.414 | 0.536 |
| iTrust | 4 | 7 | 23 | 0 | 23 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.243 | 0.315 | 0.250 | 0.278 |
| w. Avg. |  |  |  |  |  |  | 0.370 | 0.333 | 0.326 | 0.322 |

- Pairs: 240; answers from {'ollama': 0, 'harness-cache': 240, 'lissa-rq1': 0}
- Without a <trace> tag: 6; cut at 4096 answer tokens: 0
- Per call: median 4.6 s (IQR 3.3-6.2 s, n = 240)
- Per requirement: median 100.5 s (IQR 93.2-109.1 s, n = 12)
