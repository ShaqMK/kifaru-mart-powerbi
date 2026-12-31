"""Kifaru Mart's files for the Power BI series. Fictional: every name and number is made up. Fixed seeds, so the values are the same every time.

  python scripts/generate.py            writes data/ and scripts/truth.json
Sales run from 1 December 2024 to Sunday 13 December 2026. Problems are planted on purpose: see PLANTED_PROBLEMS.md.
"""
import csv, datetime as dt, json, pathlib
import numpy as np
import xlsxwriter
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment
ROOT = pathlib.Path(__file__).resolve().parents[1]; DATA = ROOT / "data"; SALES = DATA / "sales"
START, END = dt.date(2024, 12, 1), dt.date(2026, 12, 13)
# code, name, category, supplier, cost, price, popularity
P = [r.split("|") for r in """P001|Maize flour 2 kg|Flour and grains|Mavuno Millers|169|178|9
P002|Wheat flour 2 kg|Flour and grains|Mavuno Millers|183|196|5
P003|Rice 1 kg|Flour and grains|Mavuno Millers|188|215|6
P004|Beans 1 kg|Flour and grains|Mavuno Millers|160|190|4
P005|Green grams 1 kg|Flour and grains|Mavuno Millers|172|208|3
P006|Sugar 1 kg|Sugar and tea|Tamu Traders|158|164|13
P007|Tea leaves 250 g|Sugar and tea|Tamu Traders|118|148|4
P008|Drinking chocolate 200 g|Sugar and tea|Tamu Traders|205|265|2
P009|Salt 500 g|Sugar and tea|Tamu Traders|20|28|3
P010|Cooking oil 1 L|Cooking oil|Jua Oils|294|312|8
P011|Cooking oil 3 L|Cooking oil|Jua Oils|846|895|3
P012|Cooking fat 500 g|Cooking oil|Jua Oils|158|182|3
P013|Milk 500 ml|Dairy and eggs|Malisho Dairy|56|62|15
P014|Yoghurt 500 ml|Dairy and eggs|Malisho Dairy|128|170|4
P015|Butter 250 g|Dairy and eggs|Malisho Dairy|262|330|2
P016|Eggs, tray of 30|Dairy and eggs|Malisho Dairy|415|465|4
P017|Bread 400 g|Bakery|Asubuhi Bakery|60|68|14
P018|Mandazi, pack of 6|Bakery|Asubuhi Bakery|62|90|4
P019|Biscuits 200 g|Bakery|Asubuhi Bakery|66|95|5
P020|Cake slice|Bakery|Asubuhi Bakery|72|120|2
P021|Drinking water 1 L|Drinks|Chemchemi Drinks|34|55|7
P022|Mango juice 1 L|Drinks|Chemchemi Drinks|168|240|4
P023|Soda 500 ml|Drinks|Chemchemi Drinks|48|70|8
P024|Bananas, bunch|Fruit and vegetables|Shamba Fresh|74|110|5
P025|Tomatoes 1 kg|Fruit and vegetables|Shamba Fresh|82|120|6
P026|Onions 1 kg|Fruit and vegetables|Shamba Fresh|88|125|5
P027|Potatoes 2 kg|Fruit and vegetables|Shamba Fresh|118|160|5
P028|Sukuma wiki, bunch|Fruit and vegetables|Shamba Fresh|18|30|6
P029|Bar soap 800 g|Home and cleaning|Safi Supplies|136|175|5
P030|Washing powder 1 kg|Home and cleaning|Safi Supplies|228|298|4
P031|Dish soap 750 ml|Home and cleaning|Safi Supplies|142|195|3
P032|Bleach 750 ml|Home and cleaning|Safi Supplies|92|130|2
P033|Tissue, pack of 10|Home and cleaning|Safi Supplies|262|340|4
P034|Matches, pack of 10|Home and cleaning|Safi Supplies|38|55|2
P035|Toothpaste 100 ml|Personal care|Safi Supplies|118|165|3
P036|Bath soap 175 g|Personal care|Safi Supplies|82|115|4
P037|Body lotion 400 ml|Personal care|Safi Supplies|265|380|2
P038|Sanitary pads, pack of 8|Personal care|Safi Supplies|72|105|3
P039|Baby diapers, pack of 40|Personal care|Safi Supplies|890|1050|2""".splitlines()]
NEW = ("P040", "Peanut butter 400 g", 295)                                     # PLANTED 9: on sale from 2 Nov 2026, never added to the product list
CODES = [p[0] for p in P]; PRICE = {p[0]: int(p[5]) for p in P} | {NEW[0]: NEW[2]}
POP = np.array([float(p[6]) for p in P])
BR = [("NRB", "Kifaru Mart Nairobi", "Nairobi", "2014-03-01", "Njoki", 40), ("MSA", "Kifaru Mart Mombasa", "Mombasa", "2021-02-10", "Rashid", 26), ("KSM", "Kifaru Mart Kisumu", "Kisumu", "2023-04-03", "Atieno", 20.5),
      ("NKR", "Kifaru Mart Nakuru", "Nakuru", "2017-11-20", "Cheruiyot", 18), ("ELD", "Kifaru Mart Eldoret", "Eldoret", "2019-07-01", "Jepkosgei", 14), ("ONL", "Kifaru Mart Online", "Online", "2022-06-01", "Kariuki", 5)]
