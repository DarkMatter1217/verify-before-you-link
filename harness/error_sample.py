#!/usr/bin/env python3
"""RQ4: the error sample, the evidence sheets for coding it, and the agreement between the two coders.

Errors come from each model's best prompt (test-slice-setup.md) with claim verification at tau = 0.2, strict parsing.
Only links the model accepted can be verified, so there are three groups of errors:
  K  false link kept:    accepted, not in the gold standard, kept by verification (share >= tau)
  R  false link removed: accepted, not in the gold standard, removed by verification (share < tau)
  L  correct link lost:  accepted, in the gold standard, removed by verification (share < tau)
Per model, 17 errors are drawn from K, 17 from R and 16 from L (50 per model, 100 in all), at random with a fixed
seed. If a group has fewer errors than that, all of it is taken and the rest is filled from the other groups.

    python3 harness/error_sample.py sample  --slice test [--per-model 50] [--seed 5187] [--out DIR]
    python3 harness/error_sample.py sheets  --out DIR        # evidence sheets, one file per model
    python3 harness/error_sample.py agree   --out DIR        # Cohen's kappa between coder A and coder B
    python3 harness/error_sample.py results --out DIR        # counts of the final codes
    python3 harness/error_sample.py names   --out DIR        # cited names of all claims (no judgement needed)

Files in DIR: sample.csv, evidence-sheets-<model>.md, labels-coder-a.csv, labels-coder-b.csv, labels-final.csv,
agreement.md, final-codes.md. The codebook is DIR/codebook.md.
"""

import argparse
import collections
import csv
import json
import pathlib
import random
import re

import javaparse
import lissa_compat as lc

RUNS = lc.HARNESS / "runs"
TAU = 0.2
BEST = {"qwen2.5-coder-14b": "examples", "llama3.1-8b": "definition+summary"}  # test-slice-setup.md
SHORT = {"qwen2.5-coder-14b": "QW", "llama3.1-8b": "LL"}
GROUPS = [("K", "false link kept"), ("R", "false link removed"), ("L", "correct link lost")]
SHARES = {"K": 17, "R": 17, "L": 16}  # of 50 per model
TEXT_LIMIT = {"requirement": 2500, "answer": 2000, "outline": 2500, "element": 900, "code": 3000}
SHORT_OUTLINE = 700  # characters; a shorter outline (e.g. a servlet with only doGet and doPost) gets the code itself too


def run_folder(model, slice_name):
    return RUNS / f"{BEST[model]}__{model}__colab-l4__{slice_name}"


def groups_of(model, slice_name):
    """{'K': [...], 'R': [...], 'L': [...]}: the verified links of each error group, in a fixed order."""
    gold = {}
    groups = {letter: [] for letter, _ in GROUPS}
    for line in (run_folder(model, slice_name) / "verify-strict" / "links.jsonl").read_text().splitlines():
        record = json.loads(line)
        project = record["project"]
        if project not in gold:
            gold[project] = set(lc.load_gold(project))
        correct = (lc.link_id(record["requirement"]), lc.link_id(record["code"])) in gold[project]
        kept = record["share"] >= TAU
        if not correct:
            groups["K" if kept else "R"].append(record)
        elif not kept:
            groups["L"].append(record)
    for letter in groups:
        groups[letter].sort(key=lambda r: (r["project"], r["requirement"], r["code"]))
    return groups


def quotas(sizes, total):
    """How many to draw per group: the planned shares, scaled to total; a small group is taken whole and the
    remainder is spread over the other groups in turn (K, R, L)."""
    planned = {g: round(SHARES[g] * total / 50) for g in SHARES}
    planned[GROUPS[0][0]] += total - sum(planned.values())
    take = {g: min(planned[g], sizes[g]) for g in planned}
    missing = total - sum(take.values())
    while missing > 0 and any(take[g] < sizes[g] for g in take):
        for g, _ in GROUPS:
            if missing and take[g] < sizes[g]:
                take[g] += 1
                missing -= 1
    return take


