"""Bank customer churn and retention analysis on SYNTHETIC data."""
import sqlite3
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)      # repeatable results
N = 20_000                          # customers

# --- 1. Generate customers ---
tenure = rng.integers(1, 121, N)                       # months with the bank
products = rng.choice([1, 2, 3], N, p=[.5, .38, .12])  # products held
active = rng.choice([0, 1], N, p=[.4, .6])             # recently active?
complaint = rng.choice([0, 1], N, p=[.9, .1])          # raised a complaint?
balance = rng.gamma(2, 9000, N).round(2)

# Churn probability: ASSUMED effects
p = .22 - .0008*tenure - .05*(products - 1) - .08*active + .18*complaint
churned = (rng.random(N) < np.clip(p, .02, .9)).astype(int)

df = pd.DataFrame(dict(tenure=tenure, products=products, active=active,
                       complaint=complaint, balance=balance, churned=churned))
df.to_csv("customers.csv", index=False)

# --- 2. Segment with SQL ---
con = sqlite3.connect(":memory:")
df.to_sql("c", con, index=False)
rate = "COUNT(*) AS customers, ROUND(100.0*AVG(churned),1) AS churn_pct"
queries = {
    "By tenure group": f"SELECT CASE WHEN tenure<=12 THEN '1: 0-1 yr' WHEN tenure<=60 THEN '2: 1-5 yrs' ELSE '3: 5+ yrs' END AS grp, {rate} FROM c GROUP BY grp ORDER BY grp",
    "By products held": f"SELECT products, {rate} FROM c GROUP BY products",
    "By activity": f"SELECT active, {rate} FROM c GROUP BY active",
    "By complaint": f"SELECT complaint, {rate} FROM c GROUP BY complaint",
}
results = {k: pd.read_sql(q, con) for k, q in queries.items()}
for name, table in results.items():
    print(name, table, sep="\n")

# --- 3. Chart ---
t = results["By products held"]
plt.bar(t["products"].astype(str), t.churn_pct)
plt.title("Churn by products held (synthetic data)")
plt.ylabel("Churn %")
plt.savefig("chart.png", dpi=150, bbox_inches="tight")
