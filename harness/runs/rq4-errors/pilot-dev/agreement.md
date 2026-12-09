# Agreement between coder A and coder B (Cohen's kappa)

Each coder gave every error one main code, without seeing the other's codes. Kappa corrects the share of equal codes for the agreement expected by chance.

| Errors | n | Same code | Expected by chance | Cohen's kappa |
|---|---|---|---|---|
| All errors | 20 | 100% | 23% | 1.00 |
| False links (groups K and R) | 14 | 100% | 34% | 1.00 |
| Correct links lost (group L) | 6 | 100% | 72% | 1.00 |
| Correct links lost, without those with no claims | 5 | 100% | 100% | not defined (both coders used one code only) |
| Model qwen2.5-coder-14b | 10 | 100% | 34% | 1.00 |
| Model llama3.1-8b | 10 | 100% | 22% | 1.00 |

## Codes that differ

| Item | Group | Coder A | Coder B |
|---|---|---|---|

## All codes: coder A (rows) against coder B (columns)

| A \ B | A1-GENERIC | A2-GOLD-GAP | A3-SAME-OBJECT | A4-NO-LINK | B1-NO-CLAIMS | B2-NOT-A-NAME |
|---|---|---|---|---|---|---|
| A1-GENERIC | 3 |  |  |  |  |  |
| A2-GOLD-GAP |  | 7 |  |  |  |  |
| A3-SAME-OBJECT |  |  | 2 |  |  |  |
| A4-NO-LINK |  |  |  | 2 |  |  |
| B1-NO-CLAIMS |  |  |  |  | 1 |  |
| B2-NOT-A-NAME |  |  |  |  |  | 5 |
