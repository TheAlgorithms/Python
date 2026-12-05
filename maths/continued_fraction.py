"""
Finding the continued fraction for a rational number using Python.

https://en.wikipedia.org/wiki/Continued_fraction
"""

from fractions import Fraction


def continued_fraction(num: Fraction) -> list[int]:
    """
    Finding the continued fraction for a rational number.

    :param num: Fraction of the number whose continued fraction is to be found.
    :return: The continued fraction represented as a list of integers.

    >>> continued_fraction(Fraction(2))
    [2]
    >>> continued_fraction(Fraction("3.245"))
    [3, 4, 12, 4]
    >>> continued_fraction(Fraction("2.25"))
    [2, 4]
    >>> continued_fraction(1 / Fraction("2.25"))
    [0, 2, 4]
    >>> continued_fraction(Fraction("415/93"))
    [4, 2, 6, 7]
    >>> continued_fraction(Fraction(0))
    [0]
    >>> continued_fraction(Fraction(0.75))
    [0, 1, 3]
    >>> continued_fraction(Fraction("-2.25"))
    [-3, 1, 3]
    >>> continued_fraction(Fraction(2**53 + 3))
    [9007199254740995]
    >>> continued_fraction(Fraction(10**400, 3)) == [10**400 // 3, 3]
    True
    """
    numerator, denominator = num.as_integer_ratio()
    continued_fraction_list: list[int] = []

    while True:
        integer_part = numerator // denominator
        continued_fraction_list.append(integer_part)
        numerator -= integer_part * denominator

        if numerator == 0:
            break

        numerator, denominator = denominator, numerator

    return continued_fraction_list


if __name__ == "__main__":
    import doctest

    doctest.testmod()

    print(
        "Continued Fraction of 0.84375 is: ",
        continued_fraction(Fraction("0.84375")),
    )
