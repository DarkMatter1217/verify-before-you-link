# Missing answer tag: what it costs (RQ4)

Made by `python3 harness/missing_tag_cost.py`.

## Classification runs (test slice, 4,100 answers each; plain average over the three projects)

| Model | Prompt | No tag | No tag: starts with yes / no | Of the rest: last line yes / no / unreadable | Cut at 4,096 tokens | Strict P / R / F1 | Tolerant (start) P / R / F1 | Start or end P / R / F1 | Links added: tolerant (correct) / start or end (correct) |
|---|---|---|---|---|---|---|---|---|---|
| qwen2.5-coder-14b | baseline | 2684 (65%) | 195 / 2489 | 0 / 0 / 0 | 0 | 0.404 / 0.222 / 0.249 | 0.455 / 0.352 / 0.350 | 0.455 / 0.352 / 0.350 | 195 (132) / 195 (132) |
| qwen2.5-coder-14b | definition | 3086 (75%) | 149 / 2937 | 0 / 0 / 0 | 0 | 0.510 / 0.137 / 0.199 | 0.601 / 0.271 / 0.338 | 0.601 / 0.271 / 0.338 | 149 (114) / 149 (114) |
| qwen2.5-coder-14b | summary | 3099 (76%) | 307 / 2792 | 0 / 0 / 0 | 0 | 0.365 / 0.193 / 0.220 | 0.436 / 0.367 / 0.350 | 0.436 / 0.367 / 0.350 | 307 (176) / 307 (176) |
| qwen2.5-coder-14b | project | 3222 (79%) | 258 / 2964 | 0 / 0 / 0 | 0 | 0.425 / 0.172 / 0.213 | 0.504 / 0.353 / 0.361 | 0.504 / 0.353 / 0.361 | 258 (165) / 258 (165) |
| qwen2.5-coder-14b | examples | 1869 (46%) | 1 / 1868 | 0 / 0 / 0 | 0 | 0.570 / 0.275 / 0.322 | 0.571 / 0.277 / 0.323 | 0.571 / 0.277 / 0.323 | 1 (1) / 1 (1) |
| llama3.1-8b | baseline | 682 (17%) | 0 / 0 | 157 / 471 / 54 | 47 | 0.205 / 0.467 / 0.260 | 0.205 / 0.467 / 0.260 | 0.206 / 0.492 / 0.265 | 0 (0) / 157 (28) |
| llama3.1-8b | definition | 198 (5%) | 0 / 0 | 15 / 132 / 51 | 33 | 0.292 / 0.407 / 0.313 | 0.292 / 0.407 / 0.313 | 0.290 / 0.409 / 0.313 | 0 (0) / 15 (2) |
| llama3.1-8b | summary | 1037 (25%) | 0 / 0 | 221 / 779 / 37 | 33 | 0.216 / 0.420 / 0.257 | 0.216 / 0.420 / 0.257 | 0.220 / 0.459 / 0.267 | 0 (0) / 221 (45) |
| llama3.1-8b | project | 316 (8%) | 4 / 0 | 143 / 124 / 45 | 29 | 0.198 / 0.475 / 0.254 | 0.198 / 0.477 / 0.255 | 0.202 / 0.505 / 0.261 | 4 (2) / 147 (23) |
| llama3.1-8b | examples | 1 (0%) | 0 / 0 | 0 / 0 / 1 | 1 | 0.349 / 0.113 / 0.158 | 0.349 / 0.113 / 0.158 | 0.349 / 0.113 / 0.158 | 0 (0) / 0 (0) |
| llama3.1-8b | definition+summary | 295 (7%) | 0 / 0 | 16 / 241 / 38 | 28 | 0.316 / 0.372 / 0.312 | 0.316 / 0.372 / 0.312 | 0.317 / 0.379 / 0.314 | 0 (0) / 16 (6) |

## Verification runs (τ = 0.2)

| Model | Configuration | Strict P / R / F1 | Accepted links that would be added, never verified: tolerant (correct) / start or end (correct) |
|---|---|---|---|
| qwen2.5-coder-14b | baseline + verification | 0.491 / 0.171 / 0.220 | 195 (132) / 195 (132) |
| qwen2.5-coder-14b | examples + verification | 0.637 / 0.209 / 0.279 | 1 (1) / 1 (1) |
| llama3.1-8b | baseline + verification | 0.209 / 0.383 / 0.238 | 0 (0) / 157 (28) |
| llama3.1-8b | definition+summary + verification | 0.328 / 0.307 / 0.280 | 0 (0) / 16 (6) |
