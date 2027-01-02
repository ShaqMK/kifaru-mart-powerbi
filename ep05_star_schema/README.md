# Episode 5: your turn

Ten minutes. Use your report from Episode 4. It needs four tables: `sales`, `Products` (with its duplicate removed), `Branches` (`data/branches.xlsx`) and your targets, with one row for each branch and month. If the date column you made in the targets is called `Merged`, rename it to `month_start`.

1. Make the Dates table, and draw the lines. Which manager sold the most, over all the months?
2. Show October 2026 in place of November. How many branches reached their target?
3. Open `data/deliveries.csv`. Finish the sentence: one row is one ... Which dimensions does it need?

<details><summary>Answers</summary>

1. Njoki, in Nairobi, with KSh 22,305,860.
2. Three: Nairobi, Mombasa, and Online, which only just made it (140,607 against 140,000).
3. One row is one delivery of one product to one branch. It needs Products, Branches and Dates.

</details>

## The five lines

| From | To |
|---|---|
| `sales[product_code]` | `Products[product_code]` (Power BI usually draws this one by itself) |
| `sales[branch]` | `Branches[town]`, **not** `branch_code` |
| `sales[date]` | `Dates[Date]` |
| `Targets 2026[Branch]` | `Branches[town]` |
| `Targets 2026[month_start]` | `Dates[Date]` |

In **Model view**, drag the first column onto the second, slowly. A window opens. Read both columns, then press **Save**.

## The Dates table

**Model view > New table**, then:

```
Dates = CALENDAR( DATE(2024,12,1), DATE(2026,12,31) )
```

Take `Year` and `Month` from Dates, not from `sales`. Only Dates reaches both tables.
