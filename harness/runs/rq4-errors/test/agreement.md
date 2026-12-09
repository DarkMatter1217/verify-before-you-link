# Agreement between coder A and coder B (Cohen's kappa)

Each coder gave every error one main code, without seeing the other's codes. Kappa corrects the share of equal codes for the agreement expected by chance.

| Errors | n | Same code | Expected by chance | Cohen's kappa |
|---|---|---|---|---|
| All errors | 100 | 95% | 21% | 0.94 |
| False links (groups K and R) | 68 | 93% | 27% | 0.90 |
| Correct links lost (group L) | 32 | 100% | 78% | 1.00 |
| Correct links lost, without those with no claims | 29 | 100% | 93% | 1.00 |
| Model qwen2.5-coder-14b | 50 | 92% | 19% | 0.90 |
| Model llama3.1-8b | 50 | 98% | 25% | 0.97 |
| All errors, without the 20 whose coder B notes coder A read first | 80 | 95% | 20% | 0.94 |

Coder A never opened coder B's label files before finishing, but did read coder B's short summary notes, which named codes for 20 errors not yet coded by coder A (listed in notes-seen-first.txt). The last row leaves those errors out.

## Codes that differ

| Item | Group | Coder A | Coder B |
|---|---|---|---|
| QW-K01 | false link kept | A3-SAME-OBJECT | A4-NO-LINK |
| QW-K09 | false link kept | A3-SAME-OBJECT | A4-NO-LINK |
| QW-K17 | false link kept | A3-SAME-OBJECT | A2-GOLD-GAP |
| QW-R02 | false link removed | A3-SAME-OBJECT | A4-NO-LINK |
| LL-R12 | false link removed | A4-NO-LINK | A3-SAME-OBJECT |

## All codes: coder A (rows) against coder B (columns)

| A \ B | A1-GENERIC | A2-GOLD-GAP | A3-SAME-OBJECT | A4-NO-LINK | B1-NO-CLAIMS | B2-NOT-A-NAME | B4-OVERCLAIM |
|---|---|---|---|---|---|---|---|
| A1-GENERIC | 11 |  |  |  |  |  |  |
| A2-GOLD-GAP |  | 12 |  |  |  |  |  |
| A3-SAME-OBJECT |  | 1 | 20 | 3 |  |  |  |
| A4-NO-LINK |  |  | 1 | 20 |  |  |  |
| B1-NO-CLAIMS |  |  |  |  | 3 |  |  |
| B2-NOT-A-NAME |  |  |  |  |  | 28 |  |
| B4-OVERCLAIM |  |  |  |  |  |  | 1 |
