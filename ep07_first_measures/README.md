# Episode 7: your turn

Ten minutes. Use your report from Episode 6. Write the formulas yourself: your fingers have to learn them, too.

1. Write **Total Sales**, **Visits** and **Sales per Visit**. What was spent on each visit in October 2026?
2. Write **Total Cost** and **Profit**. Which product earned the most in November 2026?
3. Write one alone: **Total Discount**. How much did we give away in November 2026?

<details><summary>Answers</summary>

1. KSh 691.67. That's 3,133,947 divided by 4,531 visits.
2. Baby diapers: KSh 28,896. Cooking oil 3 L sells more, but earns 11,581.
3. KSh 22,640. The formula is `Total Discount = SUM( sales[discount] )`.

</details>

## Before you start: one drawer for your measures

**Home > Enter data**, type a name, then **Load**. Call it `_Measures`. Power BI won't keep the name `Measures`: it changes it to `Measures (2)`. Right-click `Column1`, then **Hide**.

Click `_Measures`, then **New measure**, for each formula below. Enter one at a time.

## Every formula in this episode

```dax
Total Sales = SUM( sales[amount] )
```
```dax
Lines Sold = COUNTROWS( sales )
```
```dax
Visits = DISTINCTCOUNT( sales[receipt_no] )
```
```dax
Sales per Visit = DIVIDE( [Total Sales], [Visits] )
```
```dax
Total Cost = SUMX( sales, sales[quantity] * RELATED( Products[cost] ) )
```
```dax
Profit = [Total Sales] - [Total Cost]
```
```dax
Profit Margin = DIVIDE( [Profit], [Total Sales] )
```

The same margin, with the pieces named:

```dax
Margin with VAR =
VAR Sold = SUM( sales[amount] )
VAR Paid = SUMX( sales, sales[quantity] * RELATED( Products[cost] ) )
RETURN DIVIDE( Sold - Paid, Sold )
```

## Check yourself: November 2026

| Measure | Answer |
|---|---|
| Total Sales | 2,870,421 |
| Lines Sold | 9,486 |
| Visits | 4,011 |
| Sales per Visit | 715.64 |
| Total Cost | 2,367,618 |
| Profit | 502,803 |
| Profit Margin | 17.52% |

**Two honest notes.** Five of the 4,011 visits are refunds. And peanut butter has no cost, because it isn't on the product list, so its KSh 40,781 of sales all look like profit. The real profit is lower.

## Measure or column?

| You want to | Use |
|---|---|
| Add it up, count it, compare it, divide it | A measure |
| Filter by it, or put it on the side of a table | A column |
