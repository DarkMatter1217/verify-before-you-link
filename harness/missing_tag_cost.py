#!/usr/bin/env python3
"""RQ4: what the "missing answer tag" error costs, for every configuration of the test slice.

LiSSA's rule (strict) counts an answer without a <trace>...</trace> tag as "no". The tolerant rule reads a "yes" or
"no" at the very start of such an answer instead. For each test run this script counts the answers without the tag,
splits them by how they start, counts the answers cut off at the 4,096-token answer limit, and scores the run with
both rules. The difference in F1 is what this error costs. Tolerant scores are used only here (see test-slice-setup.md).

Llama writes its decision differently when it leaves out the tag: almost always as a last line "<yes>" or "<no>"
(seen by reading the test answers). The tolerant rule only looks at the start of the answer, so a
third reading, "start or end", also takes a yes or no that stands alone on the last line (for example "<yes>" or
"the answer is: <no>"). It was added after looking at the answers, so it only describes; nothing is chosen with it.

For a verification run, the other readings would add accepted links that were never sent to verification, so only
the number of such links (and how many are correct) is reported, not a verified score.

    python3 harness/missing_tag_cost.py [--json harness/runs/test-missing-tag.json] [--markdown harness/runs/test-missing-tag.md]
"""

import argparse
import csv
import json
import pathlib
import re

import analyze
import evaluate
import lissa_compat as lc

RUNS = lc.HARNESS / "runs"
TAU = 0.2
RUNS_ON_TEST = {  # model tag: the prompts run on the test slice, and the two verified ones (test-slice-setup.md)
    "qwen2.5-coder-14b": (["baseline", "definition", "summary", "project", "examples"], ["baseline", "examples"]),
    "llama3.1-8b": (["baseline", "definition", "summary", "project", "examples", "definition+summary"],
                    ["baseline", "definition+summary"]),
}
LEADING = re.compile(r"\W*(yes|no)\b", re.IGNORECASE | re.ASCII)  # the same pattern as the tolerant rule
LAST_LINE = re.compile(r"^(?:.*\banswer is:?\s*)?\W*(yes|no)\W*$", re.IGNORECASE | re.ASCII)


def end_decision(answer):
    """'yes' or 'no' if the last non-empty line of the answer is only that word (possibly in brackets), else None."""
    lines = [line.strip() for line in answer.strip().splitlines() if line.strip()]
    match = LAST_LINE.match(lines[-1]) if lines else None
    return match.group(1).lower() if match else None


def start_or_end(row, answer):
    """The decision under the 'start or end' reading: the tolerant rule, then a yes or no alone on the last line."""
    if row["trace_tag"] == "True" or LEADING.match(answer):
        return row["related_tolerant"] == "True"
    return end_decision(answer) == "yes"


def folder(variant, model):
    return RUNS / f"{variant}__{model}__colab-l4__test"


def average(links, split):
    row = next(r for r in evaluate.evaluate(links, "judged", split)["projects"] if r["project"] == "Avg.")
    return {"p": row["p"], "r": row["r"], "f1": row["f1"]}


def answers_of(run):
    """The full answer text of each candidate pair, from the saved answers (decisions.csv keeps only the key)."""
    model = json.loads((run / "run.json").read_text())["args"]["model"]
    with open(run / "decisions.csv", newline="") as file:
        rows = list(csv.DictReader(file))  # one row per candidate pair; pairs with the same prompt share a key
    keys = {row["key"] for row in rows}
    texts = {}
    with open(lc.HARNESS / "cache" / f"{lc.model_tag(model)}__colab-l4.jsonl", encoding="utf-8") as file:
        for line in file:
            record = json.loads(line)
            if record["key"] in keys and record.get("kind", "classify") == "classify":
                texts[record["key"]] = record["answer"]
    return rows, texts


