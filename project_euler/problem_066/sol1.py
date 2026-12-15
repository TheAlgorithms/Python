"""
Project Euler Problem 66: https://projecteuler.net/problem=66

Consider quadratic Diophantine equations of the form:

x^2 - D*y^2 = 1

For example, when D=13, the minimal solution in x is 649^2 - 13*180^2 = 1.

It can be assumed that there are no solutions in positive integers when D is
square.

By finding minimal solutions in x for D = {2, 3, 5, 6, 7}, we obtain the
following:

3^2 - 2*2^2 = 1
2^2 - 3*1^2 = 1
9^2 - 5*4^2 = 1
5^2 - 6*2^2 = 1
8^2 - 7*3^2 = 1

Hence, by considering minimal solutions in x for D <= 7, the largest x is
obtained when D=5.

Find the value of D <= 1000 in minimal solutions of x for which the largest
value of x is obtained.

Brute force is impractical, but rearranging the equation gives
x/y ~ sqrt(D), so the minimal solution comes from a convergent of the
continued fraction of sqrt(D). Using the continued fractions from problems 64
and 65, the numerator of the right convergent is the minimal x of D.

References:
- https://en.wikipedia.org/wiki/Pell%27s_equation
"""

from math import isqrt


def get_period(num: int) -> tuple[int, list[int]]:
    """
    Return the integer square root of a non-square integer n and the repeating
    block of the continued fraction of sqrt(n).

    >>> get_period(2)
    (1, [2])
    >>> get_period(3)
    (1, [1, 2])
    >>> get_period(7)
    (2, [1, 1, 1, 4])
    """
    numerator = 0
    denominator = 1
    iroot = isqrt(num)
    a = iroot
    block: list[int] = []
    while a != 2 * iroot:
        numerator = denominator * a - numerator
        denominator = (num - numerator**2) // denominator
        a = (iroot + numerator) // denominator
        block.append(a)
    return iroot, block


def minimal_x(num: int) -> int:
    """
    Return the minimal x of x^2 - n*y^2 = 1 for a non-square integer n.

    >>> minimal_x(2)
    3
    >>> minimal_x(3)
    2
    >>> minimal_x(5)
    9
    >>> minimal_x(6)
    5
    >>> minimal_x(7)
    8
    >>> minimal_x(13)
    649
    """
    iroot, block = get_period(num)
    numerator_prev, numerator_curr = 1, iroot

    # With an odd period the solution sits at the end of the second period
    if len(block) % 2 == 1:
        block = block * 2

    for a in block[:-1]:
        next_numerator = a * numerator_curr + numerator_prev
        numerator_prev, numerator_curr = numerator_curr, next_numerator

    return numerator_curr


def solution(limit: int = 1000) -> int:
    """
    Return the value of D <= limit, D not a perfect square, for which the
    minimal solution in x of x^2 - D*y^2 = 1 is the largest.

    >>> solution(7)
    5
    >>> solution(10)
    10
    >>> solution(15)
    13
    """
    non_squares = [d for d in range(2, limit + 1) if isqrt(d) ** 2 != d]
    return max(non_squares, key=minimal_x)


if __name__ == "__main__":
    print(f"{solution() = }")
