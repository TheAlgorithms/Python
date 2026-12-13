"""
Find the fewest perfect squares that sum to a natural number, using number theory
instead of dynamic programming.

Three classical theorems settle the answer, which is always 0, 1, 2, 3 or 4:

* Lagrange's four-square theorem: every natural number is a sum of four squares,
  so the answer is at most 4.
  https://en.wikipedia.org/wiki/Lagrange%27s_four-square_theorem
* Legendre's three-square theorem: a number is a sum of three squares unless it
  has the form 4^a * (8b + 7), and only then is the answer 4.
  https://en.wikipedia.org/wiki/Legendre%27s_three-square_theorem
* Fermat's theorem on sums of two squares: the answer is 2 when the number is
  x^2 + y^2. Here this is tested directly by trying every x with 2 * x^2 <= number.
  https://en.wikipedia.org/wiki/Fermat%27s_theorem_on_sums_of_two_squares

The dynamic programming version in
dynamic_programming/minimum_squares_to_represent_a_number.py takes O(n * sqrt(n))
time and O(n) memory. This version takes O(sqrt(n)) integer square roots in the
worst case and O(1) extra memory, and math.isqrt keeps it exact for integers of any
size. It is not fast for every huge input, though: a number above about 10^24 that
is a sum of three squares, but not two, still needs about sqrt(n / 2) loop steps.

This is LeetCode 279, "Perfect Squares": https://leetcode.com/problems/perfect-squares/
"""

from math import isqrt


def is_perfect_square(number: int) -> bool:
    """
    Return True if a non-negative integer is a perfect square, using exact integer
    arithmetic.

    >>> is_perfect_square(0)
    True
    >>> is_perfect_square(49)
    True
    >>> is_perfect_square(50)
    False
    >>> is_perfect_square((2**53 + 1) ** 2)
    True
    >>> is_perfect_square((2**53 + 1) ** 2 + 1)
    False
    """
    root = isqrt(number)
    return root * root == number


def minimum_squares_number_theory(number: int) -> int:
    """
    Return the fewest perfect squares that sum to number.

    Zero is the sum of no squares, so the answer for 0 is 0.

    >>> minimum_squares_number_theory(0)
    0
    >>> minimum_squares_number_theory(1)
    1
    >>> minimum_squares_number_theory(25)
    1
    >>> minimum_squares_number_theory(13)
    2
    >>> minimum_squares_number_theory(37)
    2
    >>> minimum_squares_number_theory(12)
    3
    >>> minimum_squares_number_theory(21)
    3
    >>> minimum_squares_number_theory(7)
    4
    >>> minimum_squares_number_theory(28)
    4

    Large inputs stay exact, because no floating-point square root is used:

    >>> minimum_squares_number_theory((10**20 + 3) ** 2)
    1
    >>> minimum_squares_number_theory(10**30 + 1)
    2
    >>> minimum_squares_number_theory(3 * 4**40)
    3
    >>> minimum_squares_number_theory(10**30 + 7)
    4
    >>> minimum_squares_number_theory(7 * 4**50)
    4

    Invalid input raises an exception:

    >>> minimum_squares_number_theory(-1)
    Traceback (most recent call last):
        ...
    ValueError: the value of input must not be a negative number
    >>> minimum_squares_number_theory(12.34)
    Traceback (most recent call last):
        ...
    TypeError: the value of input must be an integer
    """
    if not isinstance(number, int):
        raise TypeError("the value of input must be an integer")
    if number < 0:
        raise ValueError("the value of input must not be a negative number")
    if number == 0:
        return 0
    if is_perfect_square(number):
        return 1

    # Dividing by 4 does not change the answer. Squares are 0 or 1 modulo 4, so a
    # sum of at most three squares is a multiple of 4 only when every square is
    # even, and halving each root gives a representation of number / 4.
    reduced = number
    while reduced % 4 == 0:
        reduced //= 4

    # Legendre: numbers of the form 4^a * (8b + 7) are the only ones needing 4.
    if reduced % 8 == 7:
        return 4

    # Try x^2 + y^2 with x <= y, so x^2 is at most half of the number.
    for smaller_root in range(1, isqrt(reduced // 2) + 1):
        if is_perfect_square(reduced - smaller_root * smaller_root):
            return 2

    # By Legendre's theorem the number is a sum of three squares.
    return 3


if __name__ == "__main__":
    import doctest

    doctest.testmod()
