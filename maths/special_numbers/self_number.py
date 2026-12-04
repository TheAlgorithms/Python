"""
== Self Number ==
A self number (also called a Colombian number) is a natural number that cannot
be written as another natural number plus the sum of that number's digits.

For example, 21 is not a self number, because 15 + 1 + 5 = 21.
20 is a self number: no smaller natural number generates it that way.

Reference: https://en.wikipedia.org/wiki/Self_number
"""

_MAX_DECIMAL_DIGIT = 9


def is_self_number(number: int) -> bool:
    """
    Check whether a positive integer is a self number.

    A positive integer ``number`` is a self number when no candidate ``n``
    satisfies ``n + digit_sum(n) == number``. Any generator must lie in
    ``[number - 9 * digits, number)``, because a decimal digit is at most 9.

    :param number: A positive integer.
    :return: True if ``number`` is a self number, False otherwise.

    >>> is_self_number(1)
    True
    >>> is_self_number(3)
    True
    >>> is_self_number(20)
    True
    >>> is_self_number(31)
    True
    >>> is_self_number(108)
    True
    >>> is_self_number(2)
    False
    >>> is_self_number(21)
    False
    >>> is_self_number(100)
    False
    >>> is_self_number(0)
    Traceback (most recent call last):
        ...
    ValueError: Input must be a positive integer
    >>> is_self_number(-5)
    Traceback (most recent call last):
        ...
    ValueError: Input must be a positive integer
    >>> is_self_number(5.5)
    Traceback (most recent call last):
        ...
    TypeError: Input must be an integer
    >>> is_self_number(True)
    Traceback (most recent call last):
        ...
    TypeError: Input must be an integer
    """
    if isinstance(number, bool) or not isinstance(number, int):
        raise TypeError("Input must be an integer")
    if number <= 0:
        raise ValueError("Input must be a positive integer")

    digit_count = len(str(number))
    lower_bound = max(0, number - _MAX_DECIMAL_DIGIT * digit_count)
    for candidate in range(lower_bound, number):
        digit_total = 0
        remaining = candidate
        while remaining:
            digit_total += remaining % 10
            remaining //= 10
        if candidate + digit_total == number:
            return False
    return True


if __name__ == "__main__":
    import doctest

    doctest.testmod()
