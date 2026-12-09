# definition with qwen2.5-coder:14b on apple-m5-pro-timing, test slice (first 4 per project)

## Strict parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 9 | 7 | 2 | 58 | 0.778 | 0.108 | 0.189 | 0.130 |
| eTour_en | 4 | 18 | 7 | 6 | 1 | 12 | 0.857 | 0.333 | 0.480 | 0.380 |
| iTrust | 4 | 7 | 0 | 0 | 0 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.545 | 0.147 | 0.223 | 0.170 |
| w. Avg. |  |  |  |  |  |  | 0.733 | 0.144 | 0.233 | 0.170 |

## Tolerant parsing

| Project | Reqs | Gold | Pred. | TP | FP | FN | P | R | F1 | F2 |
|---|---|---|---|---|---|---|---|---|---|---|
| SMOS | 4 | 65 | 12 | 10 | 2 | 55 | 0.833 | 0.154 | 0.260 | 0.184 |
| eTour_en | 4 | 18 | 11 | 9 | 2 | 9 | 0.818 | 0.500 | 0.621 | 0.542 |
| iTrust | 4 | 7 | 0 | 0 | 0 | 7 | 0.000 | 0.000 | 0.000 | 0.000 |
| Avg. |  |  |  |  |  |  | 0.551 | 0.218 | 0.293 | 0.242 |
| w. Avg. |  |  |  |  |  |  | 0.765 | 0.211 | 0.312 | 0.241 |

- Pairs: 240; answers from {'ollama': 0, 'harness-cache': 240, 'lissa-rq1': 0}
- Without a <trace> tag: 179; cut at 4096 answer tokens: 0
- Per call: median 5.0 s (IQR 3.9-6.6 s, n = 240)
- Per requirement: median 117.1 s (IQR 103.7-128.9 s, n = 12)
