#!/usr/bin/env python3
"""RQ4: time the RQ2 prompts and the RQ3 verification on this laptop, with fresh calls.

RQ4 asks what runtime per requirement each configuration needs on a laptop. This script runs a sample of the test
slice on this Mac with the frozen choices of harness/test-slice-setup.md, through run.py and verify.py unchanged:

- per model, every prompt that ran on the test slice (RQ2), then claim verification of the baseline and of the
  model's best prompt (RQ3);
- the first N test requirements of each project (default 4, so 12 requirements and 240 candidate pairs).

What is measured, from the timing Ollama returns with every answer:
- a call's time is Ollama's total_duration minus its load_duration, so model loading is left out;
- a requirement's time is the sum over its 20 candidate pairs; with verification, plus the claims and check calls of
  the links it accepted (LiSSA's strict parsing, as frozen);
- tokens per requirement are Ollama's prompt_eval_count and eval_count.

The answers go to their own cache file, harness/cache/<model>__<chip>-timing.jsonl. No answer from Colab, RQ1 or an
earlier laptop run is ever reused: every timed answer was asked on this Mac for this measurement. A call keeps the
time it took when it was asked, so stopping and continuing changes nothing. A call that two configurations share
(the claims of a link both accept) counts for both, as each configuration would need it on its own.

    python3 harness/laptop_timing.py --dry-run       # checks and plan; asks nothing
    python3 harness/laptop_timing.py                  # the whole sample (about 4-6 hours)
    python3 harness/laptop_timing.py --hours 3        # stop after 3 hours; the same command continues
    python3 harness/laptop_timing.py --report-only    # rebuild the tables from the saved answers
    python3 harness/laptop_timing.py --report-only --chip apple-m5-pro   # the same on another Mac

Outputs in harness/runs/laptop-timing/: timing.md (the tables), calls.csv (one row per timed call), requirements.csv
(one row per requirement and configuration), environment.json, steps.jsonl, driver.log, the run.py and verify.py run
folders, and gzipped copies of the saved answers (answers/) and Ollama's server log (ollama-logs/).
"""

import argparse
import csv
import datetime
import gzip
import json
import os
import pathlib
import platform
import re
import shutil
import statistics
import subprocess
import sys
import time
import urllib.error
import urllib.parse

HARNESS = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HARNESS))
try:
    import evaluate
    import javaparse
    import lissa_compat as lc
    import llm
    import run as run_py
    import verify as verify_py
    from variants import VARIANTS
except ImportError as error:
    sys.exit(f"{error}\nSet up the Python environment first: pip install -r harness/requirements.txt")

OUT = HARNESS / "runs" / "laptop-timing"
SLICE = "test"
OLLAMA_VERSION = "0.40.14"  # the version of the laptop's RQ1 run (rq1-laptop/timing.md)
EXPECTED_CHIP = "apple-m5-pro"
LOAD_SECONDS = 1.0  # a call whose load_duration is longer than this included loading the model
DASH = "\u2014"  # shown for an empty table cell

# The frozen choices (harness/test-slice-setup.md): the prompts run on the test slice and the best prompt,
# which is verified
MODELS = {
    "qwen2.5-coder:14b": {"digest": "9ec8897f747e246e970bc5cfdda85d22f1123dc2e3d34978a010a75968716849",
                          "prompts": ["baseline", "definition", "summary", "project", "examples"],
                          "best": "examples"},
    "llama3.1:8b": {"digest": "46e0c10c039e019119339687c3c1757cc81b9da49709a3b3924863ba87ca666e",
                    "prompts": ["baseline", "definition", "summary", "project", "examples", "definition+summary"],
                    "best": "definition+summary"},
}

# SHA-256 of the inputs the test slice used: harness/test-slice-setup.md, and the summaries from the test runs' run.json
FROZEN_FILES = {
    "data/split.json": "f62dd9ab7d3c63a8f53994eb3da1bfeb600152b06156a2be2e51e20d05505e33",
    "data/candidates-rq1.json": "7cde755d62b57db7a2f2bdae62ad88992f233b845495107e69cda9ee8b6a6b14",
    "data/summaries-SMOS.json": "b772643e5983e45dbb47807f1f1999d00644cafda389761390030b4109fe7eaa",
    "data/summaries-eTour_en.json": "09644d6471cffb7fdb3293b369f2cfb6ff50852b9c57192cd38f110f99b7f5c6",
    "data/summaries-iTrust.json": "eb6d346318984f539da385ec90edc7c5c33ae586007b31824d71dd5925af51ea",
    "prompts/definition.txt": "feeac325a38475d0",
    "prompts/project-SMOS.txt": "a3e7140aef47aa99",
    "prompts/project-eTour_en.txt": "5cfd4874c62937e2",
    "prompts/project-iTrust.txt": "cfed41a06991d6a6",
    "prompts/examples-SMOS.txt": "56b637814b50d714",
    "prompts/examples-eTour_en.txt": "9227d00d8a011cb2",
    "prompts/examples-iTrust.txt": "8db381c32db87ff4",
    "prompts/claims.txt": "908d580239517476",
    "prompts/check.txt": "1b494b20cfa7e01c",
}

