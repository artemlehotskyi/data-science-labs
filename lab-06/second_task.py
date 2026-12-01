import numpy as np
from collections.abc import Callable


def f(a: float, b: float) -> float:
    return 2 * a ** 2 + 5 * a * b + 3 * b ** 2 + 4 * a - 3


def grad(a: float, b: float) -> np.ndarray:
    return np.array([4 * a + 5 * b + 4, 5 * a + 6 * b])


def gradient_descent_2d(
    f: Callable[[float, float], float],
    grad: Callable[[float, float], np.ndarray],
    w0: np.ndarray,
    alpha: float = 0.01,
    epsilon: float = 1e-7,
    max_iter: int = 10_000,
) -> tuple[np.ndarray, float, int, bool]:
    w0 = np.asarray(w0, dtype=float)
    n = 0
    while True:
        w = w0 - alpha * grad(w0[0], w0[1])
        n += 1
        if not np.all(np.isfinite(w)):
            return w, float("nan"), n, False
        if np.sum(np.abs(w - w0)) <= epsilon:
            return w, f(w[0], w[1]), n, True
        if n >= max_iter:
            return w, f(w[0], w[1]), n, False
        w0 = w


for start in [[0, 0], [1, 1], [-5, 3]]:
    w, fw, n, converged = gradient_descent_2d(f, grad, np.array(start))
    print(f"старт = {start}")
    print(f"  a = {w[0]:.4f}, b = {w[1]:.4f}")
    print(f"  f(a, b) = {fw:.4f}")
    print(f"  n = {n}, зійшовся: {converged}")