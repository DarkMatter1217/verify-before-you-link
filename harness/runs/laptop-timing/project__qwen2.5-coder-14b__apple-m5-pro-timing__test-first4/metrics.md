# project with qwen2.5-coder:14b on apple-m5-pro-timing, test slice (first 4 per project)

## Strict parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 6 | 3 | 3 | 62 | 0.500 | 0.046 | 0.085 | 0.056 |
| eTour_en | 4 | 18 | 8 | 3 | 5 | 15 | 0.375 | 0.167 | 0.231 | 0.188 |
| iTrust | 4 | 7 | 2 | 0 | 2 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.292 | 0.071 | 0.105 | 0.081 |
| w. Avg. |  |  |  |  |  |  | 0.436 | 0.067 | 0.107 | 0.078 |

## Tolerant parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 13 | 9 | 4 | 56 | 0.692 | 0.138 | 0.231 | 0.165 |
| eTour_en | 4 | 18 | 17 | 12 | 5 | 6 | 0.706 | 0.667 | 0.686 | 0.674 |
| iTrust | 4 | 7 | 4 | 0 | 4 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.466 | 0.268 | 0.305 | 0.280 |
| w. Avg. |  |  |  |  |  |  | 0.641 | 0.233 | 0.304 | 0.254 |

- Pairs: 240; answers from {'ollama': 0, 'harness-cache': 240, 'lissa-rq1': 0}
- Without a <trace> tag: 202; cut at 4096 answer tokens: 0
- Per call: median 4.5 s (IQR 3.4-6.5 s, n = 240)
- Per requirement: median 112.9 s (IQR 94.2-130.3 s, n = 12)
