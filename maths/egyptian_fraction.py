"""
Represent a proper fraction as an Egyptian fraction: a sum of distinct
unit fractions (fractions with numerator 1), using the greedy algorithm
of Fibonacci/Sylvester. At each step the largest unit fraction not
exceeding the remaining value is taken, which always terminates for
positive rational numbers.

https://en.wikipedia.org/wiki/Egyptian_fraction
https://en.wikipedia.org/wiki/Greedy_algorithm_for_Egyptian_fractions
"""

from math import gcd


def egyptian_fraction(numerator: int, denominator: int) -> list[int]:
    """
    Return the denominators of the unit fractions that sum to
    ``numerator / denominator``.

    >>> egyptian_fraction(2, 3)
    [2, 6]
    >>> egyptian_fraction(3, 4)
    [2, 4]
    >>> egyptian_fraction(4, 5)
    [2, 4, 20]
    >>> egyptian_fraction(6, 7)
    [2, 3, 42]
    >>> egyptian_fraction(1, 1)
    [1]
    >>> egyptian_fraction(0, 5)
    []
    >>> egyptian_fraction(5, 2)
    Traceback (most recent call last):
    ...
    ValueError: numerator must not exceed denominator
    >>> egyptian_fraction(1, 0)
    Traceback (most recent call last):
    ...
    ValueError: denominator must be positive
    """
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    if numerator < 0:
        raise ValueError("numerator must not be negative")
    if numerator > denominator:
        raise ValueError("numerator must not exceed denominator")

    denominators: list[int] = []
    while numerator:
        # Smallest unit fraction denominator that does not overshoot:
        # ceil(denominator / numerator), computed with integers only.
        unit_denominator = -(-denominator // numerator)
        denominators.append(unit_denominator)
        # Subtract 1 / unit_denominator and reduce the remainder.
        numerator = numerator * unit_denominator - denominator
        denominator *= unit_denominator
        common = gcd(numerator, denominator)
        numerator //= common
        denominator //= common
    return denominators


if __name__ == "__main__":
    import doctest

    doctest.testmod()
