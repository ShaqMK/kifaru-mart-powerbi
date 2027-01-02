# Episode 8: your turn

Ten minutes. Use your report from Episode 7. Before you look at each number, say what you expect.

1. Write **Share of Sales**. What was Kisumu's share in October 2026?
2. Write **Cooking Oil Sales**, with `CALCULATE`. Put it beside `category`. What does Bakery's line show in November 2026?
3. Write **Units Arrived**. How many units arrived in October 2026?

<details><summary>Answers</summary>

1. 16.88%. That's 529,007 out of 3,133,947.
2. KSh 474,995, the cooking oil sales. `CALCULATE` takes the Bakery filter off and puts its own in the same place.
3. 17,994 units. The order date gives 17,031.

`Cooking Oil Sales = CALCULATE( [Total Sales], Products[category] = "Cooking oil" )`

</details>

## Every formula in this episode

```dax
Nairobi Sales = CALCULATE( [Total Sales], Branches[town] = "Nairobi" )
```
```dax
All Branches = CALCULATE( [Total Sales], REMOVEFILTERS( Branches ) )
```
```dax
Share of Sales = DIVIDE( [Total Sales], [All Branches] )
```
```dax
Units Ordered = SUM( deliveries[quantity] )
```
```dax
Units Arrived = CALCULATE( [Units Ordered],
    USERELATIONSHIP( deliveries[arrival_date], Dates[Date] ) )
```

`Units Arrived` needs the sleeping line from Episode 6, between `arrival_date` and `Dates`. If that line doesn't exist, Power BI shows an error.

## Four questions for any number

1. Which filters are on, in this box? (The side of the table, the headings, the Filters pane, slicers, clicks in other charts.)
2. Does `CALCULATE` change any of them?
3. Which rows are left?
4. Now, what does the formula do with them?

## Check yourself: November 2026

| Town | Total Sales | Share |
|---|---|---|
| Nairobi | 924,411 | 32.20% |
| Mombasa | 556,042 | 19.37% |
| Kisumu | 534,536 | 18.62% |
| Nakuru | 362,730 | 12.64% |
| Eldoret | 316,198 | 11.02% |
| Online | 176,504 | 6.15% |
| **Total** | **2,870,421** | **100.00%** |

The visits by category add up to 8,768, but the total says 4,011. The total is right: one receipt can have several categories.
