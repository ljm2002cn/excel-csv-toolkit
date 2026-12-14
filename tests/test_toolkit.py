import tempfile
import unittest
from pathlib import Path
import openpyxl

from clean_excel import clean_workbook
from merge_dedupe_csv import merge_and_dedupe

ROOT = Path(__file__).resolve().parent.parent


class ToolkitTests(unittest.TestCase):
    def test_merge_and_dedupe_csv(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "merged.csv"
            stats = merge_and_dedupe(
                [ROOT / "samples/jan_orders.csv", ROOT / "samples/feb_orders.csv"],
                out,
                key_col="Order ID",
            )
            self.assertEqual(stats["rows_in"], 5)
            self.assertEqual(stats["duplicates_removed"], 1)
            self.assertEqual(stats["rows_out"], 4)
            text = out.read_text(encoding="utf-8")
            self.assertIn("Country", text)
            self.assertIn("A-1004", text)

    def test_clean_excel(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "dirty.xlsx"
            dst = Path(tmp) / "clean.xlsx"
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.append(["SKU", "Price"])
            ws.append([" SKU-01\u00a0", "$1,250.50"])
            wb.save(src)

            stats = clean_workbook(src, dst)
            self.assertEqual(stats["cells_trimmed"], 1)
            self.assertEqual(stats["numbers_converted"], 1)

            wb2 = openpyxl.load_workbook(dst)
            ws2 = wb2.active
            self.assertEqual(ws2["A2"].value, "SKU-01")
            self.assertEqual(ws2["B2"].value, 1250.5)


if __name__ == "__main__":
    unittest.main()
