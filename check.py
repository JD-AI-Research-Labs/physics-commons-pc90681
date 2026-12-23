"""Exact scalar checks for proof.md. No sampling or large-scale enumeration."""

from fractions import Fraction as Q
from math import factorial


def require(condition):
    if not condition:
        raise ArithmeticError("constant check failed")


def main():
    # The lower estimate in (5) has room for rounding and finite-shell errors.
    residual = Q(999, 1000) * (Q(5, 12) - Q(2, 100))
    require(residual > Q(39, 100))
    require(2 * Q(39, 100) > Q(3, 4))
    print("annulus lower coefficient before rounding =", residual)

    # Central mass and coefficients in (8).
    m = 1024  # the normalized mass ratio increases for larger m
    central = Q(249, 1000)
    require(Q(999, 1000) * Q(m, 2 * m + 1) ** 2 >= central)
    a, b = 130, Q(3, 10)
    require(4 * 8 / central <= a)
    require(Q(16, 225) / central <= b)
    print("recurrence coefficients bounded by", a, "and", b)

    # Explicit bounds log(2)<7/10, 2^(-1/8)>91/100, pi<22/7.
    log_bound, eighth, pi_bound = Q(7, 10), Q(91, 100), Q(22, 7)
    require(sum(log_bound**i / factorial(i) for i in range(5)) > 2)
    require(eighth**8 < Q(1, 2))
    n, start, m_exp, delta = 2**18, 4096, 1024, Q(1, 2**15)
    require(start * delta == Q(1, 8) and n * delta == 8)
    steps = 1 + (start - (m_exp + 3)) // 4
    require(n * b**steps * 2 ** (m_exp + 2) < 1)
    require((eighth - Q(1, 256)) / (delta * log_bound) > 42000)
    require((42000 - 1) * (1 - b) / a > 226)
    require(226 / (2 * pi_bound) > 35)
    print("integral in (7) exceeds 35")

    # Bounds for the smooth factors, the commutation error and the strips.
    require(Q(1, 2) * Q(15, 16) ** 8 > Q(1, 8))
    require(2**8 * (16 * 2**9) ** 6 * 8 <= 2**90)
    require(9 * 2**90 <= 2**94)
    require(3**6 * 2 ** (94 + 90 + 90) <= 2**284)
    require(2 * 2**6 * 2**284 <= 2**300)
    big_m = 2**m_exp
    tiny = Q(1, 2**20)
    require(Q(2**304, big_m) < tiny)
    require(2 * pi_bound / big_m < tiny**2)
    require(4 * (Q(102, 100) + Q(4, 128)) < Q(21, 10)**2)
    require(Q(21, 10) + 12 * tiny < Q(22, 10))

    # Y^2/(D-1) increases from 2 to 9/4 in D for Y=D.
    # It decreases below 2 for Y=D and above 9/4 for Y=9/4.
    ratio = max(d**2 / (d - 1) for d in (Q(199, 100), Q(9, 4)))
    require(ratio == Q(405, 100))
    upper = Q(22, 10)**2 * ratio / 35
    require(upper < Q(57, 100) < Q(3, 4))
    print("upper coefficient before o(1) =", upper, "< 57/100 < 3/4")
    print("checked scalar margins for delta =", delta)


if __name__ == "__main__":
    main()
