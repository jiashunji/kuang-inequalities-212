"""第 139 题。用有理数运算从 B 的定义展开 H，复算 A、C 的系数。"""

from fractions import Fraction
from math import comb, factorial


def product_coefficients(i, j):
    """P(4z³,i) P(4z³−2,j−i) 按 z³ 的升幂排列的系数。"""
    p = [1]
    for k in (*range(i), *range(1, j - i + 1)):
        q = [0] * (len(p) + 1)
        for r, v in enumerate(p):
            q[r] -= 2 * k * v
            q[r + 1] += 4 * v
        p = q
    return p


def coefficients():
    # H(z) = 113400 z^10 (B(4z³,z^(-2)) − 1)
    h = [0] * 13
    h[10] = -113400
    for j in range(5):
        for i in range(j + 1):
            den = factorial(2 * i) * factorial(2 * j - 2 * i + 1) * (2 * j + 2)
            for r, v in enumerate(product_coefficients(i, j)):
                h[8 - 2 * j + 3 * r] += Fraction(113400 * v, den)

    # A(w) = H(2+w)，C(w) = (1+w)^12 A(−w/(1+w))
    a = [sum(comb(k, j) * 2 ** (k - j) * h[k] for k in range(j, 13))
         for j in range(13)]
    c = [sum((-1) ** k * comb(12 - k, j - k) * a[k] for k in range(j + 1))
         for j in range(13)]
    assert sum(h) == c[-1] == 29925
    assert all(v > 0 and v.denominator == 1 for v in a + c)
    return a, c


if __name__ == "__main__":
    a, c = coefficients()
    print("| j | A_j | C_j |")
    print("|---:|---:|---:|")
    for j in range(13):
        print(f"| {j} | {a[j]} | {c[j]} |")