def cmd_sample(args):
    rng = random.Random(args.seed)
    rows = []
    for model in BEST:
        groups = groups_of(model, args.slice)
        sizes = {g: len(v) for g, v in groups.items()}
        take = quotas(sizes, args.per_model)
        print(f"{model} ({BEST[model]}, {args.slice}): group sizes {sizes}; drawn {take}")
        for letter, name in GROUPS:
            for number, record in enumerate(rng.sample(groups[letter], take[letter]), 1):
                rows.append({"item": f"{SHORT[model]}-{letter}{number:02d}", "model": model, "prompt": BEST[model],
                             "slice": args.slice, "group": name, "project": record["project"],
                             "requirement": record["requirement"], "code": record["code"],
                             "share": f"{record['share']:.2f}", "claims": len(record["claims"])})
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "sample.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (out / "sample-info.json").write_text(json.dumps(
        {"slice": args.slice, "seed": args.seed, "per_model": args.per_model, "tau": TAU, "best_prompts": BEST,
         "group_sizes": {m: {g: len(v) for g, v in groups_of(m, args.slice).items()} for m in BEST}}, indent=1) + "\n")
    print(f"Wrote {len(rows)} items to {out / 'sample.csv'}")


def cut(text, limit):
    text = text.strip()
    return text if len(text) <= limit else text[:limit] + f"\n[... cut here; {len(text) - limit} more characters]"


def checked_code(java, identifier):
    """What the checker was shown for a cited name, and a note if a class name matched its constructor."""
    element = javaparse.element_code(java, identifier)
    if element is None:
        return None, ""
    name = javaparse.normalize_identifier(identifier)
    is_type = any(d.name == name for d in java.types)
    has_constructor = any(m.kind == "constructor" and name in m.names for d in java.types for m in d.members)
    note = " (the name is a class, but the checker was shown only its constructor)" if is_type and has_constructor else ""
    return element, note


