import numpy as np
from scipy.stats import binom
import math
np.random.seed(69)

n: int = 12
p: float = 0.75
k_min: int = 8

binomial = sum(math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(k_min, n + 1))
print(binomial)

print(binom.sf(k_min - 1, n, p))

x = np.random.binomial(n, p, 1_000_000)

print(len(x[x>=k_min]) / len(x))

