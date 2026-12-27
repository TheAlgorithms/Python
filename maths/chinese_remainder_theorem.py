"""
Chinese Remainder Theorem:
GCD ( Greatest Common Divisor ) or HCF ( Highest Common Factor )

If GCD(a,b) = 1, then for any remainder ra modulo a and any remainder rb modulo b
there exists integer n, such that n = ra (mod a) and n = rb (mod b).  If n1 and n2 are
two such integers, then n1=n2(mod ab)

When the moduli are not coprime, a solution exists only if the remainders are
congruent modulo GCD(a, b). The solution is then unique modulo LCM(a, b).

Algorithm :

1. Use extended euclid algorithm to find x,y such that a*x + b*y = gcd(a, b)
2. If the remainders differ by a multiple of that gcd, combine them into one
   congruence. Otherwise raise ValueError.
"""

from __future__ import annotations

from math import gcd


# Extended Euclid
def extended_euclid(a: int, b: int) -> tuple[int, int]:
    """
    >>> extended_euclid(10, 6)
    (-1, 2)

    >>> extended_euclid(7, 5)
    (-2, 3)

    """
    if b == 0:
        return (1, 0)
    (x, y) = extended_euclid(b, a % b)
    k = a // b
    return (y, x - k * y)


# Uses ExtendedEuclid to find inverses
def chinese_remainder_theorem(n1: int, r1: int, n2: int, r2: int) -> int:
    """
    Return the smallest non-negative solution of the two congruences.

    >>> chinese_remainder_theorem(5, 1, 7, 3)
    31

    Explanation : 31 is the smallest number such that
                (i)  When we divide it by 5, we get remainder 1
                (ii) When we divide it by 7, we get remainder 3

    The moduli do not have to be coprime when the remainders agree
    modulo their greatest common divisor:
    >>> chinese_remainder_theorem(6, 1, 4, 3)
    7
    >>> chinese_remainder_theorem(4, 1, 6, 3)
    9

    >>> chinese_remainder_theorem(6, 1, 4, 2)
    Traceback (most recent call last):
        ...
    ValueError: no solution exists for moduli 6 and 4 with remainders 1 and 2

    >>> chinese_remainder_theorem(0, 1, 4, 3)
    Traceback (most recent call last):
        ...
    ValueError: moduli must be positive integers
    """
    if n1 <= 0 or n2 <= 0:
        raise ValueError("moduli must be positive integers")

    divisor = gcd(n1, n2)
    if (r2 - r1) % divisor != 0:
        message = (
            f"no solution exists for moduli {n1} and {n2} with remainders {r1} and {r2}"
        )
        raise ValueError(message)

    # coefficient1 is the inverse of n1/divisor modulo n2/divisor.
    coefficient1, _coefficient2 = extended_euclid(n1, n2)
    reduced_modulus = n2 // divisor
    inverse = coefficient1 % reduced_modulus
    step = ((r2 - r1) // divisor) * inverse % reduced_modulus
    modulus = n1 // divisor * n2
    return (r1 + n1 * step) % modulus


# ----------SAME SOLUTION USING InvertModulo instead ExtendedEuclid----------------


# This function find the inverses of a i.e., a^(-1)
def invert_modulo(a: int, n: int) -> int:
    """
    >>> invert_modulo(2, 5)
    3

    >>> invert_modulo(8, 7)
    1

    >>> invert_modulo(6, 4)
    Traceback (most recent call last):
        ...
    ValueError: 6 has no inverse modulo 4
    """
    if n <= 1:
        raise ValueError("modulus must be an integer greater than 1")
    if gcd(a, n) != 1:
        message = f"{a} has no inverse modulo {n}"
        raise ValueError(message)

    coefficient, _other = extended_euclid(a, n)
    return coefficient % n


# Same a above using InvertingModulo
def chinese_remainder_theorem2(n1: int, r1: int, n2: int, r2: int) -> int:
    """
    Solve the coprime case with modular inverses.

    >>> chinese_remainder_theorem2(5, 1, 7, 3)
    31

    >>> chinese_remainder_theorem2(6, 1, 4, 3)
    Traceback (most recent call last):
        ...
    ValueError: 6 has no inverse modulo 4
    """
    inverse_n1, inverse_n2 = invert_modulo(n1, n2), invert_modulo(n2, n1)
    modulus = n1 * n2
    combined = r2 * inverse_n1 * n1 + r1 * inverse_n2 * n2
    return combined % modulus


if __name__ == "__main__":
    from doctest import testmod

    testmod(name="chinese_remainder_theorem", verbose=True)
    testmod(name="chinese_remainder_theorem2", verbose=True)
    testmod(name="invert_modulo", verbose=True)
    testmod(name="extended_euclid", verbose=True)