def cmd_sheets(args):
    out = pathlib.Path(args.out)
    with open(out / "sample.csv", newline="", encoding="utf-8") as file:
        items = list(csv.DictReader(file))
    slice_name = items[0]["slice"]
    for model in BEST:
        run = run_folder(model, slice_name)
        records = {(r["project"], r["requirement"], r["code"]): r for r in
                   (json.loads(line) for line in (run / "verify-strict" / "links.jsonl").read_text().splitlines())}
        with open(run / "decisions.csv", newline="") as file:
            decisions = {(r["project"], r["requirement"], r["code"]): r for r in csv.DictReader(file)}
        wanted = {decisions[(i["project"], i["requirement"], i["code"])]["key"] for i in items if i["model"] == model}
        answers = {}
        with open(lc.HARNESS / "cache" / f"{model}__colab-l4.jsonl", encoding="utf-8") as file:
            for line in file:
                record = json.loads(line)
                if record["key"] in wanted:
                    answers[record["key"]] = record["answer"]
        texts, javas, gold = {}, {}, {}
        lines = [f"# Evidence sheets: {model}, prompt `{BEST[model]}`, {slice_name} slice", "",
                 "One section per error. Code each one with the codebook (codebook.md).", ""]
        for item in (i for i in items if i["model"] == model):
            project = item["project"]
            if project not in texts:
                texts[project] = {side: lc.load_artifacts(lc.DATASETS / project / side) for side in ("UC", "CC")}
                javas[project] = {}
                gold[project] = set(lc.load_gold(project))
            key = (project, item["requirement"], item["code"])
            record, decision = records[key], decisions[key]
            if item["code"] not in javas[project]:
                javas[project][item["code"]] = javaparse.parse(texts[project]["CC"][item["code"]])
            java = javas[project][item["code"]]
            requirement_id, code_id = lc.link_id(item["requirement"]), lc.link_id(item["code"])
            gold_files = sorted(c for r, c in gold[project] if r == requirement_id)
            linked_elsewhere = sorted(r for r, c in gold[project] if c == code_id and r != requirement_id)
            code_text = texts[project]["CC"][item["code"]]
            lines += [f"## {item['item']}: {item['group']}", "",
                      f"- Project: {project}. Requirement `{requirement_id}`, code file `{code_id}` "
                      f"(retrieval rank {decision['rank']} of 20; {len(code_text):,} characters).",
                      f"- In the gold standard: this link is {'a correct link' if (requirement_id, code_id) in gold[project] else 'NOT a link'}.",
                      f"- Gold-standard files of this requirement ({len(gold_files)}): "
                      + (", ".join(f"`{c}`" for c in gold_files) or "none"),
                      f"- Other requirements this code file is linked to in the gold standard ({len(linked_elsewhere)}): "
                      + (", ".join(f"`{r}`" for r in linked_elsewhere[:15]) + (" ..." if len(linked_elsewhere) > 15 else "")
                         if linked_elsewhere else "none"),
                      f"- Verification: {len(record['claims'])} claims, share of supported claims {record['share']:.2f} "
                      f"(kept if at least {TAU})" + ("" if record["claims_json_ok"] else "; the claims answer was not valid JSON"),
                      "", "**Requirement text**", "", "```text", cut(texts[project]["UC"][item["requirement"]],
                                                                    TEXT_LIMIT["requirement"]), "```", "",
                      "**Code file outline** (declarations, member signatures, first sentence of each Javadoc)", "",
                      "```java", cut(javaparse.summary(java), TEXT_LIMIT["outline"]), "```", ""]
            if len(javaparse.summary(java)) < SHORT_OUTLINE:
                lines += ["**The code itself** (shown because the outline says little)", "", "```java",
                          cut(code_text.lstrip("\ufeff"), TEXT_LIMIT["code"]), "```", ""]
            lines += [
                      "**The model's classification answer** (it accepted the link)", "", "```text",
                      cut(answers[decision["key"]], TEXT_LIMIT["answer"]), "```", "", "**Claims and checks**", ""]
            if not record["claims"]:
                lines += ["(no claims: the model returned an empty list)" if record["claims_json_ok"]
                          else "(no claims: the answer was not valid JSON)", ""]
            for number, claim in enumerate(record["claims"], 1):
                element, note = checked_code(java, claim["identifier"])
                lines += [f"{number}. Claim: {claim['claim']}", f"   - Cited name: `{claim['identifier']}`{note}",
                          f"   - Verdict: **{claim['verdict']}**"
                          + (f". Checker's reason: {claim.get('reason')}" if claim.get("reason") else "")]
                if element is None:
                    lines.append("   - The cited name is not declared in this file, so the claim failed without a check.")
                elif item["group"] == "correct link lost":
                    lines += ["   - Code the checker was shown:", "", "```java", cut(element, TEXT_LIMIT["element"]), "```"]
                lines.append("")
            lines += ["---", ""]
        (out / f"evidence-sheets-{model}.md").write_text("\n".join(lines), encoding="utf-8")
        print(f"Wrote {out / f'evidence-sheets-{model}.md'}")


def name_kind(identifier, file_text, project_names, java):
    """How a cited name relates to the file: for the claims that failed the name check, and the class-name cases."""
    raw = identifier.strip()
    if not raw:
        return "empty"
    if javaparse.element_code(java, raw) is not None:
        name = javaparse.normalize_identifier(raw)
        if any(d.name == name for d in java.types) and any(
                m.kind == "constructor" and name in m.names for d in java.types for m in d.members):
            return "declared: class name, checked against its constructor"
        return "declared" if raw == name else "declared after removing qualifiers or parameters"
    if not re.fullmatch(r"[A-Za-z_$][A-Za-z0-9_$]*", raw):
        return "not declared: an expression, call or several names"
    if re.search(r"\b" + re.escape(raw) + r"\b", file_text):
        return "not declared: a word used in the file (local variable, parameter, other class)"
    if raw in project_names:
        return "not declared: declared in another file of the project"
    return "not declared: found nowhere in the project (invented)"


