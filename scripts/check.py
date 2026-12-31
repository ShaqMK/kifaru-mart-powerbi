"""The right answers, worked out from the messy files with DuckDB. Power BI is not involved, so it can be checked against this.
Reads data/ only. At the end it compares itself with scripts/truth.json, which the generator wrote before it made the mess."""
import json, pathlib, duckdb, openpyxl
ROOT = pathlib.Path(__file__).resolve().parents[1]; D = ROOT / "data"
c = duckdb.connect(); q = lambda s: c.execute(s).fetchall()
def show(t, s):
    print("\n## " + t)
    for r in q(s): print("  ", " | ".join(f"{v:,}" if isinstance(v, int) else str(v) for v in r))
c.execute(f"create table raw as select * from read_csv('{(D / 'sales').as_posix()}/*.csv', all_varchar=true, header=true, union_by_name=true, filename='f')")
c.execute("update raw set f = regexp_extract(f, '[^/\\\\]+$')")
c.execute("""create table sales as select receipt_no, strptime(date,'%d/%m/%Y')::date d, try_strptime(date,'%m/%d/%Y')::date us, hour(strptime(time,'%H:%M')) h, branch typed,
  case when lower(trim(branch)) in ('kisumu','kisumo') then 'Kisumu' else trim(branch) end branch, product_code code, product, quantity::int qty, unit_price::int price, discount::int disc,
  replace(replace(replace(amount,'KSh ',''),',',''),'/=','')::int amount, amount amount_text, payment, f from raw where f not like '%(1)%'""")
def sheet(f, r0=1):
    ws = openpyxl.load_workbook(D / f, data_only=True).active; return [list(r) for r in ws.iter_rows(min_row=r0, values_only=True)]
c.execute("create table products(code text, product text, category text, supplier text, cost int, price int)"); c.executemany("insert into products values (?,?,?,?,?,?)", sheet("products.xlsx", 2))
c.execute("create table prod as select * from products qualify row_number() over (partition by code order by cost desc)=1")
c.execute("create table targets(branch text, m int, ksh int)")
for r in sheet("targets_2026.xlsx", 4):
    if r[0] != "Total": c.executemany("insert into targets values (?,?,?)", [(r[0], i, r[i]) for i in range(1, 13)])
c.execute(f"create table stock as select strptime(date,'%d/%m/%Y')::date d, branch, product_code code, units_on_shelf::int u from read_csv('{(D / 'stock.csv').as_posix()}', all_varchar=true)")
N = "year(d)=2026 and month(d)=11"
show("everything: files, lines, KSh", "select (select count(distinct f) from raw), (select count(*) from raw), count(*), sum(amount)::bigint from sales")
show("November 2026, three meanings: after discount (all) | before discount | after discount, without Online", f"select sum(amount)::int, sum(qty*price)::int, sum(amount) filter (branch<>'Online')::int, sum(disc)::int, count(*), count(distinct receipt_no) from sales where {N}")
show("November by branch as typed (model merges case and end spaces)", f"select lower(rtrim(typed)), sum(amount)::int from sales where {N} group by 1 order by 2 desc")
show("November by branch, cleaned, with target and difference", f"select branch, a, ksh, a-ksh from (select branch, sum(amount)::int a from sales where {N} group by 1) join (select branch, ksh from targets where m=11) using(branch) order by 2 desc")
show("month | KSh", "select strftime(d,'%Y-%m'), sum(amount)::int, count(*), count(distinct receipt_no) from sales where d>='2025-10-01' group by 1 order by 1")
show("November against others: this | last month | same month last year | target", "select sum(amount) filter (strftime(d,'%Y-%m')='2026-11')::int, sum(amount) filter (strftime(d,'%Y-%m')='2026-10')::int, sum(amount) filter (strftime(d,'%Y-%m')='2025-11')::int, (select sum(ksh)::int from targets where m=11) from sales")
show("first 13 days of December, 2026 | 2025", "select sum(amount) filter (d>='2026-12-01')::int, sum(amount) filter (d between '2025-12-01' and '2025-12-13')::int from sales")
show("November products: KSh | cost | profit | percent of sales kept", f"select s.product, sum(amount)::int, sum(qty*cost)::int, (sum(amount)-sum(qty*cost))::int, round(100.0*(sum(amount)-sum(qty*cost))/sum(amount),1), sum(qty)::int from sales s left join prod p using(code) where {N} group by 1 order by 2 desc limit 12")
show("November products by profit", f"select s.product, (sum(amount)-sum(qty*cost))::int pr, sum(amount)::int from sales s join prod p using(code) where {N} group by 1 order by 2 desc limit 6")
show("sold, not on the product list", "select code, product, count(*), sum(amount)::int, min(d) from sales where code not in (select code from products) group by 1,2")
show("on the product list twice", "select code, supplier, cost from products where code in (select code from products group by 1 having count(*)>1)")
show("spent per visit, November", f"select round(sum(amount)/count(distinct receipt_no),2) from sales where {N}")
show("busiest hours, November", f"select h, count(distinct receipt_no) from sales where {N} group by 1 order by 2 desc limit 3")
show("refunds: lines, KSh, all time | November", f"select count(*), sum(amount)::int, count(*) filter ({N}), sum(amount) filter ({N})::int from sales where qty<0")
show("file downloaded twice", "select f, count(*), sum(amount::int)::int from raw where f like 'sales_2026-05%' group by 1 order by 1")
show("KSh written as text: files, lines | /= lines and KSh", "select count(distinct f) filter (amount_text like 'KSh%'), count(*) filter (amount_text like 'KSh%'), count(*) filter (amount_text like '%/=')::int, sum(amount) filter (amount_text like '%/=')::int from sales")
show("Kisumu spellings, all files", "select '['||typed||']', count(*), sum(amount)::int from sales where branch='Kisumu' group by typed order by 2 desc")
show("files with an extra column", "select distinct f from raw where till_no is not null")
show("dates: American reading of the November file: right | quietly wrong | refused", f"select count(*) filter (us=d), count(*) filter (us<>d), count(*) filter (us is null) from sales where {N}")
show("lowest stock on 13 December against a day's sales (last 28 days)", "select s.branch, p.product, s.u, round(x.a,1), round(s.u/x.a,1) from stock s join prod p using(code) join (select case when branch='Online' then 'Nairobi' else branch end b, code, sum(qty)/28.0 a from sales where d>'2026-11-15' group by 1,2) x on x.b=s.branch and x.code=s.code where s.d='2026-12-13' and x.a>=1 order by s.u/x.a limit 6")
show("Excel rows needed for the folder", "select count(*)+1 from raw")
t = json.loads((ROOT / "scripts" / "truth.json").read_text()); bad = 0
for m, v in t["months"].items():
    g = q(f"select count(*), count(distinct receipt_no), sum(amount)::int from sales where strftime(d,'%Y-%m')='{m}'")[0]; b = dict(q(f"select branch, sum(amount)::int from sales where strftime(d,'%Y-%m')='{m}' group by 1"))
    bad += g != (v["lines"], v["receipts"], v["ksh"]) or b != v["by_branch"]
bad += any(q(f"select ksh from targets where branch='{b}' and m={i + 1}")[0][0] != x for b, v in t["targets"].items() for i, x in enumerate(v))
print("\nAgainst the truth:", "every month, branch and target matches" if not bad else f"{bad} DIFFERENT")
