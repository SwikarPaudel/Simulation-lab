import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import chi2
# Constants
iterator = 3 # Number of random numbers to generate
a = 29 # Multiplier
b = 37 # Increment
p = 256 # Modulus
n = 8 # Number of bins for Chi-Square test
x02 = 0 # Chi-Square statistic initialization
critical_value = chi2.pdf(1 - 0.05, df = n - 1) # Chi-Square critical value
# Initialize arrays
r = np.ones(shape=(iterator), dtype=int) # Array to store generated random numbers
ei = iterator / n # Expected frequency for each bin
c = np.zeros(shape=(n), dtype=int) # Bin counts
# Initial seed
r[0] = 42
# Generate random numbers using LCG
for i in range(0, iterator - 1):
    r[i + 1] = (r[i] * a + b) % p
  # Bin the generated numbers and compute frequencies
    for i in range(iterator):
        if r[i] <= 31:
            c[0] += 1
        elif r[i] <= 63:
            c[1] += 1
        elif r[i] <= 95:
            c[2] += 1
        elif r[i] <= 127:
            c[3] += 1
        elif r[i] <= 159:
            c[4] += 1
        elif r[i] <= 191:
            c[5] += 1
        elif r[i] <= 223:
            c[6] += 1
        elif r[i] <= 255:
            c[7] += 1
# Compute Chi-Square statistic
for i in range(n):
 		x02 += ((c[i] - ei) ** 2) / ei
 
# Print result
print("Values of r:", r)
print("Values of c (bin frequencies):", c)
print("Value of Chi-Square statistic (x02):", x02)
print("The critical value is", critical_value)
print("Chi square test passed" if x02 <= critical_value else "Chi squsre test failed")

# Visualize the generated random numbers
plt.figure()
plt.plot(r, label="Generated Sequence (r)")
plt.xlabel("Index")
plt.ylabel("Random Number")
plt.title("LCG Generated Sequence")

plt.legend()
