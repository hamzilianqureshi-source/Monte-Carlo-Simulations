import numpy as np
import matplotlib.pyplot as plt

# 1. Job scenario inputs from McDonald's Cashier Research
hourly_pay = 13.46             # Base hourly wage ($)
mean_hours = 8.5               # Average shift length (hours)
std_hours = 0.5                # Shift length standard deviation (30 min = 0.5 hrs)
min_hours = 8.0                # Minimum shift length allowed per day (hours)
max_hours = 10.0               # Maximum shift length allowed per day (hours)
overtime_threshold = 8.0       # Hours worked past this mark qualify for overtime
overtime_multiplier = 1.5      # Overtime pay rate multiplier (1.5x base pay)


# 2. Run 10,000 Monte Carlo shift simulations
rng = np.random.default_rng(seed=42)  # Reproducible random number generator
n_simulations = 10_000                 # Total number of simulated shifts

# Pre-allocate array and use rejection sampling so shift lengths stay strictly
# within [min_hours, max_hours] without piling up values at the 8.0-hour floor
hours_worked = np.empty(n_simulations, dtype=float)
filled = 0

while filled < n_simulations:
    draws = rng.normal(loc=mean_hours, scale=std_hours, size=n_simulations * 2)
    valid = draws[(draws >= min_hours) & (draws <= max_hours)]
    take = min(len(valid), n_simulations - filled)
    hours_worked[filled:filled + take] = valid[:take]
    filled += take


# 3. Calculate regular pay, overtime pay, and daily earnings
regular_hours = np.minimum(hours_worked, overtime_threshold)  # Up to 8.0 regular hours
overtime_hours = np.maximum(0.0, hours_worked - overtime_threshold)  # Hours above 8.0

# Tips are not permitted for this role ($0), so total wage = regular + overtime pay
daily_wage = (regular_hours * hourly_pay) + (overtime_hours * hourly_pay * overtime_multiplier)

# 4. Compute required summary statistics
mean_val = np.mean(daily_wage)               # Average daily wage across all simulations
median_val = np.median(daily_wage)           # Middle daily wage (50th percentile)
std_val = np.std(daily_wage, ddof=1)         # Sample standard deviation of daily wage
p5_val = np.percentile(daily_wage, 5)        # 5th percentile (bottom 5% cutoff)
p95_val = np.percentile(daily_wage, 95)      # 95th percentile (top 5% cutoff)

# Extra scenario-specific metrics
mean_hrs = np.mean(hours_worked)
mean_ot_hrs = np.mean(overtime_hours)
mean_ot_pay = np.mean(overtime_hours * hourly_pay * overtime_multiplier)
min_val = np.min(daily_wage)
max_val = np.max(daily_wage)

# 5. Print outputs
print(f"Simulations:           {n_simulations}")
print(f"Mean Expected Value:   ${mean_val:.2f}")
print(f"Median Expected Value: ${median_val:.2f}")
print(f"Standard Deviation:    ${std_val:.2f}")
print(f"5th Percentile (P5):   ${p5_val:.2f}")
print(f"95th Percentile (P95): ${p95_val:.2f}")
print("---")
print(f"Mean Hours Worked:     {mean_hrs:.2f} hrs")
print(f"Mean Overtime Hours:   {mean_ot_hrs:.2f} hrs")
print(f"Mean Overtime Pay:     ${mean_ot_pay:.2f}")
print(f"Min / Max Wage:        ${min_val:.2f} / ${max_val:.2f}")

# 6. Plot histogram of daily earnings with P5, Mean, and P95 markers
plt.figure(figsize=(10, 6))  # 6.1 Create a new figure with 10x6 dimensions
plt.hist(daily_wage, bins=40, color='#3B7EA1', edgecolor='black', alpha=0.82)  # 6.2 Plot 40-bin histogram of daily earnings

plt.axvline(p5_val, color='#D95F02', linestyle='--', linewidth=2.2, label=f'P5 (5th Percentile): ${p5_val:.2f}')      # 6.3 Vertical dashed line for P5
plt.axvline(mean_val, color='#E6194B', linestyle='-', linewidth=2.5, label=f'Mean Expected Value: ${mean_val:.2f}')    # 6.4 Vertical solid line for Mean
plt.axvline(p95_val, color='#2CA02C', linestyle='--', linewidth=2.2, label=f'P95 (95th Percentile): ${p95_val:.2f}')   # 6.5 Vertical dashed line for P95

plt.title("Monte Carlo Simulation: McDonald's Cashier Daily Earnings (10,000 Simulations)", fontsize=13, fontweight='bold')  # 6.6 Add chart title
plt.xlabel("Daily Earnings ($)", fontsize=11, fontweight='bold')                                                              # 6.7 Label x-axis
plt.ylabel("Frequency (Number of Simulations)", fontsize=11, fontweight='bold')                                               # 6.8 Label y-axis
plt.legend(loc='upper right')               # 6.9 Display legend for P5, Mean, and P95
plt.grid(axis='y', linestyle=':', alpha=0.5)  # 6.10 Add subtle horizontal gridlines
plt.tight_layout()                            # 6.11 Adjust spacing to prevent label clipping
plt.show()                                    # 6.12 Display the histogram graph