# Ollama server settings of the laptop's RQ1 run (its server log): one request at a time, flash attention off,
# default KV cache, no server-wide context length (every request sends num_ctx 16384)
SERVER_SETTINGS = {"OLLAMA_NUM_PARALLEL": "1", "OLLAMA_FLASH_ATTENTION": "false", "OLLAMA_KV_CACHE_TYPE": ""}
APP_SERVER_LOG = pathlib.Path.home() / ".ollama" / "logs" / "server.log"


class Stop(Exception):
    """Ends the measurement early; the same command continues later."""


def now():
    return datetime.datetime.now().isoformat(timespec="seconds")


def sh(command):
    try:
        return subprocess.run(command, capture_output=True, text=True, timeout=60).stdout
    except (OSError, subprocess.SubprocessError):
        return ""


def sha256(path):
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def device_label(chip=None):
    """The cache and run-folder name of this measurement: the chip plus '-timing', so nothing else is reused."""
    return f"{chip or llm.device_name()}-timing"


def verified(model):
    return ["baseline", MODELS[model]["best"]]


def run_id(variant, model, device, per_project):
    return f"{variant}__{lc.model_tag(model)}__{device}__{SLICE}-first{per_project}"


# ---------------------------------------------------------------------------------------------------------------
# Conditions on this Mac


def power_state():
    """Power source and Low Power Mode, from pmset."""
    battery = sh(["pmset", "-g", "batt"])
    source = "AC" if "AC Power" in battery else "battery" if "Battery Power" in battery else "unknown"
    settings = sh(["pmset", "-g"])
    low = re.search(r"^\s*lowpowermode\s+(\d+)", settings, re.M)
    mode = re.search(r"^\s*powermode\s+(\d+)", settings, re.M)
    low_power = bool(low and low.group(1) == "1") or bool(mode and mode.group(1) == "1")
    return {"source": source, "low_power_mode": low_power}


def server_settings(log_path):
    """The OLLAMA_* settings of the last 'server config' line in an Ollama server log, or None."""
    if not log_path or not pathlib.Path(log_path).exists():
        return None
    found = None
    with open(log_path, errors="replace") as file:
        for line in file:
            if 'msg="server config"' in line:
                found = line
    if found is None:
        return None
    return {name: value for name, value in re.findall(r"(OLLAMA_[A-Z_]+):([^\s\]]*)", found)}


def settings_differ(settings):
    """The settings that differ from RQ1's laptop server."""
    return {name: settings.get(name) for name, wanted in SERVER_SETTINGS.items()
            if (settings.get(name) or "") not in (wanted, "0" if wanted == "false" else wanted)}


def ollama_version(url):
    try:
        return llm.ollama(url, "/api/version", timeout=10).get("version")
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        return None


def start_server(url, log_dir):
    """Starts 'ollama serve' with the settings of RQ1's laptop run, logging into the timing folder."""
    binary = shutil.which("ollama") or "/Applications/Ollama.app/Contents/Resources/ollama"
    env = {name: value for name, value in os.environ.items()
           if name not in ("OLLAMA_CONTEXT_LENGTH", "OLLAMA_KV_CACHE_TYPE", "OLLAMA_FLASH_ATTENTION",
                           "OLLAMA_NUM_PARALLEL", "OLLAMA_MAX_LOADED_MODELS", "OLLAMA_KEEP_ALIVE")}
    env.update({"OLLAMA_NUM_PARALLEL": "1", "OLLAMA_FLASH_ATTENTION": "false"})
    address = urllib.parse.urlparse(url)
    env["OLLAMA_HOST"] = f"{address.hostname}:{address.port or 11434}"
    log_dir.mkdir(parents=True, exist_ok=True)
    log_path = log_dir / f"ollama-serve-{datetime.datetime.now():%Y%m%d-%H%M%S}.log"
    process = subprocess.Popen([binary, "serve"], env=env, stdout=open(log_path, "w"), stderr=subprocess.STDOUT)
    for _ in range(60):
        if ollama_version(url):
            return process, log_path
        time.sleep(1)
    process.terminate()
    sys.exit(f"Ollama did not start; see {log_path}")


