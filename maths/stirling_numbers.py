"""
Stirling numbers of the second kind: S(n, k) is the number of ways to partition a
set of n labelled elements into exactly k non-empty, unlabelled subsets.

They satisfy S(n, k) = k * S(n - 1, k) + S(n - 1, k - 1): the n-th element either
joins one of the k subsets of a partition of the first n - 1 elements, or forms a
subset of its own.

https://en.wikipedia.org/wiki/Stirling_numbers_of_the_second_kind
"""


def stirling_number_second_kind(n: int, k: int) -> int:
    """
    Return S(n, k), the number of partitions of an n-element set into k subsets.

    >>> stirling_number_second_kind(0, 0)
    1
    >>> stirling_number_second_kind(4, 2)
    7
    >>> stirling_number_second_kind(5, 3)
    25
    >>> stirling_number_second_kind(10, 5)
    42525
    >>> stirling_number_second_kind(6, 6)
    1
    >>> stirling_number_second_kind(6, 1)
    1
    >>> stirling_number_second_kind(3, 0)
    0
    >>> stirling_number_second_kind(3, 5)
    0
    >>> stirling_number_second_kind(30, 10)
    173373343599189364594756
    >>> stirling_number_second_kind(-1, 2)
    Traceback (most recent call last):
        ...
    ValueError: n and k must be non-negative
    >>> stirling_number_second_kind(3, -1)
    Traceback (most recent call last):
        ...
    ValueError: n and k must be non-negative
    """
    if n < 0 or k < 0:
        raise ValueError("n and k must be non-negative")
    if k > n:
        return 0

    # row[j] holds S(i, j) for the current i, updated in place from the right
    row = [1] + [0] * k
    for _ in range(n):
        for subsets in range(k, 0, -1):
            row[subsets] = subsets * row[subsets] + row[subsets - 1]
        row[0] = 0
    return row[k]


def stirling_triangle(rows: int) -> list[list[int]]:
    """
    Return the first ``rows`` rows (n = 0 .. rows - 1) of the triangle of Stirling
    numbers of the second kind, where row n lists S(n, 0) .. S(n, n).

    >>> stirling_triangle(0)
    []
    >>> stirling_triangle(1)
    [[1]]
    >>> stirling_triangle(5)
    [[1], [0, 1], [0, 1, 1], [0, 1, 3, 1], [0, 1, 7, 6, 1]]
    >>> stirling_triangle(-1)
    Traceback (most recent call last):
        ...
    ValueError: rows must be non-negative
    """
    if rows < 0:
        raise ValueError("rows must be non-negative")
    return [
        [stirling_number_second_kind(n, k) for k in range(n + 1)] for n in range(rows)
    ]


if __name__ == "__main__":
    import doctest

    doctest.testmod()