def classification_row(model, variant):
    run = folder(variant, model)
    rows, texts = answers_of(run)
    missing = [r for r in rows if r["trace_tag"] != "True"]
    starts = {"yes": 0, "no": 0, "neither": 0}
    ends = {"yes": 0, "no": 0, "neither": 0}
    for r in missing:
        match = LEADING.match(texts[r["key"]])
        starts[match.group(1).lower() if match else "neither"] += 1
        if not match:
            ends[end_decision(texts[r["key"]]) or "neither"] += 1
    gold = {p: set(lc.load_gold(p)) for p in {r["project"] for r in rows}}
    gained = [r for r in rows if r["related_tolerant"] == "True" and r["related_strict"] != "True"]
    gained_correct = sum((lc.link_id(r["requirement"]), lc.link_id(r["code"])) in gold[r["project"]] for r in gained)
    _, strict, split = analyze.load(str(run), "strict")
    _, tolerant, _ = analyze.load(str(run), "tolerant")
    either = {p: set() for p in strict}
    added_either = added_either_correct = 0
    for r in rows:
        if start_or_end(r, texts[r["key"]]):
            link = (lc.link_id(r["requirement"]), lc.link_id(r["code"]))
            either[r["project"]].add(link)
            if r["related_strict"] != "True":
                added_either += 1
                added_either_correct += link in gold[r["project"]]
    return {"model": model, "prompt": variant, "answers": len(rows), "no_tag": len(missing),
            "no_tag_starts_yes": starts["yes"], "no_tag_starts_no": starts["no"], "no_tag_neither": starts["neither"],
            "cut_at_limit": sum(r["done_reason"] == "length" for r in rows),
            "no_tag_other_ends_yes": ends["yes"], "no_tag_other_ends_no": ends["no"], "no_tag_unreadable": ends["neither"],
            "links_added_by_tolerant": len(gained), "of_these_correct": gained_correct,
            "links_added_by_start_or_end": added_either, "of_these_correct_start_or_end": added_either_correct,
            "strict": average(strict, split), "tolerant": average(tolerant, split),
            "start_or_end": average(either, split)}


def verification_row(model, variant, classification):
    run = folder(variant, model)
    _, verified, split = analyze.load(f"{run}@tau={TAU}", "strict")
    return {"model": model, "prompt": variant + " + verification", "strict_verified": average(verified, split),
            "unverified_links_tolerant_would_add": classification["links_added_by_tolerant"],
            "of_these_correct": classification["of_these_correct"],
            "unverified_links_start_or_end_would_add": classification["links_added_by_start_or_end"],
            "of_these_correct_start_or_end": classification["of_these_correct_start_or_end"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--json")
    parser.add_argument("--markdown")
    args = parser.parse_args()
    out, lines = {"classification": [], "verification": []}, []
    lines += ["## Classification runs (test slice, 4,100 answers each; plain average over the three projects)", "",
              "| Model | Prompt | No tag | No tag: starts with yes / no | Of the rest: last line yes / no / unreadable | "
              "Cut at 4,096 tokens | Strict P / R / F1 | Tolerant (start) P / R / F1 | Start or end P / R / F1 | "
              "Links added: tolerant (correct) / start or end (correct) |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    by_prompt = {}
    for model, (prompts, verified) in RUNS_ON_TEST.items():
        for variant in prompts:
            row = classification_row(model, variant)
            by_prompt[(model, variant)] = row
            out["classification"].append(row)
            prf = lambda x: f"{x['p']:.3f} / {x['r']:.3f} / {x['f1']:.3f}"
            lines.append(f"| {model} | {variant} | {row['no_tag']} ({row['no_tag'] / row['answers']:.0%}) | "
                         f"{row['no_tag_starts_yes']} / {row['no_tag_starts_no']} | "
                         f"{row['no_tag_other_ends_yes']} / {row['no_tag_other_ends_no']} / {row['no_tag_unreadable']} | "
                         f"{row['cut_at_limit']} | {prf(row['strict'])} | {prf(row['tolerant'])} | {prf(row['start_or_end'])} | "
                         f"{row['links_added_by_tolerant']} ({row['of_these_correct']}) / "
                         f"{row['links_added_by_start_or_end']} ({row['of_these_correct_start_or_end']}) |")
    lines += ["", "## Verification runs (\u03c4 = 0.2)", "",
              "| Model | Configuration | Strict P / R / F1 | Accepted links that would be added, never verified: tolerant (correct) / start or end (correct) |",
              "|---|---|---|---|"]
    for model, (prompts, verified) in RUNS_ON_TEST.items():
        for variant in verified:
            row = verification_row(model, variant, by_prompt[(model, variant)])
            out["verification"].append(row)
            s = row["strict_verified"]
            lines.append(f"| {model} | {row['prompt']} | {s['p']:.3f} / {s['r']:.3f} / {s['f1']:.3f} | "
                         f"{row['unverified_links_tolerant_would_add']} ({row['of_these_correct']}) / "
                         f"{row['unverified_links_start_or_end_would_add']} ({row['of_these_correct_start_or_end']}) |")
    text = "\n".join(lines) + "\n"
    print(text)
    if args.json:
        pathlib.Path(args.json).write_text(json.dumps(out, indent=1) + "\n")
    if args.markdown:
        pathlib.Path(args.markdown).write_text("# Missing answer tag: what it costs (RQ4)\n\n"
                                               "Made by `python3 harness/missing_tag_cost.py`.\n\n" + text)


if __name__ == "__main__":
    main()
