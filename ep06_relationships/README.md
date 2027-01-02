# Episode 6: your turn

Ten minutes. Use your report from Episode 5, and save a copy first. You'll break this one.

1. Open **Manage relationships**, edit the line from `sales` to `Branches`, and choose `branch_code` in place of `town`. What happens to the sales by manager? Then fix it.
2. Show sales by `supplier`, from Products. How much has no supplier, and why?
3. Load `data/deliveries.csv`. Draw `order_date` to `Dates`, and then `arrival_date`. How many units were ordered in October 2026?

<details><summary>Answers</summary>

1. All the sales, KSh 68,723,407, land on one line with no name. "Nairobi" never equals "NRB". With `town`, the six managers come back.
2. KSh 70,309. It's P040, peanut butter: 139 lines. It was sold from November 2026, but nobody added it to the product list.
3. 17,031 units. If you got 17,994, your chart follows the arrival date.

</details>

**The dates in `deliveries.csv` are day first**, like the sales. In Power Query, select both date columns, right-click, then **Change Type > Using Locale > Date, English (Kenya)**.

## Read the signs

| What you see | What it means | What to do |
|---|---|---|
| The same number on every line | There's no path for the filter | Draw the line, or take the column from the dimension |
| A small blank line | Something is missing from the dimension | Add it to the list |
| Everything on one blank line | The wrong columns are connected | Edit the relationship |
| The lines don't add up to the total | Often a many to many | Clean the key, then use many to one |