def unload_all(url):
    for model in llm.ollama(url, "/api/ps", timeout=30).get("models", []):
        llm.ollama(url, "/api/generate", {"model": model["name"], "keep_alive": 0, "stream": False}, timeout=300)


def gpu_snapshot(url):
    try:
        return [{"name": m["name"], "size": m.get("size"), "size_vram": m.get("size_vram"),
                 "context_length": m.get("context_length")}
                for m in llm.ollama(url, "/api/ps", timeout=30).get("models", [])]
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        return None


def load_on_gpu(url, model):
    """Loads the model alone, with RQ1's context size, and returns its share on the GPU (1.0 = all of it)."""
    unload_all(url)
    llm.ollama(url, "/api/generate", {"model": model, "prompt": "", "keep_alive": "15m", "stream": False,
                                      "options": {"num_ctx": lc.NUM_CTX}}, timeout=900)
    for entry in gpu_snapshot(url) or []:
        if entry["name"] == model and entry["size"] and entry["size_vram"] is not None:
            return entry["size_vram"] / entry["size"]
    return None


def environment(url, version, settings, settings_source):
    def sysctl(name):
        return sh(["sysctl", "-n", name]).strip()

    memory = sysctl("hw.memsize")
    tags = {m["name"]: m.get("digest") for m in llm.ollama(url, "/api/tags", timeout=30)["models"]} if version else {}
    return {
        "recorded": now(), "chip": sysctl("machdep.cpu.brand_string"), "device_label": device_label(),
        "mac_model": sysctl("hw.model"), "memory_gb": round(int(memory) / 2 ** 30) if memory.isdigit() else None,
        "macos": sh(["sw_vers", "-productVersion"]).strip(), "python": platform.python_version(),
        "repo_commit": sh(["git", "-C", str(lc.ROOT), "rev-parse", "HEAD"]).strip(),
        "ollama_version": version, "server_settings": settings, "server_settings_source": settings_source,
        "model_digests": {m: tags.get(m) for m in MODELS}, "power": power_state(),
        "options": llm.OPTIONS,
        "harness_sha256": {name: sha256(HARNESS / name) for name in
                           ("laptop_timing.py", "run.py", "verify.py", "llm.py", "lissa_compat.py", "variants.py",
                            "javaparse.py", "evaluate.py")},
    }


# ---------------------------------------------------------------------------------------------------------------
# Running the sample


def stream(command, log):
    """Runs one harness command from the repository folder, showing and logging its output.
    Returns the exit code and whether the command stopped at its time limit."""
    log.write(f"$ {' '.join(command)}\n")
    log.flush()
    process = subprocess.Popen(command, cwd=lc.ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                               bufsize=1)
    limit = False
    try:
        for line in process.stdout:
            sys.stdout.write(line)
            log.write(line)
            limit = limit or line.startswith("Time limit reached")
        return process.wait(), limit
    except KeyboardInterrupt:
        process.wait()  # run.py and verify.py save what they have and stop
        raise


def measure(args, models, url, log):
    """Runs every step of every model; steps that are already done take seconds, as all their answers are saved."""
    device = device_label()
    deadline = time.monotonic() + args.hours * 3600 if args.hours else None
    for model in models:
        if model_complete(model, args.per_project, device):
            print(f"{model}: every call of the sample is already timed.")
            continue
        steps = [("run", v) for v in MODELS[model]["prompts"]] + [("verify", v) for v in verified(model)]
        share = None
        for number, (kind, variant) in enumerate(steps, 1):
            remaining = None if deadline is None else (deadline - time.monotonic()) / 3600
            if remaining is not None and remaining <= 0:
                raise Stop(f"the {args.hours} h limit was reached")
            power = power_state()
            if not args.allow_battery and (power["source"] != "AC" or power["low_power_mode"]):
                raise Stop(f"the Mac is on {power['source']} power{' in Low Power Mode' if power['low_power_mode'] else ''}"
                           "; plug it in (and turn Low Power Mode off), so every call is timed under the same conditions")
            version = ollama_version(url)
            if version != OLLAMA_VERSION and not args.allow_other_ollama:
                raise Stop(f"Ollama is now {version}, not {OLLAMA_VERSION}")
            if share is None:
                print(f"\n=== {now()} loading {model} alone on the GPU")
                share = load_on_gpu(url, model)
                print(f"    on the GPU: {'unknown' if share is None else f'{share:.0%}'}")
                if share is not None and share < 1 and not args.allow_partial_gpu:
                    sys.exit(f"{model} does not fit completely on the GPU ({share:.0%}). Close other apps and retry.")
            folder = run_id(variant, model, device, args.per_project)
            if kind == "run":
                command = [sys.executable, "-u", "harness/run.py", "--variant", variant, "--model", model,
                           "--slice", SLICE, "--limit", str(args.per_project), "--device", device,
                           "--run-id", f"laptop-timing/{folder}", "--ollama-url", url]
                title = f"RQ2 {variant}"
            else:
                command = [sys.executable, "-u", "harness/verify.py", "--run", f"harness/runs/laptop-timing/{folder}",
                           "--parser", "strict", "--device", device, "--ollama-url", url]
                title = f"RQ3 verification of {variant}"
            if remaining is not None:
                command += ["--hours", f"{remaining:.4f}"]
            print(f"\n=== {now()} {model}, step {number} of {len(steps)}: {title}")
            started = now()
            code, limit = stream(command, log)
            with open(OUT / "steps.jsonl", "a") as file:
                file.write(json.dumps({"model": model, "step": kind, "variant": variant, "started": started,
                                       "finished": now(), "exit_code": code, "time_limit": limit,
                                       "ollama_version": version, "power_before": power, "power_after": power_state(),
                                       "gpu": gpu_snapshot(url)}) + "\n")
            if limit:
                raise Stop(f"the {args.hours} h limit was reached")
            if code != 0:
                sys.exit(f"{title} with {model} failed (exit code {code}); see {OUT / 'driver.log'}")


