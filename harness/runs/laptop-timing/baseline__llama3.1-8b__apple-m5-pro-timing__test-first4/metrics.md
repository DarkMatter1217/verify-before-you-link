# baseline with llama3.1:8b on apple-m5-pro-timing, test slice (first 4 per project)

## Strict parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 73 | 28 | 45 | 37 | 0.384 | 0.431 | 0.406 | 0.420 |
| eTour_en | 4 | 18 | 66 | 13 | 53 | 5 | 0.197 | 0.722 | 0.310 | 0.471 |
| iTrust | 4 | 7 | 58 | 0 | 58 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.194 | 0.384 | 0.238 | 0.297 |
| w. Avg. |  |  |  |  |  |  | 0.316 | 0.456 | 0.355 | 0.398 |

## Tolerant parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 73 | 28 | 45 | 37 | 0.384 | 0.431 | 0.406 | 0.420 |
| eTour_en | 4 | 18 | 66 | 13 | 53 | 5 | 0.197 | 0.722 | 0.310 | 0.471 |
| iTrust | 4 | 7 | 58 | 0 | 58 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.194 | 0.384 | 0.238 | 0.297 |
| w. Avg. |  |  |  |  |  |  | 0.316 | 0.456 | 0.355 | 0.398 |

- Pairs: 240; answers from {'ollama': 0, 'harness-cache': 240, 'lissa-rq1': 0}
- Without a <trace> tag: 36; cut at 4096 answer tokens: 6
- Per call: median 4.4 s (IQR 3.5-5.7 s, n = 240)
- Per requirement: median 139.2 s (IQR 94.7-179.6 s, n = 12)
