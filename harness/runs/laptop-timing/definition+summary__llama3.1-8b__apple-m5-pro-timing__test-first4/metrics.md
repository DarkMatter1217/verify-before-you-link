# definition+summary with llama3.1:8b on apple-m5-pro-timing, test slice (first 4 per project)

## Strict parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 41 | 19 | 22 | 46 | 0.463 | 0.292 | 0.358 | 0.316 |
| eTour_en | 4 | 18 | 34 | 11 | 23 | 7 | 0.324 | 0.611 | 0.423 | 0.519 |
| iTrust | 4 | 7 | 26 | 0 | 26 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.262 | 0.301 | 0.261 | 0.278 |
| w. Avg. |  |  |  |  |  |  | 0.399 | 0.333 | 0.344 | 0.332 |

## Tolerant parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 41 | 19 | 22 | 46 | 0.463 | 0.292 | 0.358 | 0.316 |
| eTour_en | 4 | 18 | 34 | 11 | 23 | 7 | 0.324 | 0.611 | 0.423 | 0.519 |
| iTrust | 4 | 7 | 26 | 0 | 26 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.262 | 0.301 | 0.261 | 0.278 |
| w. Avg. |  |  |  |  |  |  | 0.399 | 0.333 | 0.344 | 0.332 |

- Pairs: 240; answers from {'ollama': 0, 'harness-cache': 240, 'lissa-rq1': 0}
- Without a <trace> tag: 18; cut at 4096 answer tokens: 2
- Per call: median 5.6 s (IQR 4.4-7.1 s, n = 240)
- Per requirement: median 128.1 s (IQR 114.9-140.5 s, n = 12)
