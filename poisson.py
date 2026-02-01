import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import poisson

# Parameters
lambda_decay = 4.0 
num_intervals = 10000 

# Simulation
decay_counts = np.random.poisson(lam=lambda_decay, size=num_intervals)

# Comparison Statistics
print(f"Theoretical Mean: {lambda_decay}")
print(f"Simulated Mean:   {np.mean(decay_counts):.4f}")
print(f"Simulated Var:    {np.var(decay_counts):.4f}")

# Plotting
count_range = np.arange(0, np.max(decay_counts) + 1)
theoretical_counts = poisson.pmf(count_range, mu=lambda_decay) * num_intervals

plt.figure(figsize=(9, 5))
# Use align='center' to ensure bars sit exactly on the integers
plt.bar(count_range, np.bincount(decay_counts), alpha=0.5, color='skyblue', label="Simulated")
plt.step(count_range, theoretical_counts, where='mid', color='red', label="Theoretical (PMF)")

plt.xlabel("Decay events per interval")
plt.ylabel("Frequency")
plt.title(f"Radioactive Decay ($\lambda={lambda_decay}$)")
plt.legend()
plt.show()