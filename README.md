# Kifaru Mart: practice files for Power BI

Files for **Data Basics, Sketched: Power BI**, a YouTube series for complete beginners.

**To get everything:** click the green **Code** button at the top of this page, then **Download ZIP**. Unzip it. You don't need an account, Git or Python.

Kifaru Mart is a fictional Kenyan supermarket. Every name, product and number is made up, and it has no link to any real business. The files are small on purpose, so that an old laptop can open them.

> These aren't the same files as [kifaru-mart](https://github.com/ShaqMK/kifaru-mart), the practice data for the dbt season. The company has the same name, but the branches, products and numbers are different.

## What's inside

| File | What it holds |
|---|---|
| `data/sales/` | 26 files, one for each month from December 2024 to 13 December 2026. One line for each product on a receipt |
| `data/products.xlsx` | Code, name, category, supplier, cost, selling price |
| `data/branches.xlsx` | Code, name, town, opening date, manager |
| `data/targets_2026.xlsx` | A sales target for each branch and month |
| `data/stock.csv` | Units on the shelf at the end of each day |
| `data/deliveries.csv` | Order date and arrival date |
| `ep00_big_map/` and so on | Each episode's "Your turn", with the answer |

Amounts are in Kenyan shillings. Dates are written day first: 03/04/2026 is 3 April. The files contain mistakes, planted on purpose. If you want to know where they are, read `PLANTED_PROBLEMS.md`.

## For the curious

`scripts/generate.py` makes the files, and `scripts/check.py` works out the right answers without Power BI. You never need to run either.

This series is independent. It is not made, sponsored or approved by Microsoft.
