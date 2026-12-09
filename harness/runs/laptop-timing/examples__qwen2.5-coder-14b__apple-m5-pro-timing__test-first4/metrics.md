# examples with qwen2.5-coder:14b on apple-m5-pro-timing, test slice (first 4 per project)

## Strict parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 10 | 8 | 2 | 57 | 0.800 | 0.123 | 0.213 | 0.148 |
| eTour_en | 4 | 18 | 6 | 5 | 1 | 13 | 0.833 | 0.278 | 0.417 | 0.321 |
| iTrust | 4 | 7 | 5 | 0 | 5 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.544 | 0.134 | 0.210 | 0.156 |
| w. Avg. |  |  |  |  |  |  | 0.744 | 0.144 | 0.237 | 0.171 |

## Tolerant parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 10 | 8 | 2 | 57 | 0.800 | 0.123 | 0.213 | 0.148 |
| eTour_en | 4 | 18 | 6 | 5 | 1 | 13 | 0.833 | 0.278 | 0.417 | 0.321 |
| iTrust | 4 | 7 | 5 | 0 | 5 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.544 | 0.134 | 0.210 | 0.156 |
| w. Avg. |  |  |  |  |  |  | 0.744 | 0.144 | 0.237 | 0.171 |

- Pairs: 240; answers from {'ollama': 0, 'harness-cache': 240, 'lissa-rq1': 0}
- Without a <trace> tag: 120; cut at 4096 answer tokens: 0
- Per call: median 5.3 s (IQR 4.2-7.4 s, n = 240)
- Per requirement: median 122.1 s (IQR 115.2-149.1 s, n = 12)
