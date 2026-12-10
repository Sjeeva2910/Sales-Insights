# 📊 Sales Data Analysis Using Python

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sjeeva2910/Sales-Data-Analysis/blob/main/Sales_Data_Analysis.ipynb)

An end-to-end sales analysis project built with **Python, Pandas, NumPy and Matplotlib** in **Google Colab**. It loads a raw sales dataset, cleans it, analyses revenue, products, months and cities, visualizes the results and turns them into business recommendations.

**Author:** Jeeva S
**GitHub:** [Sjeeva2910](https://github.com/Sjeeva2910)
**LinkedIn:** [sjeeva2910](https://www.linkedin.com/in/sjeeva2910/)
**Repository:** [Sales-Data-Analysis](https://github.com/Sjeeva2910/Sales-Data-Analysis)

---

## Project Objective

Answer practical business questions from one year (2024) of electronics sales data:

- How much revenue and how many orders did we have?
- Which products sell the most, and which earn the most?
- Which months and cities perform best and worst?
- What should the business do next?

## Dataset

`sales_data.csv` has **1,530 raw rows** (1,500 orders + 30 duplicates) and 7 columns:

| Column | Description |
|---|---|
| Order ID | Unique order number (`ORD-10001` ...) |
| Date | Order date (2024-01-01 to 2024-12-31) |
| Product | One of 12 electronics products |
| Quantity | Units in the order |
| Price | Price per unit in ₹ |
| City | One of 10 Indian cities |
| Revenue | Order value (`Quantity × Price`) |

> **Note:** the dataset is **synthetic**. It was generated with [`generate_dataset.py`](generate_dataset.py) using a fixed random seed (so it is fully reproducible). It follows realistic patterns (a festive-season boost in Oct-Dec, expensive products sold in small quantities, cheap accessories sold in volume) and **intentionally contains dirty data** so the cleaning step has real work to do.

## Features

- Data loading with Pandas (first rows, shape, columns, data types)
- Data cleaning: missing values, duplicates, inconsistent text, date conversion, revenue audit and validation
- Sales analysis: total revenue, total orders, best-selling products, highest-revenue product, monthly sales, city-wise sales, product-wise performance
- Four professional Matplotlib charts (saved in `charts/`)
- Business insights and recommendations that are **calculated from the data**, not typed by hand
- Built-in `assert` checks that prove the cleaned data is correct

## Technologies Used

- Python 3
- Pandas (data handling and analysis)
- NumPy (numerical checks, e.g. `np.isclose`, `np.allclose`, `np.arange`)
- Matplotlib (visualizations)
- Google Colab / Jupyter Notebook

## Project Structure

```
Sales-Data-Analysis/
├── Sales_Data_Analysis.ipynb    # Main notebook (with outputs)
├── sales_data.csv               # Raw dataset
├── cleaned_sales_data.csv       # Cleaned dataset (created by the notebook)
├── generate_dataset.py          # Script that created the dataset
├── charts/                      # Saved chart images
│   ├── 01_monthly_sales_trend.png
│   ├── 02_top10_selling_products.png
│   ├── 03_city_wise_sales.png
│   └── 04_product_wise_revenue.png
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run

### Option 1: Google Colab (recommended, no installation)

1. Click the **Open in Colab** badge at the top of this README (or upload `Sales_Data_Analysis.ipynb` at [colab.research.google.com](https://colab.research.google.com)).
2. Choose **Runtime → Run all**.
3. When Step 2 asks for a file, click **Choose Files** and upload `sales_data.csv`.

### Option 2: On your computer

```bash
git clone https://github.com/Sjeeva2910/Sales-Data-Analysis.git
cd Sales-Data-Analysis
pip install -r requirements.txt
jupyter notebook Sales_Data_Analysis.ipynb
```

## Data Cleaning Summary

| Problem found | How it was handled |
|---|---|
| 30 duplicate rows | Removed (`drop_duplicates`); Order IDs are now unique |
| Missing `Date` / `Product` (16 rows) | Rows removed, because they cannot be used for monthly or product analysis |
| Missing `Quantity` (20) and `Price` (15) | Filled with the **median of the same product** |
| Missing `City` (20) | Filled with `"Unknown"` so the sale stays in the totals |
| Inconsistent city names (`chennai`, `MUMBAI`, `Delhi `) | Stripped spaces and standardized to Title Case |
| `Date` stored as text | Converted with `pd.to_datetime` |
| 25 incorrect + 15 missing `Revenue` values | All revenue **recalculated** as `Quantity × Price` and verified |

**Result:** 1,530 raw rows → **1,484 clean rows**, with 0 missing values and 0 duplicates.

## Key Results

| Metric | Value |
|---|---|
| Total revenue | **₹1.62 Cr** (₹16,240,890) |
| Total orders | **1,484** |
| Units sold | 2,335 |
| Average order value | ₹10,944 |
| Highest-revenue product | **Laptop** (₹39.46 L, 24.3% of revenue) |
| Most-sold product | **Wireless Earbuds** (358 units) |
| Best month | **October 2024** (₹18.51 L) |
| Weakest month | **February 2024** (₹9.25 L) |
| Top city | **Bengaluru** (18.6% of revenue) |

## Visualizations

### Monthly sales trend
![Monthly sales trend](charts/01_monthly_sales_trend.png)

### Top 10 selling products
![Top 10 products](charts/02_top10_selling_products.png)

### City-wise sales comparison
![City-wise sales](charts/03_city_wise_sales.png)

### Product-wise revenue comparison
![Product-wise revenue](charts/04_product_wise_revenue.png)

## Business Insights

1. **Laptops and smartphones drive the business.** The top 3 products (Laptop, Smartphone, Tablet) bring **58.8%** of revenue, and 6 of 12 products make up 80% of sales.
2. **High volume is not high revenue.** Wireless Earbuds sell the most units (358) but earn only 5.5% of revenue.
3. **Sales peak in the festive season.** October is the best month, and Oct-Dec together give **33.4%** of yearly revenue.
4. **February is the weakest month** (₹9.25 L), so there is room to grow in the off-season.
5. **Sales are concentrated in a few cities.** Bengaluru, Mumbai and Hyderabad together give about 50% of revenue, while Kochi, Ahmedabad and Coimbatore are the smallest markets.

## Business Recommendations

1. **Prepare for Oct-Dec:** build inventory and start campaigns before October.
2. **Protect top earners:** keep Laptops and Smartphones always in stock.
3. **Cross-sell:** bundle high-volume accessories (e.g. Wireless Earbuds) with premium devices to raise the average order value.
4. **Fix slow months:** run discounts or flash sales in February.
5. **Grow smaller cities:** run targeted marketing in low-revenue cities and strengthen delivery and loyalty offers in the top cities.
6. **Improve data quality:** add validation at order entry to prevent duplicates, missing values and wrong revenue.

## Python Concepts and Skills Demonstrated

`pd.read_csv` · `head / info` · `isnull` · `drop_duplicates` · `to_datetime` · `groupby + agg` · `transform` · `fillna` · `pct_change` · `rank` · NumPy `isclose / allclose / arange` · Matplotlib line, bar and horizontal-bar charts with annotations · f-string reporting · `assert` validation

## Future Enhancements

- Add a product-category column and analyse category performance
- Add customer data for repeat-customer and retention analysis
- Build an interactive dashboard (Plotly / Streamlit)
- Forecast next year's monthly sales
- Connect to a real sales database or API

## Author

**Jeeva S**
GitHub: [github.com/Sjeeva2910](https://github.com/Sjeeva2910)
LinkedIn: [linkedin.com/in/sjeeva2910](https://www.linkedin.com/in/sjeeva2910/)
