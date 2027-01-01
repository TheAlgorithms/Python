"""
Recaman's sequence is defined by a(0) = 0 and, for n > 0,
a(n) = a(n - 1) - n if that value is positive and has not appeared
before, otherwise a(n) = a(n - 1) + n.

Reference: https://en.wikipedia.org/wiki/Recam%C3%A1n%27s_sequence
"""


def recaman_sequence(count: int) -> list[int]:
    """
    Return the first ``count`` terms of Recaman's sequence.

    >>> recaman_sequence(0)
    []
    >>> recaman_sequence(1)
    [0]
    >>> recaman_sequence(10)
    [0, 1, 3, 6, 2, 7, 13, 20, 12, 21]
    >>> recaman_sequence(15)
    [0, 1, 3, 6, 2, 7, 13, 20, 12, 21, 11, 22, 10, 23, 9]
    >>> recaman_sequence(-1)
    Traceback (most recent call last):
        ...
    ValueError: count must be non-negative
    """
    if count < 0:
        raise ValueError("count must be non-negative")
    if count == 0:
        return []

    sequence = [0]
    seen = {0}
    for n in range(1, count):
        candidate = sequence[-1] - n
        if candidate <= 0 or candidate in seen:
            candidate = sequence[-1] + n
        sequence.append(candidate)
        seen.add(candidate)
    return sequence


if __name__ == "__main__":
    import doctest

    doctest.testmod()