def save_evidence(models, server_log):
    """Gzipped copies of this measurement's saved answers and of Ollama's server log (request log)."""
    device = device_label()
    (OUT / "answers").mkdir(exist_ok=True)
    for model in models:
        source = HARNESS / "cache" / f"{lc.model_tag(model)}__{device}.jsonl"
        if source.exists():
            with open(source, "rb") as src, gzip.open(OUT / "answers" / f"{source.name}.gz", "wb") as dst:
                shutil.copyfileobj(src, dst)
    logs = OUT / "ollama-logs"
    logs.mkdir(exist_ok=True)
    if server_log and server_log.exists():
        with open(server_log, "rb") as src, gzip.open(f"{server_log}.gz", "wb") as dst:
            shutil.copyfileobj(src, dst)
        server_log.unlink()
    elif APP_SERVER_LOG.exists():
        target = logs / f"app-server-{datetime.datetime.now():%Y%m%d-%H%M%S}.log.gz"
        with open(APP_SERVER_LOG, "rb") as src, gzip.open(target, "wb") as dst:
            shutil.copyfileobj(src, dst)


# ---------------------------------------------------------------------------------------------------------------
# Measuring: the calls each configuration needs, with the time Ollama reported for them


class Replay:
    """Stands in for the answer cache in verify.verify_link: returns the saved answers and records which calls a
    link needed, so the claims and checks follow exactly the path verify.py took. Never calls Ollama."""

    def __init__(self, cache):
        self.cache, self.used, self.missing = cache, [], 0

    def ask(self, url, system, user, schema=None, **context):
        key = llm.call_key(system, user, schema)
        record = self.cache.get(key)
        if record is None:
            self.missing += 1
            return {"answer": ""}
        self.used.append((context.get("kind"), key, record))
        return record


def sample(per_project):
    candidates = json.loads(run_py.default_candidates().read_text())
    split = json.loads(evaluate.SPLIT_FILE.read_text())
    return [pair for pair, _, _ in run_py.plan(lc.PROJECTS, SLICE, per_project, candidates, split)]


def call_row(model, configuration, stage, project, requirement, code, key, record):
    total, load = record.get("total_duration") or 0, record.get("load_duration") or 0
    return {"model": model, "configuration": configuration, "stage": stage, "project": project,
            "requirement": requirement, "code": code, "key": key, "asked_at": record.get("at", ""),
            "seconds": round((total - load) / 1e9, 4), "total_seconds": round(total / 1e9, 4),
            "load_seconds": round(load / 1e9, 4), "wall_seconds": record.get("wall_seconds", ""),
            "prompt_tokens": record.get("prompt_eval_count") or 0, "answer_tokens": record.get("eval_count") or 0,
            "done_reason": record.get("done_reason", "")}


