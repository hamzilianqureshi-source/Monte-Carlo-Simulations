import numpy as np
import matplotlib.pyplot as plt

# 1. Scenario parameters from JOB SCENARIO.xlsx
hourly_pay = 13.46             # 1.1 Base hourly wage ($)
mean_hours = 8.5               # 1.2 Average shift length (hours)
std_hours = 0.5                # 1.3 Standard deviation of shift length (30 min = 0.5 hrs)
min_hours = 8.0                # 1.4 Minimum shift length allowed per day (hours)
max_hours = 10.0               # 1.5 Maximum shift length allowed per day (hours)
overtime_threshold = 8.0       # 1.6 Regular hours cap before overtime starts
overtime_multiplier = 1.5      # 1.7 Overtime pay multiplier (1.5x base rate)

# 2. Initialize reproducible NumPy generator for 10,000 simulations
rng = np.random.default_rng(seed=42)  # 2.1 Fixed seed for reproducible results
n_simulations = 10_000                 # 2.2 Number of simulated shifts

# 3. Draw normal hours and clip values crossing the min/max thresholds
raw_hours = rng.normal(loc=mean_hours, scale=std_hours, size=n_simulations)  # 3.1 Draw 10,000 normal shift lengths
hours_worked = np.clip(raw_hours, min_hours, max_hours)                        # 3.2 Clip out-of-range hours to [8.0, 10.0]

# 4. Calculate regular pay, overtime pay, and daily earnings
regular_hours = np.minimum(hours_worked, overtime_threshold)  # 4.1 Paid regular hours (up to 8.0)
overtime_hours = np.maximum(0.0, hours_worked - overtime_threshold)  # 4.2 Paid overtime hours (above 8.0)
daily_wage = (regular_hours * hourly_pay) + (overtime_hours * hourly_pay * overtime_multiplier)  # 4.3 Total daily wage ($)

# 5. Compute required summary statistics
mean_val = np.mean(daily_wage)           # 5.1 Mean expected daily wage
median_val = np.median(daily_wage)       # 5.2 Median daily wage (50th percentile)
std_val = np.std(daily_wage, ddof=1)     # 5.3 Sample standard deviation
p5_val = np.percentile(daily_wage, 5)    # 5.4 5th percentile (bottom 5%)
p95_val = np.percentile(daily_wage, 95)  # 5.5 95th percentile (top 5%)

# 6. Print required outputs
print(f"Simulations:           {n_simulations}")
print(f"Mean Expected Value:   ${mean_val:.2f}")
print(f"Median Expected Value: ${median_val:.2f}")
print(f"Standard Deviation:    ${std_val:.2f}")
print(f"5th Percentile (P5):   ${p5_val:.2f}")
print(f"95th Percentile (P95): ${p95_val:.2f}")

# 7. Plot histogram with P5, Mean, and P95 markers
plt.figure(figsize=(10, 6))  # 7.1 Create figure canvas
plt.hist(daily_wage, bins=40, color='#3B7EA1', edgecolor='black', alpha=0.82)  # 7.2 Plot 40-bin histogram

plt.axvline(p5_val, color='#D95F02', linestyle='--', linewidth=2.2, label=f'P5 (5th Percentile): ${p5_val:.2f}')      # 7.3 Line for P5
plt.axvline(mean_val, color='#E6194B', linestyle='-', linewidth=2.5, label=f'Mean Expected Value: ${mean_val:.2f}')    # 7.4 Line for Mean
plt.axvline(p95_val, color='#2CA02C', linestyle='--', linewidth=2.2, label=f'P95 (95th Percentile): ${p95_val:.2f}')   # 7.5 Line for P95

plt.title("Monte Carlo Simulation: McDonald's Cashier Daily Earnings (10,000 Simulations)", fontsize=13, fontweight='bold')  # 7.6 Chart title
plt.xlabel("Daily Earnings ($)", fontsize=11, fontweight='bold')                                                              # 7.7 X-axis label
plt.ylabel("Frequency (Number of Simulations)", fontsize=11, fontweight='bold')                                               # 7.8 Y-axis label
plt.legend(loc='upper right')               # 7.9 Show legend
plt.grid(axis='y', linestyle=':', alpha=0.5)  # 7.10 Add horizontal gridlines
plt.tight_layout()                            # 7.11 Adjust layout padding
plt.show()                                    # 7.12 Display chart