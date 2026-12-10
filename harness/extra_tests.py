#!/usr/bin/env python3
"""Two extra RQ3 analyses, not part of the frozen plan in harness/test-slice-setup.md.

1. within-prompt: does verification help or hurt WITHIN the same prompt? Per model, two comparisons:
   baseline vs baseline + verification, and best prompt vs best prompt + verification.
   Same test as analyze.py (two-sided Wilcoxon signed-rank on the F1 of each requirement, requirements without
   gold links left out), with Holm's correction over these two comparisons of one model. This is a separate group
   of tests: the frozen tests (every result against the baseline) are not changed.

2. no-claims-keep (exploratory): the frozen rule removes a link for which the model gave no claims (share 0).
   Here such links are kept instead, at the same tau, to see how much recall verification loses only because no
   claims came back. "No claims" means the claims answer was not valid JSON, or it was valid but had an empty list.
   Nothing is tested here; the numbers only describe.

    python3 harness/extra_tests.py within-prompt [--json harness/runs/test-within-prompt.json]
    python3 harness/extra_tests.py no-claims-keep [--json harness/runs/test-no-claims-keep.json]

Both use the strict (LiSSA) parsing and tau = 0.2, as frozen in test-slice-setup.md.
"""

import argparse
import json
import pathlib

import numpy as np
from scipy import stats

import analyze
import evaluate
import lissa_compat as lc

RUNS = lc.HARNESS / "runs"
TAU = 0.2
PARSER = "strict"
MODELS = {  # model tag: best prompt, as frozen in test-slice-setup.md
    "qwen2.5-coder-14b": "examples",
    "llama3.1-8b": "definition+summary",
}


def run_folder(variant, model):
    return RUNS / f"{variant}__{model}__colab-l4__test"


def compare(base_result, other_result):
    """One Wilcoxon comparison, computed exactly as in analyze.py's test command."""
    base_name, base_links, base_split = analyze.load(base_result, PARSER)
    name, links, split = analyze.load(other_result, PARSER)
    if split != base_split:
        raise SystemExit(f"{name} judged other requirements than {base_name}.")
    base = analyze.per_requirement(base_links, base_split, "exclude")
    other = analyze.per_requirement(links, split, "exclude")
    keys = sorted(base)
    differences = np.array([other[k] - base[k] for k in keys])
    p = float(stats.wilcoxon([other[k] for k in keys], [base[k] for k in keys],
                             alternative="two-sided").pvalue) if np.any(differences != 0) else 1.0
    f1 = {n: analyze.average_f1(evaluate.evaluate(l, "judged", s))
          for n, l, s in ((base_name, base_links, base_split), (name, links, split))}
    return {"comparison": f"{name} vs {base_name}", "n": len(keys), "changed": int(np.count_nonzero(differences)),
            "average_f1_base": f1[base_name], "average_f1_other": f1[name],
            "mean_diff": float(differences.mean()), "median_diff": float(np.median(differences)),
            "p": p, "r": analyze.rank_biserial(differences)}


def cmd_within_prompt(args):
    out = {}
    print("Verification within the same prompt (strict parsing, tau 0.2). Two-sided Wilcoxon on the F1 of each "
          "requirement; Holm over the 2 comparisons of each model.\n")
    print("| Model | Comparison | n | changed | avg F1 without | avg F1 with | mean \u0394F1 | median \u0394F1 | p | p (Holm) | r | significant |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for model, best in MODELS.items():
        rows = []
        for variant in ("baseline", best):
            folder = str(run_folder(variant, model))
            rows.append({"prompt": variant, **compare(folder, f"{folder}@tau={TAU}")})
        for row, adjusted in zip(rows, analyze.holm([row["p"] for row in rows])):
            row["p_holm"] = adjusted
            print(f"| {model} | {row['prompt']} vs {row['prompt']} + verification | {row['n']} | {row['changed']} | "
                  f"{row['average_f1_base']:.3f} | {row['average_f1_other']:.3f} | {row['mean_diff']:+.3f} | "
                  f"{row['median_diff']:+.3f} | {row['p']:.2g} | {row['p_holm']:.2g} | {row['r']:+.2f} | "
                  f"{'yes' if row['p_holm'] < analyze.ALPHA else 'no'} |")
        out[model] = rows
    if args.json:
        pathlib.Path(args.json).write_text(json.dumps(out, indent=1) + "\n")


def scores(links, split):
    result = evaluate.evaluate(links, "judged", split)
    average = next(row for row in result["projects"] if row["project"] == "Avg.")
    return {"p": average["p"], "r": average["r"], "f1": average["f1"],
            "links": sum(len(v) for v in links.values())}


def cmd_no_claims_keep(args):
    out = {}
    print("Exploratory: links without claims kept instead of removed (strict parsing, tau 0.2). Plain average over "
          "the three projects.\n")
    print("| Model | Prompt | Verified links | No claims (invalid JSON / empty list) | of these, correct links | "
          "No verification: P / R / F1 | Frozen rule: P / R / F1 | No claims kept: P / R / F1 |")
    print("|---|---|---|---|---|---|---|---|")
    for model, best in MODELS.items():
        for variant in ("baseline", best):
            folder = run_folder(variant, model)
            _, unverified, split = analyze.load(str(folder), PARSER)
            _, frozen, _ = analyze.load(f"{folder}@tau={TAU}", PARSER)
            gold = {p: set(lc.load_gold(p)) for p in unverified}
            kept = {p: set(v) for p, v in frozen.items()}
            invalid = empty = correct = verified = 0
            for line in (folder / f"verify-{PARSER}" / "links.jsonl").read_text().splitlines():
                record = json.loads(line)
                verified += 1
                if record["claims"]:
                    continue
                link = (lc.link_id(record["requirement"]), lc.link_id(record["code"]))
                kept[record["project"]].add(link)
                invalid += not record["claims_json_ok"]
                empty += record["claims_json_ok"]
                correct += link in gold[record["project"]]
            row = {"model": model, "prompt": variant, "verified_links": verified, "no_claims": invalid + empty,
                   "invalid_json": invalid, "empty_list": empty, "no_claims_correct": correct,
                   "no_verification": scores(unverified, split), "frozen_rule": scores(frozen, split),
                   "no_claims_kept": scores(kept, split)}
            fmt = lambda s: f"{s['p']:.3f} / {s['r']:.3f} / {s['f1']:.3f}"
            print(f"| {model} | {variant} | {verified} | {invalid + empty} ({invalid} / {empty}) | {correct} | "
                  f"{fmt(row['no_verification'])} | {fmt(row['frozen_rule'])} | {fmt(row['no_claims_kept'])} |")
            out.setdefault(model, []).append(row)
    if args.json:
        pathlib.Path(args.json).write_text(json.dumps(out, indent=1) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("within-prompt", "no-claims-keep"):
        commands.add_parser(name).add_argument("--json", help="also write the rows to this file")
    args = parser.parse_args()
    {"within-prompt": cmd_within_prompt, "no-claims-keep": cmd_no_claims_keep}[args.command](args)


if __name__ == "__main__":
    main()
