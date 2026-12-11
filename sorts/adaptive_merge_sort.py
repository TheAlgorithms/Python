"""
Adaptive merge sort.

A top-down merge sort with two optimisations:
- the input and an auxiliary copy swap roles at each level of recursion,
  which avoids copying into the auxiliary list before every merge
- if the two sorted halves are already in order (the last item of the left half
  is not greater than the first item of the right half), the merge step is
  skipped, which makes sorted or nearly sorted input faster

For doctests, run the following command:
python -m doctest -v adaptive_merge_sort.py
or
python3 -m doctest -v adaptive_merge_sort.py
"""

from typing import Protocol


class Comparable(Protocol):
    def __lt__(self, other: object, /) -> bool: ...


def adaptive_merge_sort[T: Comparable](sequence: list[T]) -> list[T]:
    """
    Sort a list in ascending order using adaptive merge sort.

    The list is sorted in place and also returned. The sort is stable.

    :param sequence: A list of mutually comparable items.
    :return: The same list, sorted in ascending order.

    Time Complexity: O(n log n); skipping merges makes sorted or nearly sorted
    input faster in practice
    Space Complexity: O(n) for the auxiliary list

    Examples:
    >>> adaptive_merge_sort([12, 11, 13, 5, 6, 7])
    [5, 6, 7, 11, 12, 13]

    >>> adaptive_merge_sort([])
    []

    >>> adaptive_merge_sort([42])
    [42]

    >>> adaptive_merge_sort([3, -1, 0, -1, 3])
    [-1, -1, 0, 3, 3]

    >>> adaptive_merge_sort([1, 2, 3, 4, 5])
    [1, 2, 3, 4, 5]

    >>> adaptive_merge_sort([5, 4, 3, 2, 1])
    [1, 2, 3, 4, 5]

    >>> adaptive_merge_sort([2.5, -0.5, 1.0])
    [-0.5, 1.0, 2.5]

    >>> adaptive_merge_sort(["banana", "apple", "cherry"])
    ['apple', 'banana', 'cherry']

    The input list itself is sorted, not a copy:

    >>> data = [3, 1, 2]
    >>> adaptive_merge_sort(data) is data
    True
    >>> data
    [1, 2, 3]
    """
    if len(sequence) < 2:
        return sequence

    aux = sequence[:]
    adaptive_merge_sort_helper(sequence, aux, 0, len(sequence) - 1)
    return sequence


def adaptive_merge_sort_helper[T: Comparable](
    array: list[T], aux: list[T], low: int, high: int
) -> None:
    """
    Recursively sort ``array[low:high + 1]`` in place.

    Both lists must hold the same items in the range ``low..high``. The two
    halves are sorted with the roles of ``array`` and ``aux`` swapped, and then
    merged, unless they are already in order.

    :param array: The list to sort in the given range.
    :param aux: An auxiliary list with the same contents in the given range.
    :param low: Index of the first item of the range.
    :param high: Index of the last item of the range.

    Examples:
    >>> array = [4, 3, 2, 1]
    >>> adaptive_merge_sort_helper(array, array[:], 0, 3)
    >>> array
    [1, 2, 3, 4]

    Only the given range is sorted:

    >>> array = [9, 3, 2, 1, 0]
    >>> adaptive_merge_sort_helper(array, array[:], 1, 3)
    >>> array
    [9, 1, 2, 3, 0]

    A range of one item is left as it is:

    >>> array = [2, 1]
    >>> adaptive_merge_sort_helper(array, array[:], 0, 0)
    >>> array
    [2, 1]
    """
    if high <= low:
        return

    mid = (low + high) // 2

    adaptive_merge_sort_helper(aux, array, low, mid)
    adaptive_merge_sort_helper(aux, array, mid + 1, high)

    if not array[mid + 1] < array[mid]:
        array[low : high + 1] = aux[low : high + 1]
        return

    merge(array, aux, low, mid, high)


def merge[T: Comparable](
    array: list[T], aux: list[T], low: int, mid: int, high: int
) -> None:
    """
    Merge the sorted runs ``array[low:mid + 1]`` and ``array[mid + 1:high + 1]``.

    The merged result is written into ``aux`` and then copied back into
    ``array``. When two items are equal, the one from the left run comes first,
    which keeps the sort stable.

    :param array: The list holding the two sorted runs.
    :param aux: A list of the same length, used as the merge buffer.
    :param low: Index of the first item of the left run.
    :param mid: Index of the last item of the left run.
    :param high: Index of the last item of the right run.

    Examples:
    >>> array = [1, 4, 7, 2, 3, 9]
    >>> aux = [0] * len(array)
    >>> merge(array, aux, 0, 2, 5)
    >>> array
    [1, 2, 3, 4, 7, 9]

    Runs of different lengths:

    >>> array = [5, 1, 2, 3]
    >>> merge(array, [0] * 4, 0, 0, 3)
    >>> array
    [1, 2, 3, 5]

    Items that compare equal keep their left-before-right order (stability):

    >>> class Item:
    ...     def __init__(self, key: int, name: str) -> None:
    ...         self.key, self.name = key, name
    ...     def __lt__(self, other: "Item") -> bool:
    ...         return self.key < other.key
    ...     def __repr__(self) -> str:
    ...         return self.name
    >>> array = [Item(1, "first"), Item(1, "second")]
    >>> merge(array, array[:], 0, 0, 1)
    >>> array
    [first, second]
    """
    i, j = low, mid + 1

    for k in range(low, high + 1):
        if i > mid or j > high:
            if i > mid:
                aux[k] = array[j]
                j += 1
            else:
                aux[k] = array[i]
                i += 1
        elif not array[j] < array[i]:
            aux[k] = array[i]
            i += 1
        else:
            aux[k] = array[j]
            j += 1

    for k in range(low, high + 1):
        array[k] = aux[k]


if __name__ == "__main__":
    import doctest

    doctest.testmod()
