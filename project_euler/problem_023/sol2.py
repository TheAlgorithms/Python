"""
Project Euler Problem 23: https://projecteuler.net/problem=23

Non-abundant sums

An abundant number is a positive integer whose proper divisors sum to more
than the number itself. Every integer greater than 28123 can be written as
the sum of two abundant numbers.

Find the sum of all positive integers that cannot be expressed as the sum
of two abundant numbers.

A divisor sieve identifies abundant numbers, which are represented as bits
in an integer. Shifting this bitset by an abundant number marks all sums
involving that number. Combining the shifted bitsets with bitwise OR marks
every possible sum of two abundant numbers.

References:
- https://en.wikipedia.org/wiki/Abundant_number
- https://en.wikipedia.org/wiki/Bit_array
"""


def sum_divisors(limit: int) -> list[int]:
    """
    Return the sum of proper divisors for each integer up to limit.

    >>> sum_divisors(0)
    [0]
    >>> sum_divisors(6)
    [0, 0, 1, 1, 3, 1, 6]
    >>> sum_divisors(12)[12]
    16
    """
    div_sum = [0] * (limit + 1)

    # A proper divisor i can only divide numbers at least twice as large.
    for i in range(1, limit // 2 + 1):
        # Start at 2 * i to avoid counting i as its own divisor.
        for j in range(2 * i, limit + 1, i):
            div_sum[j] += i

    return div_sum


def solution(limit: int = 28123) -> int:
    """
    Return the sum of integers up to limit that are not sums of two
    abundant numbers.

    >>> solution(0)
    0
    >>> solution(23)
    276
    >>> solution(24)
    276
    >>> solution(25)
    301
    """
    div_sum = sum_divisors(limit)

    abundant = []
    bits = 0

    for i in range(1, limit + 1):
        if i < div_sum[i]:
            abundant.append(i)
            # Set bit i to represent the presence of abundant number i.
            bits |= 1 << i

    # Bit n is set if n can be written as the sum of two abundant numbers.
    sum_bits = 0
    for num in abundant:
        # Shifting moves each set bit a to position a + num.
        # OR preserves sums found in earlier iterations.
        sum_bits |= bits << num

    ans = 0
    for i in range(1, limit + 1):
        # Move bit i to the lowest position and test whether it is unset.
        if (sum_bits >> i) & 1 == 0:
            ans += i

    return ans


if __name__ == "__main__":
    print(solution())
