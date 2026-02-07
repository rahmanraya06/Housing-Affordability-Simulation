import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Simulate household data
np.random.seed(42)
num_households = 500

annual_income = np.random.normal(loc=60000, scale=20000, size=num_households)
annual_income = np.clip(annual_income, 15000, None)

monthly_rent = np.random.normal(loc=1500, scale=400, size=num_households)
monthly_rent = np.clip(monthly_rent, 500, None)

# Create DataFrame
df = pd.DataFrame({
    "annual_income": annual_income,
    "monthly_rent": monthly_rent
})

df["annual_rent"] = df["monthly_rent"] * 12
df["rent_burden"] = df["annual_rent"] / df["annual_income"]
df["rent_burdened"] = df["rent_burden"] > 0.30

# Summary
avg_rent_burden = df["rent_burden"].mean()
percent_burdened = df["rent_burdened"].mean() * 100

print(f"Average Rent Burden: {avg_rent_burden:.2f}")
print(f"Percent Rent Burdened: {percent_burdened:.1f}%")

# Plot
plt.figure(figsize=(10,6))
plt.scatter(df["annual_income"], df["rent_burden"], alpha=0.6, color="purple")
plt.axhline(0.30, color="red", linestyle="--", label="30% Threshold")
plt.xlabel("Annual Household Income ($)")
plt.ylabel("Rent Burden (Rent / Income)")
plt.title("Simulated Housing Rent Burden by Household Income")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()