"""第 54、57、65 题。整数枚举、根式的有理数界与多项式系数检验。"""

from collections import defaultdict
from decimal import Decimal
from itertools import product
from math import comb, isqrt

from sympy import Matrix, Poly, diag, symbols, together


def problem_54():
    """求 0 < max(|a|,|b|,|c|) < 10^6 时 |a+b√2+c√3| 的最小值。"""
    limit = 10**6
    T = Matrix(
        [[1395127, -978042, -6909], [-1299076, 361122, 455167], [-1356729, -199723, 946381]]
    )
    assert abs(T.det()) == 1
    S = 10**18
    # 对候选值 < 10^(-12)，映射后的首坐标绝对值小于
    # S * 10^(-12) + |b| + |c| < 10^7。
    transform = Matrix([[S, 0, 0], [isqrt(2 * S * S), 1, 0], [isqrt(3 * S * S), 0, 1]])
    # 行向量系数 h 对应 (a,b,c) = hT。用右乘逆矩阵限制 h。
    inverse = (T * transform).inv()
    ranges = (6, 11, 6)
    bounds = Matrix([[10**7, limit, limit]]) * inverse.applyfunc(abs)
    assert all(u < v for u, v in zip(bounds, ranges))

    # 两个根号都取向下整除的有理下界，分母为 Q。
    # 绝对值作用后，依然有不超过 (|b|+|c|)/Q 的误差。
    Q = 10**30
    R2, R3 = isqrt(2 * Q * Q), isqrt(3 * Q * Q)
    candidates = []
    for h in product(*(range(-r, r + 1) for r in ranges)):
        a, b, c = map(int, Matrix([h]) * T)
        if not 0 < max(abs(a), abs(b), abs(c)) < limit:
            continue
        if (a, b, c) < (0, 0, 0):
            continue  # 取正负向量中的一个代表
        center = abs(Q * a + R2 * b + R3 * c)
        error = abs(b) + abs(c)
        candidates.append((center - error, center + error, (a, b, c)))

    candidates.sort()
    lower, upper, answer = candidates[0]
    assert answer == (96051, -616920, 448258)
    assert 0 < lower <= upper < Q // 10**12
    assert upper < candidates[1][0]
    print("54", answer, "[", Decimal(lower) / Q, ",", Decimal(upper) / Q, "]")


def problem_57(n):
    """代 a_i=1/(2+x_i)，令 0<=x_1<=...<=x_n。求通分后右减左的分子。"""

    def binomial(m, j):
        return comb(m, j) if 0 <= j <= m else 0

    def B(j):  # (2+x)^n 的第 j 项系数
        return binomial(n, j) * 2 ** max(0, n - j)

    def A(j):  # (1+x)(2+x)^n 的第 j 项系数
        return B(j) + B(j - 1)

    poly = {}
    for powers in product(range(n + 2), repeat=n):
        coefficient = 0
        for i, v in enumerate(powers):
            right, left = int(v <= 1), binomial(n, v)
            for j, z in enumerate(powers):
                if i != j:
                    right *= A(z)
                    left *= B(z)
            coefficient += right - left
        if coefficient:
            poly[powers] = coefficient

    # 从后往前代 x_i = y_i + x_(i-1)，最后令 x_1 = y_1。
    for i in reversed(range(1, n)):
        updated = defaultdict(int)
        for powers, coefficient in poly.items():
            for j in range(powers[i] + 1):
                pair = (powers[i - 1] + j, powers[i] - j)
                e = powers[: i - 1] + pair + powers[i + 1 :]
                updated[e] += coefficient * comb(powers[i], j)
        poly = {e: s for e, s in updated.items() if s}

    assert len(poly) == {4: 3386, 5: 89280}[n]
    assert min(poly.values()) == 1
    print("57  n =", n, "非零项数", len(poly), "最小系数", min(poly.values()))


def problem_65():
    """任意三角形用三条正切线段 x<=y<=z 表示，四个式子均对称。"""
    u, v, w = symbols("u v w")
    x, y, z = u, u + v, u + v + w
    a, b, c = x + y, y + z, z + x
    M = 1 - 8 * x * y * z / (a * b * c)
    A = (a - b) ** 2 / c**2 + (b - c) ** 2 / a**2 + (c - a) ** 2 / b**2
    B = (a - b) ** 2 / (a + b) ** 2 + (b - c) ** 2 / (b + c) ** 2 + (c - a) ** 2 / (c + a) ** 2
    D = (a * b * c) ** 2
    E = a * b * c * ((a + b) * (b + c) * (c + a)) ** 2
    for label, expr, factor in [
        ("A-2M", A - 2 * M, D),
        ("3M-A", 3 * M - A, D),
        ("9B-2M", 9 * B - 2 * M, E),
        ("2M-B", 2 * M - B, E),
    ]:
        poly = Poly(together(expr * factor).cancel(), u, v, w)
        assert min(poly.coeffs()) > 0
        print("65 ", label, "非零项数", len(poly.terms()), "最小系数", min(poly.coeffs()))


if __name__ == "__main__":
    problem_54()
    problem_57(4)
    problem_57(5)
    problem_65()
