"""
Verhoeff algorithm: a check digit scheme based on the dihedral group D5.

Unlike the Luhn algorithm, it detects every single-digit error and every
transposition of two adjacent digits.

https://en.wikipedia.org/wiki/Verhoeff_algorithm
"""

# Multiplication table of the dihedral group D5
MULTIPLICATION_TABLE = (
    (0, 1, 2, 3, 4, 5, 6, 7, 8, 9),
    (1, 2, 3, 4, 0, 6, 7, 8, 9, 5),
    (2, 3, 4, 0, 1, 7, 8, 9, 5, 6),
    (3, 4, 0, 1, 2, 8, 9, 5, 6, 7),
    (4, 0, 1, 2, 3, 9, 5, 6, 7, 8),
    (5, 9, 8, 7, 6, 0, 4, 3, 2, 1),
    (6, 5, 9, 8, 7, 1, 0, 4, 3, 2),
    (7, 6, 5, 9, 8, 2, 1, 0, 4, 3),
    (8, 7, 6, 5, 9, 3, 2, 1, 0, 4),
    (9, 8, 7, 6, 5, 4, 3, 2, 1, 0),
)

# Permutation table: row i is the permutation (1 5 7 6 2 8 3 0 9 4) applied i times
PERMUTATION_TABLE = (
    (0, 1, 2, 3, 4, 5, 6, 7, 8, 9),
    (1, 5, 7, 6, 2, 8, 3, 0, 9, 4),
    (5, 8, 0, 3, 7, 9, 6, 1, 4, 2),
    (8, 9, 1, 6, 0, 4, 3, 5, 2, 7),
    (9, 4, 5, 3, 1, 2, 6, 8, 7, 0),
    (4, 2, 8, 6, 5, 7, 3, 9, 0, 1),
    (2, 7, 9, 3, 8, 0, 6, 4, 1, 5),
    (7, 0, 4, 6, 9, 1, 3, 2, 5, 8),
)

# Inverse of each element of D5 (the row index in which the product is 0)
INVERSE_TABLE = (0, 4, 3, 2, 1, 5, 6, 7, 8, 9)


def _checksum(digits: str) -> int:
    """
    Fold the digits, rightmost first, through the permutation and
    multiplication tables. A result of 0 means the digits are valid.

    >>> _checksum("2363")
    0
    >>> _checksum("2364")
    1
    """
    result = 0
    for position, character in enumerate(reversed(digits)):
        permuted = PERMUTATION_TABLE[position % 8][int(character)]
        result = MULTIPLICATION_TABLE[result][permuted]
    return result


def _validate_digits(number: str) -> None:
    if not number.isascii() or not number.isdigit():
        raise ValueError("number must be a non-empty string of digits 0-9")


def calculate_check_digit(number: str) -> int:
    """
    Calculate the Verhoeff check digit to append to a string of digits.

    >>> calculate_check_digit("236")
    3
    >>> calculate_check_digit("12345")
    1
    >>> calculate_check_digit("142857")
    0
    >>> calculate_check_digit("0")
    4
    >>> calculate_check_digit("")
    Traceback (most recent call last):
        ...
    ValueError: number must be a non-empty string of digits 0-9
    >>> calculate_check_digit("12a4")
    Traceback (most recent call last):
        ...
    ValueError: number must be a non-empty string of digits 0-9
    """
    _validate_digits(number)
    # The check digit takes position 0, so the payload is processed from position 1
    return INVERSE_TABLE[_checksum(number + "0")]


def is_valid(number: str) -> bool:
    """
    Check a string of digits whose last digit is a Verhoeff check digit.

    >>> is_valid("2363")
    True
    >>> is_valid("123451")
    True
    >>> is_valid("2364")
    False
    >>> is_valid("2633")
    False
    >>> is_valid("1")
    False
    >>> is_valid("-2363")
    Traceback (most recent call last):
        ...
    ValueError: number must be a non-empty string of digits 0-9
    """
    _validate_digits(number)
    return _checksum(number) == 0


if __name__ == "__main__":
    import doctest

    doctest.testmod()
