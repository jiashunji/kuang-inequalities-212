"""第 139 题。以整数算术验证递推单调性证明中 4 ≤ n < 4096 的偶数情形。"""

from math import prod, factorial, isqrt


def cbrt(k):
    lo, hi = 0, k + 1
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m**3 <= k:
            lo = m
        else:
            hi = m
    return lo


F = factorial


def P(n, i):
    return prod(n - 2 * k for k in range(i))


def bound(n):
    u = cbrt((16 * 10**18) // (n * n))
    assert u**3 * n * n <= 16 * 10**18
    return sum(
        P(n, i)
        * P(n - 2, j - i)
        * u ** (j + 1)
        * (F(10) // (F(2 * i) * F(2 * j - 2 * i + 1) * (2 * j + 2)))
        * 10 ** (6 * (4 - j))
        for j in range(5)
        for i in range(j + 1)
    )


minimum, n = min((bound(n), n) for n in range(4, 4096, 2))
assert minimum > F(10) * 10**30
print(minimum, F(10) * 10**30, n)