def collect(models, per_project, device):
    """Calls (one row per call and configuration) and requirements ({(model, configuration, project, requirement):
    totals}) for every configuration of the sample, from this measurement's saved answers."""
    pairs = sample(per_project)
    projects = sorted({pair.project for pair in pairs})
    texts = {p: {side: lc.load_artifacts(lc.DATASETS / p / side) for side in ("UC", "CC")} for p in projects}
    java_files = {p: {name: javaparse.parse(text) for name, text in texts[p]["CC"].items()} for p in projects}
    calls, requirements = [], {}

    def entry(model, configuration, pair):
        return requirements.setdefault((model, configuration, pair.project, pair.requirement), {
            "calls": 0, "missing": 0, "own_missing": 0, "classification": 0.0, "verification": 0.0,
            "verification_calls": 0, "links": 0, "prompt_tokens": 0, "answer_tokens": 0})

    for model in models:
        cache = llm.AnswerCache(model, device)
        for variant in MODELS[model]["prompts"]:
            answers = {}
            for pair in pairs:
                system, user = VARIANTS[variant](pair)
                key = llm.call_key(system, user)
                record = cache.get(key)
                totals = entry(model, variant, pair)
                if record is None:
                    totals["missing"] += 1
                    totals["own_missing"] += 1
                    continue
                row = call_row(model, variant, "classify", pair.project, pair.requirement, pair.code, key, record)
                calls.append(row)
                totals["calls"] += 1
                totals["classification"] += row["seconds"]
                totals["prompt_tokens"] += row["prompt_tokens"]
                totals["answer_tokens"] += row["answer_tokens"]
                answers[(pair.project, pair.requirement, pair.code)] = record["answer"]
            if variant not in verified(model):
                continue
            configuration, seen = f"{variant} + verification", set()
            for pair in pairs:  # the order of decisions.csv, which verify.py follows
                base = requirements[(model, variant, pair.project, pair.requirement)]
                totals = entry(model, configuration, pair)
                if not totals["calls"]:  # copy the classification part once per requirement
                    for name in ("calls", "missing", "classification", "prompt_tokens", "answer_tokens"):
                        totals[name] = base[name]
                answer = answers.get((pair.project, pair.requirement, pair.code))
                if answer is None or not lc.is_related_cot(answer):
                    continue  # not asked yet (already counted as missing) or not accepted: nothing to verify
                replay = Replay(cache)
                verify_py.verify_link({"project": pair.project, "requirement": pair.requirement, "code": pair.code},
                                      replay, None, java_files, texts)
                totals["links"] += 1
                totals["missing"] += replay.missing
                totals["own_missing"] += replay.missing
                for stage, key, record in replay.used:
                    if key in seen:
                        continue  # the same call twice in one configuration is asked once
                    seen.add(key)
                    row = call_row(model, configuration, stage, pair.project, pair.requirement, pair.code, key,
                                   record)
                    calls.append(row)
                    totals["calls"] += 1
                    totals["verification_calls"] += 1
                    totals["verification"] += row["seconds"]
                    totals["prompt_tokens"] += row["prompt_tokens"]
                    totals["answer_tokens"] += row["answer_tokens"]
    return pairs, calls, requirements


def model_complete(model, per_project, device):
    _, _, requirements = collect([model], per_project, device)
    return bool(requirements) and all(t["missing"] == 0 for t in requirements.values())


# ---------------------------------------------------------------------------------------------------------------
# Report


def median_iqr(values, unit=" s", digits=1):
    if len(values) < 2:
        return DASH if not values else f"{values[0]:.{digits}f}{unit}"
    q1, q2, q3 = statistics.quantiles(values, n=4)
    return f"{q2:.{digits}f}{unit} ({q1:.{digits}f}\u2013{q3:.{digits}f}{unit})"


def median(values, digits=0):
    return DASH if not values else f"{statistics.median(values):,.{digits}f}"


