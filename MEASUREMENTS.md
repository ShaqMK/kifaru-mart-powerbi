# Measurements

Worked out from the files by `scripts/check.py` (DuckDB). The script cleans the messy files its own way, and matches the generator's true numbers for every month, branch and target. **Confirmed in Power BI Desktop 2.161.851.0 on 2026-12-30:** November's total, lines and receipts, every branch before and after cleaning, and the dates read the American way. **On 2026-12-31:** the folder's 239,509 rows, 230,004 without May's second copy, the lines in every file, the payment types, 136,745 refused dates, the total of 68,723,407, every month, November's branches, and the monthly targets. **On 2027-01-02:** sales by manager, category and supplier, every branch against its November target, units ordered each month, and for November 2026: cost, profit, margin and visits by category, product and branch, and units arrived. The rest still comes from the script alone.

```

## everything: files, lines, KSh
   26 | 239,509 | 230,004 | 68,723,407

## November 2026, three meanings: after discount (all) | before discount | after discount, without Online
   2,870,421 | 2,893,061 | 2,693,917 | 22,640 | 9,486 | 4,011

## November by branch as typed (model merges case and end spaces)
   nairobi | 924,411
   mombasa | 556,042
   kisumu | 470,040
   nakuru | 362,730
   eldoret | 316,198
   online | 176,504
   kisumo | 64,496

## November by branch, cleaned, with target and difference
   Nairobi | 924,411 | 950,000 | -25,589
   Mombasa | 556,042 | 570,000 | -13,958
   Kisumu | 534,536 | 520,000 | 14,536
   Nakuru | 362,730 | 400,000 | -37,270
   Eldoret | 316,198 | 310,000 | 6,198
   Online | 176,504 | 160,000 | 16,504

## month | KSh
   2025-10 | 2,908,997 | 9,678 | 4,105
   2025-11 | 2,735,307 | 9,262 | 3,929
   2025-12 | 3,670,021 | 12,071 | 5,130
   2026-01 | 2,560,492 | 8,737 | 3,745
   2026-02 | 2,436,316 | 8,237 | 3,513
   2026-03 | 2,863,005 | 9,637 | 4,097
   2026-04 | 2,904,726 | 9,605 | 4,067
   2026-05 | 2,875,741 | 9,505 | 4,049
   2026-06 | 2,651,183 | 9,149 | 3,870
   2026-07 | 2,912,438 | 9,637 | 4,104
   2026-08 | 3,182,892 | 10,501 | 4,431
   2026-09 | 2,749,538 | 9,090 | 3,824
   2026-10 | 3,133,947 | 10,600 | 4,531
   2026-11 | 2,870,421 | 9,486 | 4,011
   2026-12 | 1,653,163 | 5,403 | 2,301

## November against others: this | last month | same month last year | target
   2,870,421 | 3,133,947 | 2,735,307 | 2,910,000

## first 13 days of December, 2026 | 2025
   1,653,163 | 1,503,856

## November products: KSh | cost | profit | percent of sales kept
   Cooking oil 3 L | 233,233 | 221,652 | 11,581 | 5.0 | 262
   Baby diapers, pack of 40 | 203,336 | 174,440 | 28,896 | 14.2 | 196
   Cooking oil 1 L | 194,420 | 184,926 | 9,494 | 4.9 | 629
   Sugar 1 kg | 174,800 | 169,850 | 4,950 | 2.8 | 1,075
   Eggs, tray of 30 | 166,758 | 149,815 | 16,943 | 10.2 | 361
   Maize flour 2 kg | 143,460 | 137,228 | 6,232 | 4.3 | 812
   Tissue, pack of 10 | 112,744 | 87,508 | 25,236 | 22.4 | 334
   Washing powder 1 kg | 100,989 | 77,748 | 23,241 | 23.0 | 341
   Rice 1 kg | 97,338 | 85,916 | 11,422 | 11.7 | 457
   Mango juice 1 L | 77,808 | 54,936 | 22,872 | 29.4 | 327
   Wheat flour 2 kg | 77,316 | 72,834 | 4,482 | 5.8 | 398
   Bar soap 800 g | 76,986 | 60,384 | 16,602 | 21.6 | 444

## November products by profit
   Baby diapers, pack of 40 | 28,896 | 203,336
   Tissue, pack of 10 | 25,236 | 112,744
   Washing powder 1 kg | 23,241 | 100,989
   Mango juice 1 L | 22,872 | 77,808
   Body lotion 400 ml | 17,022 | 56,772
   Eggs, tray of 30 | 16,943 | 166,758

## sold, not on the product list
   P040 | Peanut butter 400 g | 139 | 70,309 | 2026-11-02

## on the product list twice
   P016 | Malisho Dairy | 415
   P016 | Kuku Farm | 398

## spent per visit, November
   715.64

## busiest hours, November
   18 | 589
   17 | 547
   19 | 404

## refunds: lines, KSh, all time | November
   112 | -31,816 | 5 | -863

## file downloaded twice
   sales_2026-05 (1).csv | 9,505 | 2,875,741
   sales_2026-05.csv | 9,505 | 2,875,741

## KSh written as text: files, lines | /= lines and KSh
   3 | 27,162 | 23 | 10,137

## Kisumu spellings, all files
   [Kisumu] | 35,697 | 10,650,969
   [KISUMU ] | 1,383 | 415,461
   [Kisumo] | 863 | 258,053
   [ Kisumu] | 511 | 164,735

## files with an extra column
   sales_2026-03.csv

## dates: American reading of the November file: right | quietly wrong | refused
   253 | 3,313 | 5,920

## lowest stock on 13 December against a day's sales (last 28 days)
   Nakuru | Soda 500 ml | 0 | 4.0 | 0.0
   Mombasa | Yoghurt 500 ml | 0 | 2.9 | 0.0
   Nairobi | Potatoes 2 kg | 10 | 5.5 | 1.8
   Kisumu | Sugar 1 kg | 14 | 7.4 | 1.9
   Eldoret | Beans 1 kg | 4 | 2.0 | 2.0
   Nakuru | Rice 1 kg | 5 | 2.5 | 2.0

## Excel rows needed for the folder
   239,510

Against the truth: every month, branch and target matches
```
