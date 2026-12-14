#!/usr/bin/env python3
"""Merge multiple CSV files by header union and deduplicate rows by a key column (stdlib only)."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


def clean_cell(value: str) -> str:
    return value.replace("\u00a0", " ").replace("\u200b", "").strip()


def merge_and_dedupe(input_files: list[Path], output_file: Path, key_col: str | None) -> dict[str, int]:
    all_headers: list[str] = []
    seen_headers: set[str] = set()
    raw_rows: list[dict[str, str]] = []

    for path in input_files:
        with path.open("r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            if not reader.fieldnames:
                continue
            cleaned_fields = [clean_cell(h) for h in reader.fieldnames if h is not None]
            for h in cleaned_fields:
                if h and h not in seen_headers:
                    seen_headers.add(h)
                    all_headers.append(h)
            for row in reader:
                normalized = {clean_cell(k): clean_cell(v or "") for k, v in row.items() if k is not None}
                if any(normalized.values()):
                    raw_rows.append(normalized)

    kept_rows: list[dict[str, str]] = []
    seen_keys: set[str] = set()
    removed = 0

    for row in raw_rows:
        if key_col and key_col in row:
            key_val = row[key_col].strip().lower()
            if key_val:
                if key_val in seen_keys:
                    removed += 1
                    continue
                seen_keys.add(key_val)
        kept_rows.append(row)

    output_file.parent.mkdir(parents=True, exist_ok=True)
    with output_file.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=all_headers)
        writer.writeheader()
        for row in kept_rows:
            writer.writerow({h: row.get(h, "") for h in all_headers})

    return {"files_read": len(input_files), "rows_in": len(raw_rows), "duplicates_removed": removed, "rows_out": len(kept_rows)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Merge and deduplicate CSV files.")
    parser.add_argument("inputs", nargs="+", type=Path, help="Input CSV file paths")
    parser.add_argument("-o", "--output", type=Path, required=True, help="Output CSV path")
    parser.add_argument("-k", "--key", type=str, default=None, help="Column name to deduplicate on (case-insensitive)")
    args = parser.parse_args()

    stats = merge_and_dedupe(args.inputs, args.output, args.key)
    print(stats)


if __name__ == "__main__":
    main()
