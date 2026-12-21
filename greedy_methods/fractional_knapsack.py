from bisect import bisect
from itertools import accumulate


def frac_knapsack(
    vl: list[int],
    wt: list[int],
    w: int,
    n: int,  # noqa: ARG001
) -> float:
    """
    >>> frac_knapsack([60, 100, 120], [10, 20, 30], 50, 3)
    240.0
    >>> frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 10, 4)
    105.0
    >>> frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 8, 4)
    95.0
    >>> frac_knapsack([10, 40, 30, 50], [5, 4, 6], 8, 4)
    60.0
    >>> frac_knapsack([10, 40, 30], [5, 4, 6, 3], 8, 4)
    60.0
    >>> frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 0, 4)
    0
    >>> frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 8, 0)
    95.0
    >>> frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], -8, 4)
    0
    >>> frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 8, -4)
    95.0
    >>> frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 800, 4)
    130
    >>> frac_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 8, 400)
    95.0
    >>> frac_knapsack("ABCD", [5, 4, 6, 3], 8, 400)
    Traceback (most recent call last):
        ...
    TypeError: unsupported operand type(s) for /: 'str' and 'int'
    """

    if w <= 0:
        return 0

    items = sorted(zip(vl, wt), key=lambda item: item[0] / item[1], reverse=True)
    cumulative_weights = list(accumulate((weight for _, weight in items), initial=0))
    full_items = bisect(cumulative_weights, w) - 1
    total = sum(value for value, _ in items[:full_items])
    if full_items == len(items):
        return total

    value, weight = items[full_items]
    remaining = w - cumulative_weights[full_items]
    return total + remaining * value / weight


if __name__ == "__main__":
    import doctest

    doctest.testmod()
