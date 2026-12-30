"""
Longest Bitonic Subsequence using Dynamic Programming.

A bitonic subsequence first strictly increases and then strictly decreases.
It may also be entirely increasing or entirely decreasing.

Reference:
https://www.techiedelight.com/longest-bitonic-subsequence/
"""


def longest_bitonic_subsequence(array: list[int]) -> list[int]:
    """
    Return the longest bitonic subsequence of the given array.

    >>> longest_bitonic_subsequence([1, 4, 2, 3, 5, 2, 1])
    [1, 2, 3, 5, 2, 1]
    >>> longest_bitonic_subsequence([1, 2, 3, 4])
    [1, 2, 3, 4]
    >>> longest_bitonic_subsequence([4, 3, 2, 1])
    [4, 3, 2, 1]
    >>> longest_bitonic_subsequence([5, 5, 5])
    [5]
    >>> longest_bitonic_subsequence([])
    []
    >>> longest_bitonic_subsequence([10])
    [10]

    Time complexity: O(n^2)
    Auxiliary space complexity: O(n)
    """
    n = len(array)

    if n <= 1:
        return array.copy()

    increasing_length = [1] * n
    increasing_previous = [-1] * n

    for i in range(n):
        for j in range(i):
            if array[j] < array[i] and increasing_length[j] + 1 > increasing_length[i]:
                increasing_length[i] = increasing_length[j] + 1
                increasing_previous[i] = j

    decreasing_length = [1] * n
    decreasing_next = [-1] * n

    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if array[j] < array[i] and decreasing_length[j] + 1 > decreasing_length[i]:
                decreasing_length[i] = decreasing_length[j] + 1
                decreasing_next[i] = j

    peak = max(
        range(n),
        key=lambda peak_index: (
            increasing_length[peak_index] + decreasing_length[peak_index] - 1
        ),
    )

    increasing_part = []
    current = peak

    while current != -1:
        increasing_part.append(array[current])
        current = increasing_previous[current]

    increasing_part.reverse()

    decreasing_part = []
    current = decreasing_next[peak]

    while current != -1:
        decreasing_part.append(array[current])
        current = decreasing_next[current]

    return increasing_part + decreasing_part


if __name__ == "__main__":
    import doctest

    doctest.testmod()
