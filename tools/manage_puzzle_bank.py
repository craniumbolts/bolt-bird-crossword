#!/usr/bin/env python3
"""Build a reusable puzzle bank and randomly serve unused puzzles."""
import argparse
import importlib.util
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("generator", ROOT / "tools" / "generate_daily.py")
gen = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gen)

LEVELS = ("easy", "medium", "expert")

def approved(level):
    clues = sorted(set([ROOT / "clues" / "approved-first-puzzle.json",
                        ROOT / "clues" / "approved-medium-expert-clues.json",
                        *ROOT.glob("clues/approved-cornell-glossary-batch-*.json")]))
    return gen.load(clues, level)

def fingerprint(puzzle):
    return json.dumps([puzzle["solution"], sorted((e["answer"], e["row"], e["col"], e["direction"]) for e in puzzle["entries"])], separators=(",", ":"))

def fill(count):
    if count < 1:
        raise SystemExit("Bank target must be at least 1 unused puzzle per difficulty.")
    rng = random.SystemRandom()
    pending_writes = []
    summaries = []
    for level in LEVELS:
        folder = ROOT / "puzzles" / "bank" / level
        existing = list(folder.glob("*.json"))
        used = set()
        daily = ROOT / "puzzles" / "daily"
        for daily_path in daily.glob("*.json"):
            try:
                record = json.loads(daily_path.read_text(encoding="utf-8"))
                if record.get("difficulty") == level and record.get("bank_id"):
                    used.add(record["bank_id"])
            except (ValueError, OSError):
                continue
        available_count = sum(1 for path in existing if path.stem not in used)
        needed = max(0, count - available_count)
        seen = set()
        for path in existing:
            try:
                seen.add(fingerprint(json.loads(path.read_text(encoding="utf-8"))))
            except (ValueError, KeyError):
                raise SystemExit(f"Invalid existing bank file: {path}")
        added = 0
        attempts = 0
        rows, cols = gen.SIZES[level]
        items = approved(level)
        if len(items) < 6:
            raise SystemExit(f"Only {len(items)} approved {level} clues; need at least 6.")
        while added < needed and attempts < max(needed, 1) * 40:
            attempts += 1
            seed = rng.randrange(1, 2**31 - 1)
            try:
                grid, chosen = gen.build(items, rows, cols, 9, seed)
            except RuntimeError:
                continue
            puzzle = gen.serialize(grid, chosen, "2099-01-01", level)
            key = fingerprint(puzzle)
            if key in seen:
                continue
            seen.add(key)
            occupied_ids = {path.stem for path in existing}
            occupied_ids.update(item[0] for item in pending_writes if item[1].parent == folder)
            serial = 1
            while f"{level}-{serial:04d}" in occupied_ids:
                serial += 1
            bank_id = f"{level}-{serial:04d}"
            puzzle["id"] = f"bank-{bank_id}"
            puzzle["bank_id"] = bank_id
            puzzle["status"] = "generated_review_required"
            target = folder / f"{bank_id}.json"
            pending_writes.append((bank_id, target, puzzle))
            added += 1
        summaries.append((level, added, available_count + added))
        if added < needed:
            raise SystemExit(f"Could not replenish {level} bank to {count} unused puzzles; expand the approved clue bank.")
    # Commit files only after all three difficulty pools can reach their targets.
    for _, target, puzzle in pending_writes:
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            raise SystemExit(f"Refusing to overwrite existing bank puzzle: {target}")
        target.write_text(json.dumps(puzzle, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for level, added, total in summaries:
        print(f"{level}: added {added} bank puzzles; {total} unused puzzles now available.")

def select(date):
    daily = ROOT / "puzzles" / "daily"
    daily.mkdir(parents=True, exist_ok=True)

    # Preflight every output and every pool before writing anything. This keeps
    # a failed selection from leaving a partial date that blocks the next run.
    selections = []
    for level in LEVELS:
        output = daily / (f"{date}.json" if level == "easy" else f"{date}-{level}.json")
        if output.exists():
            raise SystemExit(f"Refusing to overwrite existing daily puzzle: {output}")
        used = set()
        for path in daily.glob("*.json"):
            try:
                item = json.loads(path.read_text(encoding="utf-8"))
                if item.get("difficulty") == level and item.get("bank_id"):
                    used.add(item["bank_id"])
            except (ValueError, OSError):
                continue
        available = []
        for path in (ROOT / "puzzles" / "bank" / level).glob("*.json"):
            item = json.loads(path.read_text(encoding="utf-8"))
            if item.get("bank_id") not in used:
                available.append(item)
        if not available:
            raise SystemExit(f"{level} puzzle bank is empty; run fill first.")
        puzzle = random.SystemRandom().choice(available)
        selections.append((level, output, puzzle))

    for level, output, puzzle in selections:
        puzzle["id"] = f"bolt-{date}-{level}"
        puzzle["date"] = date
        puzzle["status"] = "generated_review_required"
        puzzle["editorial_review"] = {
            "status": "review_required",
            "note": "Selected at random from the pre-generated puzzle bank. Structural validation is required; source and editorial review are still required."
        }
        output.write_text(json.dumps(puzzle, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"{level}: selected {puzzle['bank_id']} -> {output.name}")

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    f = sub.add_parser("fill")
    f.add_argument("--count", type=int, default=30)
    s = sub.add_parser("select")
    s.add_argument("--date", required=True)
    args = parser.parse_args()
    if args.command == "fill":
        fill(args.count)
    else:
        select(args.date)

if __name__ == "__main__":
    main()