def cmd_names(args):
    """Every claim of the verified test runs: how its cited name relates to the file, and the verdicts."""
    out = pathlib.Path(args.out)
    lines = ["# Cited names in all claims of the verified runs (no judgement needed)", "",
             "Made by `python3 harness/error_sample.py names`. Each claim cites one name; the identifier check passes "
             "only if the name (after dropping qualifiers and parameters) is declared in the code file.", ""]
    result = {}
    for model in BEST:
        for variant in ("baseline", BEST[model]):
            run = RUNS / f"{variant}__{model}__colab-l4__{args.slice}"
            records = [json.loads(line) for line in (run / "verify-strict" / "links.jsonl").read_text().splitlines()]
            texts, javas, names = {}, {}, {}
            kinds, verdicts = collections.Counter(), collections.Counter()
            for record in records:
                project = record["project"]
                if project not in texts:
                    texts[project] = lc.load_artifacts(lc.DATASETS / project / "CC")
                    javas[project] = {c: javaparse.parse(t) for c, t in texts[project].items()}
                    names[project] = set().union(*(javaparse.declared_identifiers(j) for j in javas[project].values()))
                for claim in record["claims"]:
                    kind = name_kind(claim["identifier"], texts[project][record["code"]], names[project],
                                     javas[project][record["code"]])
                    kinds[kind] += 1
                    verdicts[(kind, claim["verdict"])] += 1
            total = sum(kinds.values())
            result[f"{model} {variant}"] = {"claims": total, "kinds": dict(kinds),
                                            "verdicts": {f"{k} | {v}": n for (k, v), n in verdicts.items()}}
            lines += [f"## {model}, {variant} + verification ({len(records)} links, {total} claims)", "",
                      "| Cited name | Claims | Share | Verdicts |", "|---|---|---|---|"]
            for kind, n in kinds.most_common():
                detail = ", ".join(f"{v} {c}" for (k, v), c in sorted(verdicts.items(), key=lambda x: -x[1]) if k == kind)
                lines.append(f"| {kind} | {n} | {n / total:.0%} | {detail} |")
            lines.append("")
    (out / "cited-names.md").write_text("\n".join(lines), encoding="utf-8")
    (out / "cited-names.json").write_text(json.dumps(result, indent=1) + "\n")
    print("\n".join(lines))


def read_labels(path):
    with open(path, newline="", encoding="utf-8") as file:
        return {row["item"]: row for row in csv.DictReader(file)}


def kappa(pairs):
    """Cohen's kappa for a list of (code of coder A, code of coder B)."""
    n = len(pairs)
    observed = sum(a == b for a, b in pairs) / n
    count_a = collections.Counter(a for a, _ in pairs)
    count_b = collections.Counter(b for _, b in pairs)
    expected = sum(count_a[c] * count_b[c] for c in set(count_a) | set(count_b)) / (n * n)
    return observed, expected, (observed - expected) / (1 - expected) if expected < 1 else None  # one code only


