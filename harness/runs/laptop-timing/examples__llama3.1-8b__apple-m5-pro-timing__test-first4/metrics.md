# examples with llama3.1:8b on apple-m5-pro-timing, test slice (first 4 per project)

## Strict parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 14 | 5 | 9 | 60 | 0.357 | 0.077 | 0.127 | 0.091 |
| eTour_en | 4 | 18 | 9 | 6 | 3 | 12 | 0.667 | 0.333 | 0.444 | 0.370 |
| iTrust | 4 | 7 | 5 | 0 | 5 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.341 | 0.137 | 0.190 | 0.154 |
| w. Avg. |  |  |  |  |  |  | 0.391 | 0.122 | 0.180 | 0.140 |

## Tolerant parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 14 | 5 | 9 | 60 | 0.357 | 0.077 | 0.127 | 0.091 |
| eTour_en | 4 | 18 | 9 | 6 | 3 | 12 | 0.667 | 0.333 | 0.444 | 0.370 |
| iTrust | 4 | 7 | 5 | 0 | 5 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.341 | 0.137 | 0.190 | 0.154 |
| w. Avg. |  |  |  |  |  |  | 0.391 | 0.122 | 0.180 | 0.140 |

- Pairs: 240; answers from {'ollama': 0, 'harness-cache': 240, 'lissa-rq1': 0}
- Without a <trace> tag: 0; cut at 4096 answer tokens: 0
- Per call: median 5.5 s (IQR 4.5-7.3 s, n = 240)
- Per requirement: median 121.0 s (IQR 113.5-134.1 s, n = 12)
