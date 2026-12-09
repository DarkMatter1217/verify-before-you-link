# project with llama3.1:8b on apple-m5-pro-timing, test slice (first 4 per project)

## Strict parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 78 | 30 | 48 | 35 | 0.385 | 0.462 | 0.420 | 0.444 |
| eTour_en | 4 | 18 | 75 | 12 | 63 | 6 | 0.160 | 0.667 | 0.258 | 0.408 |
| iTrust | 4 | 7 | 60 | 0 | 60 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.182 | 0.376 | 0.226 | 0.284 |
| w. Avg. |  |  |  |  |  |  | 0.310 | 0.467 | 0.355 | 0.402 |

## Tolerant parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 79 | 30 | 49 | 35 | 0.380 | 0.462 | 0.417 | 0.442 |
| eTour_en | 4 | 18 | 75 | 12 | 63 | 6 | 0.160 | 0.667 | 0.258 | 0.408 |
| iTrust | 4 | 7 | 60 | 0 | 60 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.180 | 0.376 | 0.225 | 0.284 |
| w. Avg. |  |  |  |  |  |  | 0.306 | 0.467 | 0.353 | 0.401 |

- Pairs: 240; answers from {'ollama': 0, 'harness-cache': 240, 'lissa-rq1': 0}
- Without a <trace> tag: 16; cut at 4096 answer tokens: 2
- Per call: median 5.1 s (IQR 4.0-6.5 s, n = 240)
- Per requirement: median 111.6 s (IQR 106.2-128.5 s, n = 12)
