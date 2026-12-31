# Episode 3: your turn

Ten minutes. Use your report from Episode 2: the whole `data/sales` folder, **without** `sales_2026-05 (1).csv`, and with March's `Columns=11` fix. If you skipped it, the steps are in `ep02_getting_data_in`.

1. Clean `date`, `amount` and `branch`, as in the episode. How much did Kifaru Mart sell in November 2025?
2. Which month of 2025 sold the most, and how much?
3. Rename three of your steps so that a stranger would understand them. (Right-click a step, then **Rename**.)

<details><summary>Answers</summary>

1. KSh 2,735,307.
2. December 2025, with KSh 3,670,021.
3. There's no single right answer. "Remove KSh", "Dates are day first" and "Fix Kisumo" are good names.

Your report is right when **Close & Apply** shows no errors and the total of `amount` is **68,723,407** (230,004 rows).

</details>

## Every step

In Power Query, on the `sales` query:

| What | Where |
|---|---|
| See every mistake | Click "Column profiling based on top 1000 rows" at the bottom, and choose **entire data set**. Switch back when you've looked |
| Dates back to text | The sign beside `date` > **Text** > **Replace current** |
| Read them day first | The sign beside `date` > **Using Locale...** > Data Type **Date**, Locale **English (Kenya)** |
| Take out "KSh " | Click `amount`, then **Home > Replace Values**: find `KSh ` (with the space), replace with nothing |
| Take out "/=" | The same again: find `/=`, replace with nothing |
| Money is a number | The sign beside `amount` > **Whole Number** |
| Hidden spaces | Click `branch`, then **Transform > Format > Trim** |
| Capitals | **Transform > Format > Capitalize Each Word** |
| The spelling | **Replace Values**: `Kisumo` to `Kisumu` |

If your computer already uses Kenyan or British settings, your dates may be right from the start. Set the locale anyway. Then the report also works on somebody else's computer.