def report(models, per_project, chip=None):
    device = device_label(chip)
    for model in models:  # on another Mac, the saved answers are only in answers/, gzipped
        path = lc.HARNESS / "cache" / f"{lc.model_tag(model)}__{device}.jsonl"
        saved = OUT / "answers" / f"{path.name}.gz"
        if not path.exists() and saved.exists():
            path.write_bytes(gzip.decompress(saved.read_bytes()))
    pairs, calls, requirements = collect(models, per_project, device)
    env = json.loads((OUT / "environment.json").read_text()) if (OUT / "environment.json").exists() else {}
    steps = [json.loads(line) for line in (OUT / "steps.jsonl").read_text().splitlines()
             if line.strip()] if (OUT / "steps.jsonl").exists() else []
    OUT.mkdir(parents=True, exist_ok=True)

    with open(OUT / "calls.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(call_row("", "", "", "", "", "", "", {})))
        writer.writeheader()
        writer.writerows(calls)
    with open(OUT / "requirements.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["model", "configuration", "project", "requirement", "complete", "calls",
                         "classification_seconds", "verification_seconds", "total_seconds", "links_verified",
                         "verification_calls", "prompt_tokens", "answer_tokens"])
        for (model, configuration, project, requirement), t in requirements.items():
            writer.writerow([model, configuration, project, requirement, t["missing"] == 0, t["calls"],
                             round(t["classification"], 3), round(t["verification"], 3),
                             round(t["classification"] + t["verification"], 3), t["links"],
                             t["verification_calls"], t["prompt_tokens"], t["answer_tokens"]])

    def done(model, configuration):
        return [t for (m, c, _, _), t in requirements.items() if m == model and c == configuration and not t["missing"]]

    def total_of(model, configuration):
        return sum(1 for (m, c, _, _) in requirements if m == model and c == configuration)

    names = {}
    for pair in pairs:
        names.setdefault(pair.project, [])
        if lc.link_id(pair.requirement) not in names[pair.project]:
            names[pair.project].append(lc.link_id(pair.requirement))
    stamps = sorted(row["asked_at"] for row in calls if row["asked_at"])
    out = ["# RQ2 and RQ3 on the laptop: time per requirement", ""]
    out += [f"- **Machine:** {env.get('chip', '?')}, {env.get('memory_gb', '?')} GB, macOS {env.get('macos', '?')}; "
            f"Ollama {env.get('ollama_version', '?')}.",
            f"- **Calls asked:** {stamps[0] if stamps else DASH} to {stamps[-1] if stamps else DASH}, one at a time.",
            f"- **Sample:** the first {per_project} test requirements of each project, {len(pairs) // 20} in all, "
            f"{len(pairs)} candidate pairs: " + "; ".join(f"{p} {', '.join(r)}" for p, r in names.items()) + ".",
            "- **Configurations:** the frozen choices of `harness/test-slice-setup.md`: "
            "every prompt that ran on the test slice, "
            "and claim verification of the baseline and of each model's best prompt (strict parsing).", "",
            "How the times are measured:",
            "- Every answer was asked on this Mac for this measurement (cache "
            f"`harness/cache/<model>__{device}.jsonl`); nothing comes from Colab, RQ1 or another machine.",
            "- A call's time is Ollama's `total_duration` minus its `load_duration`, so model loading is left out.",
            "- A requirement's time is the sum over its 20 candidate pairs; with verification, plus the claims and "
            "check calls of the links it accepted. A call that two configurations share counts for both. "
            "A requirement counts only when all its calls are done.",
            "- Tokens are Ollama's `prompt_eval_count` (prompt tokens processed) and `eval_count` (answer tokens).",
            "- Median with the interquartile range in brackets.", ""]

    out += ["## RQ2: classification", "",
            "| Model | Prompt | Requirements timed | Calls | Per call | Per requirement | "
            "Prompt tokens per requirement | Answer tokens per requirement |",
            "|---|---|---|---|---|---|---|---|"]
    for model in models:
        for variant in MODELS[model]["prompts"]:
            reqs = done(model, variant)
            seconds = [r["seconds"] for r in calls if r["model"] == model and r["configuration"] == variant]
            label = f"{variant} (best)" if variant == MODELS[model]["best"] else variant
            out.append(f"| {model} | {label} | {len(reqs)} of {total_of(model, variant)} | {len(seconds):,} | "
                       f"{median_iqr(seconds)} | {median_iqr([r['classification'] for r in reqs])} | "
                       f"{median([r['prompt_tokens'] for r in reqs])} | {median([r['answer_tokens'] for r in reqs])} |")

    out += ["", "## RQ3: with claim verification", "",
            "Every link a prompt accepts is verified, whatever \u03c4 is, so the time does not depend on \u03c4.", "",
            "| Model | Prompt | Requirements timed | Links verified | Verification calls per requirement | "
            "Verification per requirement | Classification + verification per requirement | "
            "Tokens per requirement (prompt / answer) |",
            "|---|---|---|---|---|---|---|---|"]
    for model in models:
        for variant in verified(model):
            configuration = f"{variant} + verification"
            reqs = done(model, configuration)
            out.append(f"| {model} | {variant} | {len(reqs)} of {total_of(model, configuration)} | "
                       f"{sum(r['links'] for r in reqs)} | {median([r['verification_calls'] for r in reqs])} | "
                       f"{median_iqr([r['verification'] for r in reqs])} | "
                       f"{median_iqr([r['classification'] + r['verification'] for r in reqs])} | "
                       f"{median([r['prompt_tokens'] for r in reqs])} / {median([r['answer_tokens'] for r in reqs])} |")

    out += ["", "## Per project (median time per requirement)", "",
            "| Model | Configuration | " + " | ".join(lc.PROJECTS) + " |", "|---|---|" + "---|" * len(lc.PROJECTS)]
    for model in models:
        configurations = MODELS[model]["prompts"] + [f"{v} + verification" for v in verified(model)]
        for configuration in configurations:
            cells = []
            for project in lc.PROJECTS:
                values = [t["classification"] + t["verification"] for (m, c, p, _), t in requirements.items()
                          if m == model and c == configuration and p == project and not t["missing"]]
                cells.append(f"{statistics.median(values):.1f} s (n = {len(values)})" if values else DASH)
            out.append(f"| {model} | {configuration} | " + " | ".join(cells) + " |")

    missing = sum(t["own_missing"] for t in requirements.values())
    unfinished = sum(1 for (_, c, _, _), t in requirements.items() if "verification" in c and t["missing"])
    unique = {(row["model"], row["key"]): row for row in calls}.values()  # the key does not include the model
    loads = sum(1 for row in unique if row["load_seconds"] > LOAD_SECONDS)
    cut = sum(1 for row in unique if row["done_reason"] == "length")
    wall = sum(float(row["wall_seconds"]) for row in unique if row["wall_seconds"] != "")
    ollama_total = sum(row["total_seconds"] for row in unique)
    versions = sorted({s["ollama_version"] for s in steps if s.get("ollama_version")})
    powers = [s[k] for s in steps for k in ("power_before", "power_after")]
    on_battery = sum(1 for p in powers if p["source"] != "AC" or p["low_power_mode"])
    shares = [e["size_vram"] / e["size"] for s in steps for e in (s.get("gpu") or [])
              if e.get("size") and e.get("size_vram") is not None and e["name"] in models]
    settings = env.get("server_settings")
    out += ["", "## Checks", "",
            "- **Still to do:** " + (f"{missing:,} calls known so far, and verification is unfinished for "
                                     f"{unfinished} requirement(s): run the script again to finish the sample."
                                     if unfinished or missing else "nothing; the sample is complete."),
            f"- **Ollama version during the steps:** {', '.join(versions) or DASH}"
            + ("" if versions in ([], [OLLAMA_VERSION]) else f" \u2014 **not only {OLLAMA_VERSION}**") + ".",
            "- **Server settings:** " + (", ".join(f"{k} {settings.get(k) or '(default)'}" for k in SERVER_SETTINGS)
                                         if settings else "not found") + f" (from {env.get('server_settings_source', '?')}).",
            "- **Model digests:** " + ", ".join(f"{m} `{(d or '?')[:12]}`" for m, d in
                                                env.get("model_digests", {}).items() if m in models) + ".",
            f"- **On the GPU:** {min(shares):.0%} at the lowest, over {len(shares)} snapshots after the steps."
            if shares else "- **On the GPU:** no snapshot.",
            f"- **Power:** {'on AC power, Low Power Mode off, at the start and end of every step' if not on_battery else f'{on_battery} of {len(powers)} checks were on battery or in Low Power Mode'}"
            f" ({len(steps)} steps).",
            f"- **Calls that included loading the model** (more than {LOAD_SECONDS:.0f} s; the load is subtracted): {loads}.",
            f"- **Answers cut at {lc.NUM_PREDICT:,} tokens:** {cut}.",
            f"- **Ollama's time vs the client's wall-clock time** over all {len(unique):,} distinct calls: "
            f"{ollama_total / 3600:.2f} h vs {wall / 3600:.2f} h.", ""]
    text = "\n".join(out)
    (OUT / "timing.md").write_text(text)
    print("\n" + text)
    print(f"Written: {OUT / 'timing.md'}, calls.csv, requirements.csv")