DAY = [0.94, 0.88, 0.89, 0.94, 1.12, 1.34, 1.04]                               # Monday first
MON = {1: .90, 2: .94, 3: .98, 4: 1.02, 5: .98, 6: .98, 7: .99, 8: 1.03, 9: .97, 10: 1.02, 11: 1.0, 12: 1.24}
H = np.array([3, 4, 5, 5, 6, 8, 7, 5, 6, 8, 13, 15, 10, 5], float); H /= H.sum()      # 07:00 to 20:59
GROW = {"Nairobi": .06, "Mombasa": .04, "Kisumu": .16, "Nakuru": -.05, "Eldoret": .07, "Online": .45}      # a year
def days(a, b):
    while a <= b: yield a; a += dt.timedelta(1)

def month_sales(y, m):
    """Every line of one month, clean: [receipt, date, time, town, code, name, qty, price, discount, amount, payment]."""
    R = np.random.default_rng([20241201, y, m]); out = []; a = dt.date(y, m, 1); b = (a.replace(day=28) + dt.timedelta(4)).replace(day=1) - dt.timedelta(1); rn = 0
    for d in days(a, b):
        w = POP.copy()
        if d.month == 12: w[[CODES.index(c) for c in ("P001", "P002", "P003", "P010", "P011", "P023")]] *= 1.3
        w /= w.sum(); t0 = []
        pay = 1.16 if (d.day >= 28 or d.day <= 3) else 1.0
        if d.month == 12 and d.day in (22, 23, 24): pay = 1.5
        for _, _, town, _, _, n in BR:
            g = (1 + GROW[town]) ** ((d - dt.date(2025, 12, 1)).days / 365)
            for _ in range(R.poisson(n * DAY[d.weekday()] * MON[d.month] * pay * g * .985)):
                hh = 7 + int(R.choice(14, p=H)); items = [CODES[i] for i in R.choice(39, size=min(1 + R.poisson(1.35), 8), replace=False, p=w)]
                if d >= dt.date(2026, 11, 2) and R.random() < .022: items.append(NEW[0])
                refund = town != "Online" and R.random() < .0012
                t0.append((f"{hh:02d}:{R.integers(60):02d}", town, "M-Pesa" if town == "Online" else str(R.choice(["M-Pesa", "Cash", "Card"], p=[.62, .28, .10])), items[:1] if refund else items, refund))
        for t, town, how, items, refund in sorted(t0, key=lambda x: x[0]):
            rn += 1
            for c in items:
                q = int(R.choice([1, 2, 3, 4, 6], p=[.60, .23, .09, .05, .03])); q = -q if refund else q       # PLANTED 10: refunds are negative
                disc = int(round(PRICE[c] * q * .05)) if (not refund and R.random() < .16) else 0
                out.append([f"{y % 100:02d}{m:02d}-{rn:05d}", d, t, town, c, NAME[c], q, PRICE[c], disc, PRICE[c] * q - disc, how])
    return out
