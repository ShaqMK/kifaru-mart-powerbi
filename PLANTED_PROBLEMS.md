# The problems planted on purpose

Every effect was measured from the files with `scripts/check.py`. Where Power BI showed the same, the table says so.

| # | Problem | Where | Effect | Episode |
|---|---|---|---|---|
| 1 | Dates are day first. A computer with American settings reads them month first | Every sales file | All files, without May's second copy: 136,745 lines refused (the same count in Power BI) and 85,446 quietly wrong. In November: 253 lines right by luck, 3,313 quietly in the wrong month, 5,920 refused | 3 |
| 2 | Kisumu written three other ways | "Kisumo" and "KISUMU " from September 2026, " Kisumu" from October to December 2025 | All files: 863 lines worth KSh 258,053, 1,383 worth 415,461 and 511 worth 164,735 | 3 |
| 3 | Totals stored as text, such as "KSh 1,250" | December 2024, January and February 2025 | 27,162 lines that can't be added up | 3 |
| 4 | Amounts written "1,250/=", all after row 1,000 | August 2026, Eldoret. The first is line 5,255 | 23 lines, KSh 10,137 | 3 |
| 5 | A note on top, merged cells, months across the top, a total row | `targets_2026.xlsx` | Leave the total row in and every target doubles | 4 |
| 6 | An extra column, `till_no`, in the middle | March 2026 | When the first file is the sample, Power BI keeps 11 columns, so March's last column falls off: 9,637 lines with no payment type (seen in Power BI) | 2 |
| 7 | One file downloaded twice | `sales_2026-05 (1).csv` | May counts double: 9,505 lines, KSh 2,875,741 too much | 2, 13 |
| 8 | One product listed twice, with an old supplier and cost | P016, eggs: cost 415, and an old 398 | A merge gives 234,760 rows instead of 230,004, and counts KSh 3,746,882 of eggs twice (rows seen in Power BI) | 4, 6 |
| 9 | A new product nobody added to the list | P040, peanut butter, from 2 November 2026 | 139 lines, KSh 70,309 on a line with no name (seen in Power BI). It has no cost either, so its profit looks like 100% | 4, 6, 7 |
| 10 | Refunds as negative quantities | 112 lines over the two years, 5 in November | KSh -31,816 in all. Each also counts as a visit | 7 |
| 11 | December stops on the 13th | `sales_2026-12.csv` | KSh 1,653,163, against 3,670,021 for all of last December | 9 |
| 12 | One more, chosen when Episode 16 is made | | | 16 |

**True, but not planted:** the product list holds only today's cost, and prices never change in these files. That keeps profit simple. In a real shop, both move.
