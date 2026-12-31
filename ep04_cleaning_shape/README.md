# Episode 4: your turn

Ten minutes. Keep using your report from Episode 3.

1. Load `data/targets_2026.xlsx` (the sheet, not the suggested table) and change its shape: one row for each branch and month. Do you get 72 rows?
2. Right-click that query and choose **Reference**. Then group it by branch. Which branch has the biggest target for the whole year, and how much is it?
3. Load `data/products.xlsx`. Merge `sales` with it on `product_code`, with the join kind **Left Anti**. Which product did we sell that isn't on the list, and how many times?

<details><summary>Answers</summary>

1. Yes: 6 branches x 12 months. All the targets together are KSh 34,620,000.
2. Nairobi, with KSh 11,010,000.
3. Peanut butter 400 g (P040), on 139 lines. Nobody added it to the product list.

</details>

## Every step for the targets

| What | Where |
|---|---|
| Take off the row above the headings | **Home > Remove Rows > Remove Top Rows**: 1 |
| Real headings | **Home > Use First Row as Headers** |
| No Total row | The arrow beside `Branch` > untick **Total** |
| No Year column | Click `Year` > **Remove Columns** |
| Months down | Click `Branch` > **Transform > Unpivot Columns > Unpivot Other Columns** |
| Good names | Double-click the headings: `Month` and `Target` |
| A real date | Click `Month` > **Add Column > Column From Examples > From Selection**, type `1 Jan 2026`, press Enter, OK. Then change the type to **Date** |

**Before you merge**, count your rows. `products.xlsx` lists one product twice, so a merge that keeps every sale gives 234,760 rows instead of 230,004. To fix it, click `product_code` in Products, then **Remove Rows > Remove Duplicates**.