def cmd_agree(args):
    out = pathlib.Path(args.out)
    a, b = read_labels(out / "labels-coder-a.csv"), read_labels(out / "labels-coder-b.csv")
    with open(out / "sample.csv", newline="", encoding="utf-8") as file:
        items = list(csv.DictReader(file))
    if set(a) != set(b) or set(a) != {i["item"] for i in items}:
        raise SystemExit("The two label files do not cover the same items as sample.csv.")
    lines = ["# Agreement between coder A and coder B (Cohen's kappa)", "",
             "Each coder gave every error one main code, without seeing the other's codes. "
             "Kappa corrects the share of equal codes for the agreement expected by chance.", "",
             "| Errors | n | Same code | Expected by chance | Cohen's kappa |", "|---|---|---|---|---|"]
    question = {"false link kept": "false", "false link removed": "false", "correct link lost": "lost"}
    subsets = [("All errors", items),
               ("False links (groups K and R)", [i for i in items if question[i["group"]] == "false"]),
               ("Correct links lost (group L)", [i for i in items if question[i["group"]] == "lost"]),
               ("Correct links lost, without those with no claims",
                [i for i in items if question[i["group"]] == "lost" and i["claims"] != "0"])]
    subsets += [(f"Model {m}", [i for i in items if i["model"] == m]) for m in BEST]
    seen_first = out / "notes-seen-first.txt"  # errors whose coder B notes coder A read before coding them
    if seen_first.exists():
        seen = set(seen_first.read_text(encoding="utf-8").split()) & {i["item"] for i in items}
        subsets.append((f"All errors, without the {len(seen)} whose coder B notes coder A read first",
                        [i for i in items if i["item"] not in seen]))
    result = {}
    for name, subset in subsets:
        pairs = [(a[i["item"]]["code"], b[i["item"]]["code"]) for i in subset]
        observed, expected, k = kappa(pairs)
        result[name] = {"n": len(pairs), "observed": observed, "expected": expected, "kappa": k}
        shown = f"{k:.2f}" if k is not None else "not defined (both coders used one code only)"
        lines.append(f"| {name} | {len(pairs)} | {observed:.0%} | {expected:.0%} | {shown} |")
    if seen_first.exists():
        lines += ["", f"Coder A never opened coder B's label files before finishing, but did read coder B's short "
                  f"summary notes, which named codes for {len(seen)} errors not yet coded by coder A "
                  f"(listed in {seen_first.name}). The last row leaves those errors out."]
    lines += ["", "## Codes that differ", "", "| Item | Group | Coder A | Coder B |", "|---|---|---|---|"]
    for i in items:
        if a[i["item"]]["code"] != b[i["item"]]["code"]:
            lines.append(f"| {i['item']} | {i['group']} | {a[i['item']]['code']} | {b[i['item']]['code']} |")
    codes = sorted({row["code"] for row in a.values()} | {row["code"] for row in b.values()})
    lines += ["", "## All codes: coder A (rows) against coder B (columns)", "",
              "| A \\ B | " + " | ".join(codes) + " |", "|---|" + "---|" * len(codes)]
    for code_a in codes:
        counts = [sum(1 for i in items if a[i["item"]]["code"] == code_a and b[i["item"]]["code"] == code_b)
                  for code_b in codes]
        lines.append(f"| {code_a} | " + " | ".join(str(c) if c else "" for c in counts) + " |")
    (out / "agreement.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (out / "agreement.json").write_text(json.dumps(result, indent=1) + "\n")
    print("\n".join(lines))


def cmd_results(args):
    out = pathlib.Path(args.out)
    final = read_labels(out / "labels-final.csv")
    with open(out / "sample.csv", newline="", encoding="utf-8") as file:
        items = list(csv.DictReader(file))
    lines = ["# RQ4 error codes: final counts", "",
             "Final code per error after the two coders compared their codes (labels-final.csv).",
             "Each model gave the same number of errors per group to the sample, although its groups differ in size "
             "(sample-info.json); the All column therefore weighs both models equally.", ""]
    for _, group in GROUPS:
        subset = [i for i in items if i["group"] == group]
        codes = collections.Counter(final[i["item"]]["code"] for i in subset)
        lines += [f"## {group} ({len(subset)} errors)", "", "| Code | " + " | ".join(SHORT[m] for m in BEST) + " | All |",
                  "|---|" + "---|" * (len(BEST) + 1)]
        for code, total in codes.most_common():
            per_model = [sum(1 for i in subset if i["model"] == m and final[i["item"]]["code"] == code) for m in BEST]
            lines.append(f"| {code} | " + " | ".join(str(c) for c in per_model) + f" | {total} |")
        lines.append("")
    (out / "final-codes.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    sample = commands.add_parser("sample")
    sample.add_argument("--slice", choices=["dev", "test"], required=True)
    sample.add_argument("--per-model", type=int, default=50)
    sample.add_argument("--seed", type=int, default=5187)
    names = commands.add_parser("names")
    names.add_argument("--slice", choices=["dev", "test"], default="test")
    for name in ("sample", "sheets", "agree", "results", "names"):
        (sample if name == "sample" else names if name == "names" else commands.add_parser(name)).add_argument(
            "--out", required=True)
    args = parser.parse_args()
    {"sample": cmd_sample, "sheets": cmd_sheets, "agree": cmd_agree, "results": cmd_results,
     "names": cmd_names}[args.command](args)


if __name__ == "__main__":
    main()
