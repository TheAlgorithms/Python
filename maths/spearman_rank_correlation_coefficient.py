from collections.abc import Sequence
from math import sqrt


def assign_ranks(data: Sequence[float]) -> list[float]:
    """
    Assigns ranks to elements in the array.

    :param data: List of floats.
    :return: List of floats representing the ranks.

    Example:
    >>> assign_ranks([3.2, 1.5, 4.0, 2.7, 5.1])
    [3.0, 1.0, 4.0, 2.0, 5.0]

    >>> assign_ranks([10.5, 8.1, 12.4, 9.3, 11.0])
    [3.0, 1.0, 5.0, 2.0, 4.0]

    >>> assign_ranks([1, 1, 1, 1])
    [2.5, 2.5, 2.5, 2.5]
    """
    n = len(data)
    ranked_data = sorted((value, index) for index, value in enumerate(data))
    ranks = [0.0] * n

    i = 0
    while i < n:
        j = i
        while j < n - 1 and ranked_data[j + 1][0] == ranked_data[i][0]:
            j += 1
        avg_rank = (i + j) / 2.0 + 1  # average rank of positions i to j
        for k in range(i, j + 1):
            ranks[ranked_data[k][1]] = avg_rank
        i = j + 1
    return ranks


def calculate_spearman_rank_correlation(
    variable_1: Sequence[float], variable_2: Sequence[float]
) -> float:
    """
    Calculates Spearman's rank correlation coefficient.

    :param variable_1: List of floats representing the first variable.
    :param variable_2: List of floats representing the second variable.
    :return: Spearman's rank correlation coefficient rounded to one decimal place.
    :raises ValueError: If the inputs have different lengths, contain fewer than
                        two pairs, or either input is constant.

    Example Usage:

    >>> x = [1, 2, 3, 4, 5]
    >>> y = [5, 4, 3, 2, 1]
    >>> calculate_spearman_rank_correlation(x, y)
    -1.0

    >>> x = [1, 2, 3, 4, 5]
    >>> y = [2, 4, 6, 8, 10]
    >>> calculate_spearman_rank_correlation(x, y)
    1.0

    >>> x = [1, 2, 3, 4, 5]
    >>> y = [5, 1, 2, 9, 5]
    >>> calculate_spearman_rank_correlation(x, y)
    0.4

    >>> x = [5]
    >>> y = [9]
    >>> calculate_spearman_rank_correlation(x, y)
    Traceback (most recent call last):
        ...
    ValueError: Need at least 2 data points to calculate correlation
    """
    n = len(variable_1)

    if n != len(variable_2):
        raise ValueError("Both variables must have the same length")
    if n < 2:
        raise ValueError("Need at least 2 data points to calculate correlation")

    # Spearman's rho is the Pearson correlation of the ranks. Averaging tied
    # ranks preserves the mean rank but changes the sum of squared deviations.
    mean_rank = (n + 1) / 2
    centered_1 = [rank - mean_rank for rank in assign_ranks(variable_1)]
    centered_2 = [rank - mean_rank for rank in assign_ranks(variable_2)]

    sum_squares_1 = sum(rank**2 for rank in centered_1)
    sum_squares_2 = sum(rank**2 for rank in centered_2)
    if not sum_squares_1 or not sum_squares_2:
        raise ValueError("Rank correlation is undefined for a constant variable")

    cross_product = sum(x * y for x, y in zip(centered_1, centered_2, strict=True))
    return round(cross_product / sqrt(sum_squares_1 * sum_squares_2), 1)


if __name__ == "__main__":
    import doctest

    doctest.testmod()

    # Example usage:
    print(
        f"{calculate_spearman_rank_correlation([1, 2, 3, 4, 5], [2, 4, 6, 8, 10]) = }"
    )

    print(f"{calculate_spearman_rank_correlation([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]) = }")

    print(f"{calculate_spearman_rank_correlation([1, 2, 3, 4, 5], [5, 1, 2, 9, 5]) = }")

    print(
        f"{calculate_spearman_rank_correlation([5], [9]) = }"
    )  # This will raise a ValueError
