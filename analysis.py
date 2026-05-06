import pandas as pd
import matplotlib.pyplot as plt

# Load CSV
df = pd.read_csv("solar_inventory.csv")

# ===== BASIC STATS =====
avg_capacity = df["Solar Capacity (kW)"].mean()
median_capacity = df["Solar Capacity (kW)"].median()

print(f"Average Capacity: {avg_capacity:.2f} kW")
print(f"Median Capacity: {median_capacity:.2f} kW")

# ===== HISTOGRAM =====
plt.figure()
plt.hist(df["Solar Capacity (kW)"], bins=10)
plt.title("Solar Capacity Distribution")
plt.xlabel("Solar Capacity (kW)")
plt.ylabel("Number of Buildings")

# Save graph
plt.savefig("solar_distribution.png")

print("Graph saved as solar_distribution.png")

plt.show()
