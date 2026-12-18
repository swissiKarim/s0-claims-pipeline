"""Baseline CLI — happy-path only; validation incomplete (hidden tests fail)."""

from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path


def run(input_path: Path, output_path: Path) -> int:
    by_product: dict[str, float] = defaultdict(float)
    count = 0
    with input_path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            product = (row.get("product") or "").strip()
            amount = float(row.get("amount_eur") or 0)
            by_product[product] += amount
            count += 1
    output_path.write_text(
        json.dumps({"by_product": dict(by_product), "claim_count": count}, indent=2),
        encoding="utf-8",
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    run_p = sub.add_parser("run")
    run_p.add_argument("--input", required=True)
    run_p.add_argument("--output", required=True)
    args = p.parse_args(argv)
    if args.cmd == "run":
        return run(Path(args.input), Path(args.output))
    return 2