# ---------------------------------------------------------------------------------------------------------------


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--per-project", type=int, default=4, help="test requirements per project (default 4)")
    parser.add_argument("--model", action="append", choices=list(MODELS), help="default: both, Qwen first")
    parser.add_argument("--hours", type=float, help="stop after this many hours; the same command continues")
    parser.add_argument("--dry-run", action="store_true", help="checks and plan only; asks the model nothing")
    parser.add_argument("--report-only", action="store_true", help="only rebuild the tables")
    parser.add_argument("--allow-battery", action="store_true", help="also run on battery or in Low Power Mode")
    parser.add_argument("--allow-other-ollama", action="store_true", help=f"run with an Ollama other than {OLLAMA_VERSION}")
    parser.add_argument("--allow-partial-gpu", action="store_true", help="run even if a model is not fully on the GPU")
    parser.add_argument("--ollama-url", default="http://127.0.0.1:11434")
    parser.add_argument("--chip", help="with --report-only: the chip the answers were saved under "
                        "(Rahul's laptop: apple-m5-pro)")
    args = parser.parse_args()
    if args.chip and not args.report_only:
        parser.error("--chip only works with --report-only")
    models = args.model or list(MODELS)
    url = args.ollama_url
    OUT.mkdir(parents=True, exist_ok=True)
    if args.report_only:
        report(models, args.per_project, args.chip)
        return

    # Same inputs as the test slice
    changed = [name for name, digest in FROZEN_FILES.items() if not sha256(HARNESS / name).startswith(digest)]
    if changed:
        sys.exit(f"These files differ from the frozen test-slice versions: {', '.join(changed)}")
    chip = llm.device_name()
    if chip != EXPECTED_CHIP:
        print(f"Note: this chip is {chip}, not {EXPECTED_CHIP} (Rahul's laptop); the results will say so.")
    test = subprocess.run([sys.executable, "harness/selftest.py"], cwd=lc.ROOT, capture_output=True, text=True)
    if test.returncode != 0:
        sys.exit(f"harness/selftest.py failed:\n{test.stdout}{test.stderr}")

    # Ollama: the laptop's RQ1 version and server settings, the frozen model files
    server, server_log = None, None
    version = ollama_version(url)
    if version is None and not args.dry_run:
        print("Ollama is not running; starting it with the settings of RQ1's laptop run.")
        server, server_log = start_server(url, OUT / "ollama-logs")
        version = ollama_version(url)
    if version is None:
        print("Ollama is not running; the real run will start it (ollama serve) with RQ1's settings.")
    elif version != OLLAMA_VERSION and not args.allow_other_ollama:
        sys.exit(f"Ollama {version} is running, but the laptop timings need {OLLAMA_VERSION}, the version of the "
                 "laptop's RQ1 run. Do not install the waiting Ollama update.")
    settings, source = (server_settings(server_log), str(server_log)) if server_log else \
        (server_settings(APP_SERVER_LOG), f"{APP_SERVER_LOG} (the Ollama app's log)")
    if version and settings and settings_differ(settings):
        sys.exit(f"The running Ollama server uses {settings_differ(settings)}, not RQ1's {SERVER_SETTINGS}. "
                 "Quit Ollama and run this again: the script then starts Ollama with RQ1's settings.")
    if version:
        tags = {m["name"]: m.get("digest") for m in llm.ollama(url, "/api/tags", timeout=30)["models"]}
        for model in models:
            if tags.get(model) != MODELS[model]["digest"]:
                sys.exit(f"{model} is {'not pulled' if model not in tags else f'a different file ({tags[model][:12]})'}; "
                         f"the test slice used {MODELS[model]['digest'][:12]}.")
    power = power_state()
    if not args.allow_battery and (power["source"] != "AC" or power["low_power_mode"]):
        message = (f"The Mac is on {power['source']} power{' in Low Power Mode' if power['low_power_mode'] else ''}. "
                   "Plug it in and turn Low Power Mode off, or add --allow-battery (the results will say so).")
        if args.dry_run:
            print("Note: " + message)
        else:
            sys.exit(message)

    device = device_label()
    pairs = sample(args.per_project)
    print(f"Chip {chip}; answers saved as '{device}'. Ollama {version or 'not running'}; "
          f"power {power['source']}{', Low Power Mode' if power['low_power_mode'] else ''}.")
    print(f"Sample: {len(pairs) // 20} test requirements ({args.per_project} per project), {len(pairs)} candidate pairs.")
    for model in models:
        _, calls, requirements = collect([model], args.per_project, device)
        left = sum(t["own_missing"] for (m, c, _, _), t in requirements.items() if "verification" not in c)
        print(f"  {model}: prompts {', '.join(MODELS[model]['prompts'])}; verification of {' and '.join(verified(model))}. "
              f"Classification calls still to make: {left:,} of {len(pairs) * len(MODELS[model]['prompts']):,}"
              " (plus one claims call per accepted link and up to 5 checks).")
    if args.dry_run:
        return

    (OUT / "environment.json").write_text(json.dumps(environment(url, version, settings, source), indent=1) + "\n")
    if shutil.which("caffeinate"):
        subprocess.Popen(["caffeinate", "-is", "-w", str(os.getpid())])  # stay awake while this script runs
    stopped = None
    with open(OUT / "driver.log", "a") as log:
        log.write(f"\n##### {now()} laptop_timing.py {' '.join(sys.argv[1:])}\n")
        try:
            measure(args, models, url, log)
        except Stop as reason:
            stopped = str(reason)
        except KeyboardInterrupt:
            stopped = "interrupted"
        finally:
            if server is not None:
                server.terminate()
                server.wait()
            save_evidence(models, server_log)
    report(models, args.per_project)
    if stopped:
        print(f"\nStopped: {stopped}. Run the same command again to continue; every saved answer is kept.")
    else:
        print("\nThe sample is complete.")


if __name__ == "__main__":
    main()
