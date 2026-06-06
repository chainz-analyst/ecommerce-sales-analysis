# Amazon E-Commerce Sales Analysis

A Python-based data analysis project that explores Amazon India sales data to uncover revenue trends, product performance, regional insights, and operational issues like cancellations and fulfilment patterns.

---

## Project Structure

```
ecommerce_sales_analysiss/
├── data/
│   └── Amazon Sale Report.csv       # Raw dataset
├── script/
│   └── analysis.py                  # Main analysis script
├── output/
│   ├── monthly_trend.png
│   ├── top_10_state.png
│   ├── top_10_categories.png
│   ├── Revenue_share.png
│   ├── cumulative_rev.png
│   ├── Weekday_rev.png
│   ├── Order_by_Category.png
│   ├── Order_by_state.png
│   ├── cancelled_order_by_state.png
│   ├── top_rev_by_product.png
│   ├── courier_status.png
│   └── problem_state.png
└── README.md
```

---

## Dataset Overview

| Field | Value |
|---|---|
| Source | Amazon India Sales Report |
| Raw rows | 128,975 |
| Sales rows (excl. cancelled) | 110,643 |
| Date range | March – June 2022 |
| Currency | INR |

---

## Key Findings

### Revenue & Orders
- **Total revenue:** $71,673,394
- **Total orders:** 110,643
- **Average order value:** $647.79
- **Units sold:** 110,992
- **Revenue peak:** 4 May 2022 — $1,105,587 in a single day (Set category)

### Category Performance

| Category | Revenue | Orders | Avg Price |
|---|---|---|---|
| Set | $35,731,673 | 40,855 | $830 |
| Kurta | $19,425,870 | 39,743 | $454 |
| Western Dress | $10,209,590 | 12,924 | $761 |
| Top | $4,904,066 | 8,924 | $523 |
| Ethnic Dress | $732,744 | 1,004 | $721 |

Set alone accounts for **49.85% of total revenue**.

### Regional Performance (Top 5 States)
1. Maharashtra — 17.06% revenue share
2. Karnataka — 13.46%
3. Telangana — 8.78%
4. Uttar Pradesh — 8.63%
5. Tamil Nadu — 8.31%

These five states together account for **56.2% of all revenue**.

### Cancellations
- **Cancelled orders:** 18,332
- **Cancellation rate:** 14.21%
- Highest cancellations by state: Maharashtra (2,778), Karnataka (2,097)
- Highest cancellations by category: Set (7,337), Kurta (7,255)

### Fulfilment
- Amazon-fulfilled orders: $50,593,039 (70.6% of revenue)
- Merchant-fulfilled (Easy Ship): $21,080,355

---

## How to Run

### Requirements
- Python 3.8+
- pandas
- matplotlib

Install dependencies:
```bash
pip install pandas matplotlib
```

### Run the analysis
```bash
python script/analysis.py
```

Charts are saved automatically to the `output/` folder.

---

## Known Data Quality Issues

- `ship-state` column has inconsistent casing (e.g. `DELHI`, `Delhi`, `delhi`, `New Delhi`). Normalise before grouping with:
  ```python
  df["ship-state"] = df["ship-state"].str.strip().str.upper()
  ```
- Many cancelled orders have `NaN` in the `Amount` column. The $6.92M figure shown as "revenue lost" only reflects cancelled rows that had an amount recorded — true lost revenue is likely higher.
- The `Delivery Success Rate` must be calculated from the `Status` column (not `Courier Status`):
  ```python
  delivery_success_rate = (
      df[df["Status"] == "Shipped - Delivered to Buyer"].shape[0] / df.shape[0]
  ) * 100
  # Correct result: ~22.3%
  ```

---

## Outputs & Visualisations

| Chart | Description |
|---|---|
| `monthly_trend.png` | Revenue over time (Mar–Jun 2022) |
| `top_10_state.png` | Highest revenue-generating states |
| `top_10_categories.png` | Top categories by revenue |
| `Revenue_share.png` | Pie chart of category revenue share |
| `cumulative_rev.png` | Cumulative revenue over time |
| `Weekday_rev.png` | Revenue breakdown by day of week |
| `Order_by_Category.png` | Order volumes per category |
| `Order_by_state.png` | Order volumes per state |
| `cancelled_order_by_state.png` | Cancellations by state |
| `top_rev_by_product.png` | Top 10 SKUs by revenue |
| `courier_status.png` | Distribution of courier statuses |
| `problem_state.png` | States with most returns/cancellations |

---

## Business Recommendations

1. **Double down on Set category** — almost 50% of revenue at the highest avg price ($830). Protect stock levels and prioritise in promotions.
2. **Address Maharashtra & Karnataka cancellations** — these two states lead both revenue and cancellations. Investigate delivery SLAs and product return reasons in those regions.
3. **Push sellers toward Amazon fulfilment** — Amazon-fulfilled orders generate 70.6% of revenue. Merchant-fulfilled orders may benefit from FBA migration.
4. **Investigate the May 4th spike** — a $1.1M single-day peak likely points to a promotion or campaign worth replicating.
5. **Normalise state data** — 67 unique state values exist due to casing inconsistencies. Clean this to get accurate regional reporting.

---

## Author

Built as part of a Python data analysis learning project.
