# Cited names in all claims of the verified runs (no judgement needed)

Made by `python3 harness/error_sample.py names`. Each claim cites one name; the identifier check passes only if the name (after dropping qualifiers and parameters) is declared in the code file.

## qwen2.5-coder-14b, baseline + verification (720 links, 2803 claims)

| Cited name | Claims | Share | Verdicts |
|---|---|---|---|
| declared | 1876 | 67% | supported 896, unclear 658, unsupported 322 |
| not declared: a word used in the file (local variable, parameter, other class) | 524 | 19% | identifier-not-declared 524 |
| declared: class name, checked against its constructor | 230 | 8% | unclear 105, unsupported 67, supported 58 |
| not declared: an expression, call or several names | 140 | 5% | identifier-not-declared 140 |
| declared after removing qualifiers or parameters | 29 | 1% | supported 17, unclear 7, unsupported 5 |
| not declared: found nowhere in the project (invented) | 4 | 0% | identifier-not-declared 4 |

## qwen2.5-coder-14b, examples + verification (552 links, 2315 claims)

| Cited name | Claims | Share | Verdicts |
|---|---|---|---|
| declared | 1506 | 65% | supported 838, unclear 424, unsupported 244 |
| not declared: a word used in the file (local variable, parameter, other class) | 495 | 21% | identifier-not-declared 495 |
| declared: class name, checked against its constructor | 159 | 7% | unclear 71, unsupported 51, supported 37 |
| not declared: an expression, call or several names | 136 | 6% | identifier-not-declared 136 |
| declared after removing qualifiers or parameters | 13 | 1% | supported 12, unsupported 1 |
| not declared: found nowhere in the project (invented) | 5 | 0% | identifier-not-declared 5 |
| not declared: declared in another file of the project | 1 | 0% | identifier-not-declared 1 |

## llama3.1-8b, baseline + verification (3162 links, 15777 claims)

| Cited name | Claims | Share | Verdicts |
|---|---|---|---|
| declared | 6732 | 43% | supported 4662, unsupported 2006, unclear 64 |
| not declared: an expression, call or several names | 3114 | 20% | identifier-not-declared 3114 |
| not declared: a word used in the file (local variable, parameter, other class) | 2890 | 18% | identifier-not-declared 2890 |
| declared after removing qualifiers or parameters | 1801 | 11% | supported 1314, unsupported 481, unclear 6 |
| declared: class name, checked against its constructor | 840 | 5% | supported 521, unsupported 311, unclear 8 |
| empty | 304 | 2% | identifier-not-declared 304 |
| not declared: found nowhere in the project (invented) | 78 | 0% | identifier-not-declared 78 |
| not declared: declared in another file of the project | 18 | 0% | identifier-not-declared 18 |

## llama3.1-8b, definition+summary + verification (1440 links, 7184 claims)

| Cited name | Claims | Share | Verdicts |
|---|---|---|---|
| declared | 2865 | 40% | supported 2015, unsupported 819, unclear 31 |
| not declared: an expression, call or several names | 1770 | 25% | identifier-not-declared 1770 |
| not declared: a word used in the file (local variable, parameter, other class) | 1381 | 19% | identifier-not-declared 1381 |
| declared after removing qualifiers or parameters | 772 | 11% | supported 576, unsupported 193, unclear 3 |
| declared: class name, checked against its constructor | 258 | 4% | supported 140, unsupported 114, unclear 4 |
| empty | 96 | 1% | identifier-not-declared 96 |
| not declared: found nowhere in the project (invented) | 34 | 0% | identifier-not-declared 34 |
| not declared: declared in another file of the project | 8 | 0% | identifier-not-declared 8 |
