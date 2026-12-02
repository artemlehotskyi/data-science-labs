import numpy as np
from scipy.stats import binom, poisson
import math
np.random.seed(69)
#Binomial

n: int = 12
p: float = 0.75
k_min: int = 8

binomial = sum(math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(k_min, n + 1))
print(binomial)

print(binom.sf(k_min - 1, n, p))

x = np.random.binomial(n, p, 1_000_000)

print(len(x[x>=k_min]) / len(x))

# Poisson

rate_per_min: float = 3
minutes: int = 4
lam: float = rate_per_min * minutes
k_min: int = 7

poisson_formula = 1 - sum(lam ** k / math.factorial(k) * math.exp(-lam) for k in range(k_min))
print(poisson_formula)

print(poisson.sf(k_min - 1, lam))

x_1 = np.random.poisson(lam, 1_000_000)
print(len(x_1[x_1>=k_min]) / len(x_1))