NAME = {p[0]: p[1] for p in P} | {NEW[0]: NEW[1]}
HEAD = ["receipt_no", "date", "time", "branch", "product_code", "product", "quantity", "unit_price", "discount", "amount", "payment"]

def spell(town, y, m, R):
    """PLANTED 2: three wrong ways to write Kisumu."""
    if town != "Kisumu": return town
    if (y, m) >= (2026, 9): return str(R.choice(["Kisumu", "KISUMU ", "Kisumo"], p=[.62, .23, .15]))
    if (2025, 10) <= (y, m) <= (2025, 12): return str(R.choice(["Kisumu", " Kisumu"], p=[.9, .1]))
    return town

def main():
    SALES.mkdir(parents=True, exist_ok=True)
    for f in SALES.glob("*.csv"): f.unlink()
    truth = {"months": {}, "problems": {}}; sold = {}; y, m = 2024, 12
    while (y, m) <= (2026, 12):
        rows = [r for r in month_sales(y, m) if r[1] <= END]; R = np.random.default_rng([77, y, m]); head = list(HEAD); out = []
        name_by_receipt = {}; slash = set()
        if (y, m) == (2026, 8):                                                    # PLANTED 4: 23 amounts written 1,250/= by one till in Eldoret, all after row 1,000
            eld = [i for i, r in enumerate(rows) if r[3] == "Eldoret" and i > 5000 and r[9] > 0]; slash = set(R.choice(eld, 23, replace=False).tolist())
            truth["problems"]["4 slash amounts, KSh"] = sum(rows[i][9] for i in slash); truth["problems"]["4 first row"] = min(slash) + 1
        for i, r in enumerate(rows):
            sold[(r[1], "Nairobi" if r[3] == "Online" else r[3], r[4])] = sold.get((r[1], "Nairobi" if r[3] == "Online" else r[3], r[4]), 0) + r[6]
            b = name_by_receipt.setdefault(r[0], spell(r[3], y, m, R)); amt = r[9]
            if (y, m) <= (2025, 2): amt = f"KSh {amt:,}"                            # PLANTED 3: totals stored as text by the old tills
            if i in slash: amt = f"{amt:,}/="
            row = [r[0], r[1].strftime("%d/%m/%Y"), r[2], b, *r[4:9], amt, r[10]]    # PLANTED 1: day first
            if (y, m) == (2026, 3): row.insert(4, f"T{R.integers(1, 5)}")             # PLANTED 6: a new column, in the middle, for one month
            out.append(row)
        if (y, m) == (2026, 3): head.insert(4, "till_no")
        names = [f"sales_{y}-{m:02d}.csv"] + ([f"sales_{y}-{m:02d} (1).csv"] if (y, m) == (2026, 5) else [])      # PLANTED 7: downloaded twice
        for n in names:
            with open(SALES / n, "w", newline="", encoding="utf-8") as f: w = csv.writer(f); w.writerow(head); w.writerows(out)
        by = {}
        for r in rows: by[r[3]] = by.get(r[3], 0) + r[9]
        truth["months"][f"{y}-{m:02d}"] = {"lines": len(rows), "receipts": len({r[0] for r in rows}), "ksh": sum(r[9] for r in rows), "by_branch": by}
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    # ---- products: PLANTED 8: P016 is listed twice, with an old supplier and an old cost
    wb = Workbook(); ws = wb.active; ws.title = "Products"; ws.append(["product_code", "product", "category", "supplier", "cost", "selling_price"])
    for p in P: ws.append([p[0], p[1], p[2], p[3], int(p[4]), int(p[5])])
    ws.append(["P016", "Eggs, tray of 30", "Dairy and eggs", "Kuku Farm", 398, 465]); [setattr(c, "font", Font(bold=True)) for c in ws[1]]; ws.column_dimensions["B"].width = 28; wb.save(DATA / "products.xlsx")
    # Branches is written with xlsxwriter: openpyxl leaves out a date flag (applyNumberFormat), and then Power BI shows 1 March 2014 as 41699 (seen on 2026-12-31)
    wb = xlsxwriter.Workbook(DATA / "branches.xlsx", {"default_date_format": "yyyy-mm-dd"}); wb.set_properties({"created": dt.datetime(2026, 12, 14)}); ws = wb.add_worksheet("Branches"); bold = wb.add_format({"bold": True})
    ws.write_row(0, 0, ["branch_code", "branch_name", "town", "opened_on", "manager"], bold); ws.set_column(1, 1, 24); ws.set_column(3, 3, 12)
    for i, b in enumerate(BR, 1): ws.write_row(i, 0, [b[0], b[1], b[2]]); ws.write_datetime(i, 3, dt.datetime.fromisoformat(b[3])); ws.write(i, 4, b[4])
    wb.close()
    # ---- targets for 2026: PLANTED 5: a note, a merged heading, months across the top, a total row
    up = {"Nairobi": 1.05, "Mombasa": 1.06, "Kisumu": 1.09, "Nakuru": 1.04, "Eldoret": 1.05, "Online": 1.30}
    wb = Workbook(); ws = wb.active; ws.title = "Targets 2026"; ws["A1"] = "Kifaru Mart sales targets, KSh. Agreed in December 2025. Please don't change without asking Wairimu."; ws.merge_cells("A1:N1")
    ws["B2"] = "2026"; ws.merge_cells("B2:M2"); ws["B2"].alignment = Alignment(horizontal="center"); ws.append(["Branch"] + [dt.date(2026, k, 1).strftime("%b") for k in range(1, 13)] + ["Year"]); T = {}
    for b in BR:
        v = []
        for k in range(1, 13):
            base = truth["months"][f"2025-{k:02d}"]["by_branch"][b[2]]; v.append(int(round(base * up[b[2]], -4)))
        T[b[2]] = v; ws.append([b[2]] + v + [sum(v)])
    tot = [sum(T[b][k] for b in T) for k in range(12)]; ws.append(["Total"] + tot + [sum(tot)]); wb.save(DATA / "targets_2026.xlsx"); truth["targets"] = T
    # ---- stock and deliveries. Online orders leave from Nairobi's shelves. The new product isn't counted, because it isn't on the list.
    R = np.random.default_rng(555); lead = {p[3]: 2 + i % 4 for i, p in enumerate(P[::4])}; dl, st = [], []; no = 0; alld = list(days(START, END))
    for b in BR[:5]:
        for p in P:
            q = np.array([sold.get((d, b[2], p[0]), 0) for d in alld]); avg = max(q.mean(), .3); L = lead.get(p[3], 3); shelf = int(avg * 16 + 12); due = {}; waiting = False
            for i, d in enumerate(alld):
                if i in due: shelf += due.pop(i); waiting = False
                shelf -= int(q[i])
                if shelf < 0:                                                         # a same-day top-up from the store room next door
                    no += 1; k = int(avg * 6 + 8); dl.append([no, d, d, b[2], p[0], k]); shelf += k
                st.append([d, b[2], p[0], shelf])
                if not waiting and shelf < avg * (L + 3.2) + 3:
                    no += 1; k = int(round(avg * 14 + 10)); w = L + int(R.integers(0, 3)); due[i + w] = k; waiting = True
                    dl.append([no, d, d + dt.timedelta(w) if d + dt.timedelta(w) <= END else "", b[2], p[0], k])
    f8 = lambda d: d.strftime("%d/%m/%Y") if d else ""
    with open(DATA / "stock.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f); w.writerow(["date", "branch", "product_code", "units_on_shelf"]); w.writerows([f8(r[0]), *r[1:]] for r in sorted(st, key=lambda r: (r[0], r[1], r[2])))
    with open(DATA / "deliveries.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f); w.writerow(["delivery_no", "order_date", "arrival_date", "branch", "product_code", "quantity"]); w.writerows([f"D{i + 1:05d}", f8(r[1]), f8(r[2]), *r[3:]] for i, r in enumerate(sorted(dl, key=lambda r: (r[1], r[0]))))
    truth["stock_min"] = min(r[3] for r in st); (ROOT / "scripts" / "truth.json").write_text(json.dumps(truth, indent=1))
    print(sum(v["lines"] for v in truth["months"].values()), "sales lines,", len(st), "stock lines,", len(dl), "deliveries, lowest stock", truth["stock_min"])
main()
