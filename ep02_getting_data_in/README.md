# Episode 2: your turn

Ten minutes. Load the whole `data/sales` folder first, as in the episode: `Home > Get data > More > Folder`, then `Combine > Combine & Transform Data`, `OK`, and `Close & Apply`.

1. Make a table with `Source.Name` and a Count of `receipt_no`. Which file holds the most lines, and how many?
2. Load `data/products.xlsx`. How many rows does it have?
3. Break it, and fix it. In File Explorer, rename the `sales` folder to `sales_moved`, and press Refresh. Read the message. Then make the report work again with `Transform data > Data source settings > Change Source`. Don't forget **Apply changes**.

<details><summary>Answers</summary>

1. `sales_2025-12.csv`, with 12,071 lines. December is the busiest month.
2. 40 rows. (One product is in there twice. We'll meet it in Episode 6.)
3. The message is "We couldn't find the folder". It works again when the number of rows is back: 239,509 with all 26 files, or 230,004 if you took out `sales_2026-05 (1).csv`.

</details>

## The fix for March's missing payment types

`Transform data`, click **Transform Sample File**, click the step **Source**, and take `Columns=11, ` out of the formula. If you can't see the formula, turn on `View > Formula Bar`.

Before: `= Csv.Document(Parameter1,[Delimiter=",", Columns=11, Encoding=1252, QuoteStyle=QuoteStyle.None])`

After: `= Csv.Document(Parameter1,[Delimiter=",", Encoding=1252, QuoteStyle=QuoteStyle.None])`

The `till_no` column still doesn't appear, because the sample file doesn't have it. We don't need it.
