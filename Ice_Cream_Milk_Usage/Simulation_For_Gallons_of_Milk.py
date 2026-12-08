import numpy as np
import matplotlib.pyplot as plt

# 1. Scenario parameters from Item stock calculator.xlsx (Vasa Vasa - Ice Cream/Milk)
mean_scoops = 2.5              # 1.1 Average scoops bought per person
std_scoops = 0.5               # 1.2 Standard deviation of scoops bought (marked as fake data in sheet)
min_scoops = 0.0               # 1.3 Minimum scoops bought per person (0 gallons)
max_scoops = 3.0               # 1.4 Maximum scoops bought per person (3 scoops * 0.05 gal = 0.15 gal)
milk_per_scoop = 0.0205          # 1.5 Gallons of milk per scoop of ice cream

# 2. Initialize a reproducible NumPy generator for 10,000 simulations
rng = np.random.default_rng(seed=42)  # 2.1 Fixed seed so results are reproducible
n_simulations = 10_000                 # 2.2 Total number of simulated customer trials

# 3. Simulate bounded scoops per customer using pure NumPy rejection sampling
scoops_pp = np.empty(n_simulations, dtype=float)  # 3.1 Pre-allocate float array for valid scoop draws
filled = 0                                        # 3.2 Track how many valid values have been stored

while filled < n_simulations:
    draws = rng.normal(loc=mean_scoops, scale=std_scoops, size=n_simulations * 2)  # 3.3 Draw extra normal samples
    valid = draws[(draws >= min_scoops) & (draws <= max_scoops)]                   # 3.4 Keep draws within [0.0, 3.0] scoops
    take = min(len(valid), n_simulations - filled)                                 # 3.5 Prevent writing past array end
    scoops_pp[filled:filled + take] = valid[:take]                              # 3.6 Store accepted scoop counts
    filled += take                                                                 # 3.7 Update count of stored samples

# 4. Convert simulated scoops per customer into gallons of milk
gallons_pp = scoops_pp * milk_per_scoop  # 4.1 Gallons of milk bought per customer

# 5. Compute required summary statistics for gallons bought per customer
mean_val = np.mean(gallons_pp)           # 5.1 Mean expected gallons bought per customer
median_val = np.median(gallons_pp)       # 5.2 Median gallons bought (50th percentile)
std_val = np.std(gallons_pp, ddof=1)     # 5.3 Sample standard deviation of gallons bought
p5_val = np.percentile(gallons_pp, 5)    # 5.4 5th percentile (bottom 5% cutoff)
p95_val = np.percentile(gallons_pp, 95)  # 5.5 95th percentile (top 5% cutoff)

# 6. Compute extra scenario metrics (min/max and 500-customer weekend demand)
min_val = np.min(gallons_pp)             # 6.1 Minimum gallons bought in a single customer simulation
max_val = np.max(gallons_pp)             # 6.2 Maximum gallons bought in a single customer simulation
avg_stock_milk = 95.1                    # 6.3 Average stock of milk (+ ice cream) in gallons
avg_weekend_cust = 500                   # 6.4 Average number of customers per weekend
mean_weekend_gal = mean_val * avg_weekend_cust  # 6.5 Expected weekend milk demand for 500 customers

# 7. Print all required and supplementary results
print(f"Simulations:           {n_simulations}")
print(f"Mean Expected Value:   {mean_val:.4f} gal ({np.mean(scoops_pp):.2f} scoops)")
print(f"Median Expected Value: {median_val:.4f} gal ({np.median(scoops_pp):.2f} scoops)")
print(f"Standard Deviation:    {std_val:.4f} gal ({np.std(scoops_pp, ddof=1):.2f} scoops)")
print(f"5th Percentile (P5):   {p5_val:.4f} gal ({np.percentile(scoops_pp, 5):.2f} scoops)")
print(f"95th Percentile (P95): {p95_val:.4f} gal ({np.percentile(scoops_pp, 95):.2f} scoops)")
print("---")
print(f"Min / Max Per Cust:    {min_val:.4f} / {max_val:.4f} gal")
print(f"Avg Stock (Milk):      {avg_stock_milk:.1f} gal")
print(f"Mean Weekend Demand:   {mean_weekend_gal:.2f} gal ({avg_weekend_cust} customers)")

# 8. Plot histogram of gallons of milk bought per customer with P5, Mean, and P95 markers
plt.figure(figsize=(10, 6))  # 8.1 Create a new figure with 10x6 dimensions
plt.hist(gallons_pp, bins=40, color='#2A9D8F', edgecolor='black', alpha=0.82)  # 8.2 Plot 40-bin histogram of gallons per customer

plt.axvline(p5_val, color='#D95F02', linestyle='--', linewidth=2.2, label=f'P5 (5th Percentile): {p5_val:.4f} gal')      # 8.3 Vertical dashed line for P5
plt.axvline(mean_val, color='#E6194B', linestyle='-', linewidth=2.5, label=f'Mean Expected Value: {mean_val:.4f} gal')    # 8.4 Vertical solid line for Mean
plt.axvline(p95_val, color='#2CA02C', linestyle='--', linewidth=2.2, label=f'P95 (95th Percentile): {p95_val:.4f} gal')   # 8.5 Vertical dashed line for P95

plt.title("Monte Carlo Simulation: Milk Bought Per Customer in Ice Cream (10,000 Simulations)", fontsize=13, fontweight='bold')  # 8.6 Add chart title
plt.xlabel("Milk Bought Per Customer (Gallons)", fontsize=11, fontweight='bold')                                                 # 8.7 Label x-axis
plt.ylabel("Frequency (Number of Simulations)", fontsize=11, fontweight='bold')                                                  # 8.8 Label y-axis
plt.legend(loc='upper left')                # 8.9 Display legend in the upper-left corner
plt.grid(axis='y', linestyle=':', alpha=0.5)  # 8.10 Add subtle horizontal gridlines
plt.tight_layout()                            # 8.11 Adjust spacing to prevent label clipping
plt.show()                                    # 8.12 Display the histogram graph
