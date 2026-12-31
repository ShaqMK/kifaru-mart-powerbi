"""Episode 1's clean file: November 2026, already cleaned, with each product's category added. Dates are 2026-11-01, which no computer misreads."""
import pathlib, csv, duckdb, openpyxl
R = pathlib.Path(__file__).resolve().parents[1]; c = duckdb.connect()
cat = {r[0]: r[2] for r in openpyxl.load_workbook(R / "data/products.xlsx").active.iter_rows(min_row=2, values_only=True)}; cat["P040"] = "New products"
out = []
for r in csv.DictReader(open(R / "data/sales/sales_2026-11.csv", encoding="utf-8")):
    d, m, y = r["date"].split("/"); b = r["branch"].strip().capitalize(); b = "Kisumu" if b == "Kisumo" else b
    out.append([r["receipt_no"], f"{y}-{m}-{d}", r["time"], b, cat[r["product_code"]], r["product"], r["quantity"], r["unit_price"], r["discount"], r["amount"], r["payment"]])
with open(R / "ep01_first_report/november_clean.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow("receipt_no,date,time,branch,category,product,quantity,unit_price,discount,amount,payment".split(",")); w.writerows(out)
