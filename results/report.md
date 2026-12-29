# Sales Analysis Report

**Source file:** `/sales.csv`  
**Date range:** `2025-08-01` to `2025-08-04` (4 consecutive days)  
**Generated chart:** `output.png`

---

## 1. Data Loading & Schema (`df.info()`)

Loaded using `pd.read_csv("/sales.csv")`.

- **Rows:** 4 (`RangeIndex: 0 to 3`)
- **Columns:** 4 (`Date`, `Product`, `Units`, `Revenue`)
- **Data types:** `Date` (`str`), `Product` (`str`), `Units` (`int64`), `Revenue` (`int64`)
- **Missing values:** 0 across all columns
- **Duplicate rows:** 0
- **Memory usage:** 260.0 bytes

| Date | Product | Units | Revenue ($) | Unit Price ($) |
| --- | --- | ---: | ---: | ---: |
| 2025-08-01 | Widget A | 10 | 250 | 25.00 |
| 2025-08-02 | Widget B | 5 | 125 | 25.00 |
| 2025-08-03 | Widget A | 7 | 175 | 25.00 |
| 2025-08-04 | Widget C | 3 | 90 | 30.00 |

---

## 2. Descriptive Statistics (`df.describe()`)

| Statistic | Units | Revenue ($) |
| --- | ---: | ---: |
| count | 4.00 | 4.00 |
| mean | 6.25 | 160.00 |
| std | 2.99 | 69.40 |
| min | 3.00 | 90.00 |
| 25% | 4.50 | 116.25 |
| 50% (median) | 6.00 | 150.00 |
| 75% | 7.75 | 193.75 |
| max | 10.00 | 250.00 |

**Overall totals:**
- **Total Units Sold:** 25
- **Total Revenue:** $640
- **Weighted Average Revenue per Unit:** $25.60 (`$640 / 25`)
- **Unweighted Mean Transaction Unit Price:** $26.25

---

## 3. Product Performance Breakdown

| Product | Transactions | Total Units | Units Share | Total Revenue ($) | Revenue Share | Avg Unit Price ($) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Widget A** | 2 | 17 | 68.0% | 425 | 66.4% | 25.00 |
| **Widget B** | 1 | 5 | 20.0% | 125 | 19.5% | 25.00 |
| **Widget C** | 1 | 3 | 12.0% | 90 | 14.1% | 30.00 |

---

## 4. Visualization

![Sales Analysis Summary](output.png)

The figure (`output.png`, saved at 150 DPI with `bbox_inches="tight"`) combines:
1. **Total Revenue by Product** (`matplotlib` bar chart)
2. **Total Units Sold by Product** (`matplotlib` bar chart)
3. **Daily Revenue Over Time** (`matplotlib` bar chart)
4. **Units vs. Revenue** (`seaborn` regression and scatter plot)

---

## 5. Key Findings

- **Top performer:** **Widget A** accounts for 2 of the 4 transactions, driving **68.0% of units sold** (17/25) and **66.4% of total revenue** ($425/$640).
- **Pricing difference:** **Widget C** sells at **$30.00/unit**, which is **20% higher** than Widget A and Widget B (**$25.00/unit** each). As a result, its revenue share (14.1%) slightly exceeds its unit share (12.0%).
- **Units–Revenue correlation:** Strong positive linear correlation (**r = 0.9972**), with Widget C sitting slightly above the linear trend due to its higher unit price.
- **Daily pattern & caveat:** Daily revenue ranges from a peak of **$250** on `2025-08-01` (Widget A) to a low of **$90** on `2025-08-04` (Widget C). With only **4 records across 4 days** (one transaction per day), these figures represent a snapshot rather than a statistically reliable trend.
