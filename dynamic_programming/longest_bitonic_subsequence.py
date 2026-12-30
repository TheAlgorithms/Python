"""
Author  : hhxpoint

This is a pure Python implementation of Dynamic Programming solution to the longest
bitonic subsequence of a given sequence.

The problem is:
    Given an array, find the longest subsequence in which the elements first
    increase and then decrease. A bitonic subsequence is a sequence that is first
    strictly increasing and then strictly decreasing. The increasing part or the
    decreasing part may be empty, so a purely increasing or purely decreasing
    subsequence is also bitonic.

Example:
    ``[1, 11, 2, 10, 4, 5, 2, 1]`` as input will return
    ``6`` as output (one such subsequence is ``[1, 2, 10, 5, 2, 1]``)

Complexity:
    Time complexity: O(n^2)
    Space complexity: O(n)
"""

from __future__ import annotations


def longest_bitonic_subsequence(array: list[int]) -> int:
    """
    Find the length of the longest bitonic subsequence of the given array.

    A bitonic subsequence is a sequence that first strictly increases and then
    strictly decreases. Either the increasing or the decreasing part may be empty,
    which means a strictly increasing or a strictly decreasing sequence is also
    considered bitonic.

    >>> longest_bitonic_subsequence([1, 11, 2, 10, 4, 5, 2, 1])
    6
    >>> longest_bitonic_subsequence([1, 2, 3, 4, 5])
    5
    >>> longest_bitonic_subsequence([5, 4, 3, 2, 1])
    5
    >>> longest_bitonic_subsequence([1, 1, 1])
    1
    >>> longest_bitonic_subsequence([7])
    1
    >>> longest_bitonic_subsequence([])
    0
    >>> longest_bitonic_subsequence([12, 3, 10, 7, 9, 6, 2, 1])
    6
    >>> longest_bitonic_subsequence([0, 8, 4, 12, 2, 10, 6, 14, 1, 9, 5, 13, 3, 11, 7, 15])
    7
    >>> longest_bitonic_subsequence("not a list")
    Traceback (most recent call last):
        ...
    TypeError: The input must be a list of integers.
    """
    if not isinstance(array, list):
        raise TypeError("The input must be a list of integers.")

    n = len(array)
    if n == 0:
        return 0

    # increasing[i] holds the length of the longest strictly increasing
    # subsequence of array[0..i] that ends at index i.
    increasing = [1] * n
    for i in range(n):
        for j in range(i):
            if array[i] > array[j] and increasing[i] < increasing[j] + 1:
                increasing[i] = increasing[j] + 1

    # decreasing[i] holds the length of the longest strictly decreasing
    # subsequence of array[i..n-1] that starts at index i.
    decreasing = [1] * n
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if array[i] > array[j] and decreasing[i] < decreasing[j] + 1:
                decreasing[i] = decreasing[j] + 1

    # Index i is the peak of the bitonic subsequence, so it is counted twice
    # (once at the end of the increasing part and once at the start of the
    # decreasing part) and must be subtracted once.
    return max(increasing[i] + decreasing[i] - 1 for i in range(n))


if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=True)
