#!/usr/bin/env python3
"""Clean whitespace, invisible NBSP characters, and currency strings in an .xlsx workbook."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import openpyxl

CURRENCY_RE = re.compile(r"^[\$€£¥]\s?([\d,]+(?:\.\d+)?)$")


def clean_workbook(input_path: Path, output_path: Path) -> dict[str, int]:
    wb = openpyxl.load_workbook(input_path)
    cells_trimmed = 0
    numbers_converted = 0

    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for cell in row:
                val = cell.value
                if not isinstance(val, str):
                    continue
                cleaned = val.replace("\u00a0", " ").replace("\u200b", "").strip()
                if cleaned != val:
                    cells_trimmed += 1
                    cell.value = cleaned
                m = CURRENCY_RE.match(cleaned)
                if m:
                    num = float(m.group(1).replace(",", ""))
                    cell.value = num
                    cell.number_format = "#,##0.00"
                    numbers_converted += 1

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)
    return {"sheets": len(wb.worksheets), "cells_trimmed": cells_trimmed, "numbers_converted": numbers_converted}


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean text whitespace and currency strings in an Excel .xlsx file.")
    parser.add_argument("input", type=Path, help="Input .xlsx file")
    parser.add_argument("-o", "--output", type=Path, required=True, help="Output .xlsx file")
    args = parser.parse_args()

    stats = clean_workbook(args.input, args.output)
    print(stats)


if __name__ == "__main__":
    main()
