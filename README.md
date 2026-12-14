# excel-csv-toolkit

Lightweight, open-source Python scripts for everyday CSV and Excel cleanup.

## What's Included

1. **`merge_dedupe_csv.py`** (Python 3 standard library only)
   - Merges multiple `.csv` files by header union (handles mismatched/extra columns).
   - Strips leading/trailing whitespace and non-breaking spaces (`\u00a0`).
   - Deduplicates rows case-insensitively on a chosen key column (keeps the first occurrence; blank keys are never merged).
2. **`clean_excel.py`** (requires `openpyxl`)
   - Cleans leading/trailing spaces and invisible Unicode characters (`\u00a0`, `\u200b`) across all worksheets.
   - Converts currency-formatted text (`"$1,250.50"`, `€85.00`) into real numeric cells (`#,##0.00`).

## Quick Start

```bash
# 1. Merge and deduplicate CSVs (no pip install needed)
python3 merge_dedupe_csv.py samples/jan_orders.csv samples/feb_orders.csv -k "Order ID" -o out/merged.csv

# 2. Clean an Excel workbook
pip install openpyxl
python3 clean_excel.py input.xlsx -o out/cleaned.xlsx

# 3. Run tests
python3 -m unittest discover -s tests -v
```

## Limitations

- `merge_dedupe_csv.py` processes UTF-8/UTF-8-SIG `.csv` files only (no PDF/image OCR).
- `clean_excel.py` normalizes text whitespace and simple currency strings; it does not audit cross-sheet formulas, build pivot/summary reports, or send automated emails.
- Always keep a backup of your original files before overwriting.

## Want the ready-made versions?

If you prefer plug-and-play packages instead of running CLI scripts yourself:
- **Google Sheets Auto-Report & Daily Email Digest (Apps Script)**: https://liujimmy4.gumroad.com/l/google-sheets-auto-report
- **Excel Data Cleanup & Spreadsheet Merge Toolkit**: https://liujimmy4.gumroad.com/l/excel-cleanup-spreadsheet-merge

## License

MIT
