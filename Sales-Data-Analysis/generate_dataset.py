"""
generate_dataset.py
-------------------
Creates sales_data.csv: a realistic, SYNTHETIC e-commerce electronics
sales dataset for the Sales Data Analysis project.

The data is generated with a fixed random seed, so running this script
always gives exactly the same file. A small amount of "messy" data
(missing values, duplicates, wrong revenue, inconsistent city names) is
added on purpose so the data-cleaning section of the notebook has real work to do.

Run:  python generate_dataset.py
"""

import numpy as np
import pandas as pd

rng = np.random.default_rng(seed=42)
N_ORDERS = 1500

# ------------------------------------------------------------------
# Product catalogue: name -> (base price in INR, max quantity, order share)
# ------------------------------------------------------------------
products = {
    "Laptop":            (55000, 2, 0.04),
    "Smartphone":        (22000, 2, 0.09),
    "Tablet":            (18000, 3, 0.05),
    "Smart Watch":       (6500,  3, 0.08),
    "Wireless Earbuds":  (2500,  5, 0.14),
    "Bluetooth Speaker": (3200,  4, 0.09),
    "Monitor":           (12500, 3, 0.05),
    "Keyboard":          (1200,  4, 0.09),
    "Mouse":             (650,   5, 0.12),
    "Webcam":            (2800,  3, 0.05),
    "Power Bank":        (1500,  5, 0.11),
    "External SSD":      (5400,  4, 0.09),
}

cities = {
    "Chennai": 0.14, "Bengaluru": 0.17, "Mumbai": 0.16, "Delhi": 0.16,
    "Hyderabad": 0.12, "Kolkata": 0.07, "Pune": 0.08, "Coimbatore": 0.04,
    "Ahmedabad": 0.03, "Kochi": 0.03,
}

# Seasonality: festive season (Oct-Dec) sells much more
month_weight = {1: 0.90, 2: 0.85, 3: 1.00, 4: 0.95, 5: 0.90, 6: 0.85,
                7: 0.90, 8: 1.00, 9: 1.05, 10: 1.45, 11: 1.60, 12: 1.25}

# ------------------------------------------------------------------
# Dates (all of 2024), weekends sell slightly more
# ------------------------------------------------------------------
all_days = pd.date_range("2024-01-01", "2024-12-31", freq="D")
day_weight = np.array([month_weight[d.month] * (1.15 if d.weekday() >= 5 else 1.0)
                       for d in all_days])
day_weight = day_weight / day_weight.sum()
order_dates = np.sort(rng.choice(all_days, size=N_ORDERS, p=day_weight))

# ------------------------------------------------------------------
# Products, quantities, prices, cities
# ------------------------------------------------------------------
product_names = list(products.keys())
product_probs = [products[p][2] for p in product_names]
chosen_products = rng.choice(product_names, size=N_ORDERS, p=product_probs)

quantities = []
prices = []
for name in chosen_products:
    base_price, max_qty, _ = products[name]
    q_values = np.arange(1, max_qty + 1)
    q_probs = 1 / q_values ** 1.5          # smaller quantities are more common
    q_probs = q_probs / q_probs.sum()
    quantities.append(int(rng.choice(q_values, p=q_probs)))
    # small price variation (offers / price changes), rounded to nearest 10
    factor = rng.choice([0.95, 1.00, 1.00, 1.05])
    prices.append(int(round(base_price * factor, -1)))

city_list = rng.choice(list(cities.keys()), size=N_ORDERS, p=list(cities.values()))

df = pd.DataFrame({
    "Order ID": [f"ORD-{10001 + i}" for i in range(N_ORDERS)],
    "Date": pd.to_datetime(order_dates).strftime("%Y-%m-%d"),
    "Product": chosen_products,
    "Quantity": quantities,
    "Price": prices,
    "City": city_list,
})
df["Revenue"] = df["Quantity"] * df["Price"]          # correct revenue first

# ------------------------------------------------------------------
# Add realistic data-quality problems (on purpose)
# ------------------------------------------------------------------
def pick(n):
    """Pick n random row positions."""
    return rng.choice(N_ORDERS, size=n, replace=False)

df["Quantity"] = df["Quantity"].astype("Int64")
df["Price"] = df["Price"].astype("Int64")

# wrong revenue values (do not match Quantity x Price)
wrong = pick(25)
df.loc[wrong, "Revenue"] = (df.loc[wrong, "Revenue"] * rng.choice([0.8, 1.2, 1.5], size=25)).round()

# missing values
df.loc[pick(20), "Quantity"] = pd.NA
df.loc[pick(15), "Price"] = pd.NA
df.loc[pick(20), "City"] = np.nan
df.loc[pick(8), "Date"] = np.nan
df.loc[pick(8), "Product"] = np.nan
df.loc[pick(15), "Revenue"] = np.nan

# inconsistent city spelling / spaces
messy = pick(30)
for i, row_pos in enumerate(messy):
    city = df.loc[row_pos, "City"]
    if isinstance(city, str):
        df.loc[row_pos, "City"] = [city.lower(), city.upper(), city + " "][i % 3]

# exact duplicate rows
duplicates = df.sample(n=30, random_state=7)
df = pd.concat([df, duplicates], ignore_index=True)
df = df.sort_values("Order ID", kind="stable").reset_index(drop=True)

df.to_csv("sales_data.csv", index=False)
print(f"Saved sales_data.csv with {len(df)} rows and {df.shape[1]} columns")
