"""
Project Euler Problem 21: Amicable Numbers
https://projecteuler.net/problem=21

Let d(n) be defined as the sum of proper divisors of n (numbers less than n
which divide evenly into n).
If d(a) = b and d(b) = a, where a ≠ b, then a and b are an amicable pair and
each of a and b are called amicable numbers.

For example, the proper divisors of 220 are 1, 2, 4, 5, 10, 11, 20, 22, 44, 55
and 110; therefore d(220) = 284. The proper divisors of 284 are 1, 2, 4, 71 and
142; so d(284) = 220.

Evaluate the sum of all the amicable numbers under 10000.

This solution tracks previously discovered amicable partners in a set to
avoid processing and counting the same pair twice.
"""

from math import isqrt


def divisor_sum(number: int) -> int:
    """Return the sum of the proper divisors of a positive integer.

    >>> divisor_sum(1)
    0
    >>> divisor_sum(13)
    1
    >>> divisor_sum(16)
    15
    >>> divisor_sum(220)
    284
    >>> divisor_sum(284)
    220
    >>> divisor_sum(0)
    Traceback (most recent call last):
        ...
    ValueError: number must be positive
    """
    if number < 1:
        raise ValueError("number must be positive")
    if number == 1:
        return 0

    total = 0
    for divisor in range(1, isqrt(number) + 1):
        if number % divisor == 0:
            total += divisor
            if divisor != 1 and divisor * divisor != number:
                total += number // divisor
    return total


def solution(limit: int = 10000) -> int:
    """Return the sum of all amicable numbers strictly below limit.

    >>> solution(100)
    0
    >>> solution(250)
    220
    >>> solution(284)
    220
    >>> solution(285)
    504
    >>> solution(5000)
    8442
    >>> solution(-1)
    Traceback (most recent call last):
        ...
    ValueError: limit must be non-negative
    """
    if limit < 0:
        raise ValueError("limit must be non-negative")

    total = 0
    visited: set[int] = set()

    for number in range(2, limit):
        if number not in visited:
            partner = divisor_sum(number)
            if number != partner and divisor_sum(partner) == number:
                total += number
                if partner < limit:
                    total += partner
                    visited.add(partner)

    return total


if __name__ == "__main__":
    print(solution())
