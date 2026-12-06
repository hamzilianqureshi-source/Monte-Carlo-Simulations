import numpy as np
import matplotlib.pyplot as plt

# 1. Scenario parameters for slices eaten per person from PIZZA SCENARIO.xlsx
mean_slices = 3.5              # 1.1 Average slices eaten per person
std_slices = 1.5               # 1.2 Standard deviation of slices eaten (marked as fake data in sheet)
min_slices = 0.0               # 1.3 Minimum slices eaten per person
max_slices = 6.0               # 1.4 Maximum slices eaten per person

# 2. Set up a reproducible NumPy generator for 10,000 simulations
rng = np.random.default_rng(seed=42)  # 2.1 Fixed seed so results are reproducible
n_simulations = 10_000                 # 2.2 Total number of simulated trials

# 3. Pre-allocate array and use rejection sampling so values stay within [0.0, 6.0]
slices_eaten = np.empty(n_simulations, dtype=float)  # 3.1 Empty float array to store valid draws
filled = 0                                           # 3.2 Counter for how many valid samples are stored

while filled < n_simulations:
    # 3.3 Draw extra normal samples per loop to fill the array faster
    draws = rng.normal(loc=mean_slices, scale=std_slices, size=n_simulations * 2)
    valid = draws[(draws >= min_slices) & (draws <= max_slices)]                   # 3.4 Keep only draws inside [0.0, 6.0]
    take = min(len(valid), n_simulations - filled)                                 # 3.5 Limit slice so we do not overflow
    slices_eaten[filled:filled + take] = valid[:take]                              # 3.6 Copy accepted values into array
    filled += take                                                                 # 3.7 Increment filled sample count

# 4. Compute required summary statistics
mean_val = np.mean(slices_eaten)             # 4.1 Mean expected slices eaten
median_val = np.median(slices_eaten)         # 4.2 Median slices eaten (50th percentile)
std_val = np.std(slices_eaten, ddof=1)       # 4.3 Sample standard deviation
p5_val = np.percentile(slices_eaten, 5)      # 4.4 5th percentile (bottom 5%)
p95_val = np.percentile(slices_eaten, 95)    # 4.5 95th percentile (top 5%)

# 5. Extra scenario-specific context
min_val = np.min(slices_eaten)               # 5.1 Minimum simulated slices eaten
max_val = np.max(slices_eaten)               # 5.2 Maximum simulated slices eaten
mean_eight_slice_pizzas = mean_val / 8.0     # 5.3 Equivalent whole pizzas assuming an 8-slice pizza

# 6. Print outputs
print(f"Simulations:           {n_simulations}")
print(f"Mean Expected Value:   {mean_val:.2f} slices")
print(f"Median Expected Value: {median_val:.2f} slices")
print(f"Standard Deviation:    {std_val:.2f} slices")
print(f"5th Percentile (P5):   {p5_val:.2f} slices")
print(f"95th Percentile (P95): {p95_val:.2f} slices")
print(f"Min / Max Slices:      {min_val:.2f} / {max_val:.2f} slices")
print(f"Mean 8-Slice Pizzas:   {mean_eight_slice_pizzas:.2f} pizzas/person")

# 7. Plot histogram of slices eaten per person with P5, Mean, and P95 markers
plt.figure(figsize=(10, 6))  # 7.1 Create a new figure with 10x6 dimensions
plt.hist(slices_eaten, bins=40, color='#E07A5F', edgecolor='black', alpha=0.82)  # 7.2 Plot 40-bin histogram of slices eaten

plt.axvline(p5_val, color='#D95F02', linestyle='--', linewidth=2.2, label=f'P5 (5th Percentile): {p5_val:.2f} slices')      # 7.3 Vertical dashed line for P5
plt.axvline(mean_val, color='#E6194B', linestyle='-', linewidth=2.5, label=f'Mean Expected Value: {mean_val:.2f} slices')    # 7.4 Vertical solid line for Mean
plt.axvline(p95_val, color='#2CA02C', linestyle='--', linewidth=2.2, label=f'P95 (95th Percentile): {p95_val:.2f} slices')   # 7.5 Vertical dashed line for P95

plt.title("Monte Carlo Simulation: Slices Eaten Per Person (10,000 Simulations)", fontsize=13, fontweight='bold')  # 7.6 Add chart title
plt.xlabel("Slices Eaten Per Person", fontsize=11, fontweight='bold')                                             # 7.7 Label x-axis
plt.ylabel("Frequency (Number of Simulations)", fontsize=11, fontweight='bold')                                   # 7.8 Label y-axis
plt.legend(loc='upper left')                # 7.9 Display legend in the upper-left corner
plt.grid(axis='y', linestyle=':', alpha=0.5)  # 7.10 Add subtle horizontal gridlines
plt.tight_layout()                            # 7.11 Adjust spacing to prevent label clipping
plt.show()                                    # 7.12 Display the histogram graph