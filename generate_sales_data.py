import csv
import random
from datetime import date, timedelta

random.seed(42)

CATEGORIES = ["Electronics", "Apparel", "Home", "Food", "Beauty"]
REGIONS = ["North", "South", "East", "West", "Central"]
SEGMENTS = ["Retail", "Wholesale", "Online", "Enterprise"]

# Realistic base sales per category (avg per unit)
CATEGORY_PRICE = {
    "Electronics": (80, 600),
    "Apparel":     (20, 150),
    "Home":        (30, 300),
    "Food":        (5,  60),
    "Beauty":      (10, 120),
}

# Regional multipliers (some regions spend more)
REGION_MULT = {"North": 1.1, "South": 0.95, "East": 1.2, "West": 1.05, "Central": 0.9}

# Seasonal boosts by month (1-12)
SEASONAL = {1:0.85, 2:0.8, 3:0.9, 4:0.95, 5:1.0, 6:1.05,
            7:1.0,  8:1.05, 9:1.1, 10:1.15, 11:1.35, 12:1.5}

start = date(2025, 5, 21)
end   = date(2026, 5, 20)
date_range = (end - start).days

rows = []
for _ in range(500):
    d = start + timedelta(days=random.randint(0, date_range))
    cat = random.choice(CATEGORIES)
    region = random.choice(REGIONS)
    segment = random.choice(SEGMENTS)

    units = random.randint(1, 40)
    lo, hi = CATEGORY_PRICE[cat]
    unit_price = random.uniform(lo, hi)
    seasonal = SEASONAL[d.month]
    reg_mult = REGION_MULT[region]

    sales = round(units * unit_price * seasonal * reg_mult, 2)

    rows.append({
        "date": d.isoformat(),
        "product_category": cat,
        "region": region,
        "sales_amount": sales,
        "units_sold": units,
        "customer_segment": segment,
    })

rows.sort(key=lambda r: r["date"])

with open("output/sales_data.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["date","product_category","region","sales_amount","units_sold","customer_segment"])
    writer.writeheader()
    writer.writerows(rows)

print(f"Written {len(rows)} rows to output/sales_data.csv")
