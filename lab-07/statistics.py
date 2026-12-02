import numpy as np
from scipy.stats import binom, poisson, norm, uniform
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

# Normal

mu: float = 4.5
sigma: float = 1
a: float = 2
b: float = 7


def phi(z: float) -> float:
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


z_a = (a - mu) / sigma
z_b = (b - mu) / sigma

normal_formula = phi(z_b) - phi(z_a)
print(normal_formula)

normal_symmetric = 2 * phi(z_b) - 1
print(normal_symmetric)

normal_scipy = norm.cdf(b, mu, sigma) - norm.cdf(a, mu, sigma)
print(normal_scipy)

x = np.random.normal(mu, sigma, 1_000_000)
normal_mc = ((x > a) & (x < b)).mean()
print(normal_mc)

# Uniform

low: float = 20
high: float = 60
a: float = 33
b: float = 48

uniform_formula = (b - a) / (high - low)
print(uniform_formula)

uniform_scipy = uniform.cdf(b, loc=low, scale=high - low) - uniform.cdf(a, loc=low, scale=high - low)
print(uniform_scipy)

x = np.random.uniform(low, high, 1_000_000)
uniform_mc = ((x > a) & (x < b)).mean()
print(uniform_mc)