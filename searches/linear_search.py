"""
Pure Python implementations of iterative and recursive linear search.

Linear search finds a target by comparing it with elements in a list.
The list does not need to be sorted.

To run doctests from the repository root:

python3 -m doctest -v searches/linear_search.py

To test the iterative implementation manually:

python3 searches/linear_search.py
"""


def linear_search(sequence: list, target: int) -> int:
    """
    Search a list sequentially for a target value.

    :param sequence: A list of comparable items; sorting is not required.
    :param target: The value to search for.
    :return: The first matching index, or -1 if the target is not found.

    Worst-case time complexity: O(n).
    Auxiliary space complexity: O(1).

    Examples:
    >>> linear_search([0, 5, 7, 10, 15], 0)
    0
    >>> linear_search([0, 5, 7, 10, 15], 15)
    4
    >>> linear_search([0, 5, 7, 10, 15], 5)
    1
    >>> linear_search([0, 5, 7, 10, 15], 6)
    -1
    """
    for index, item in enumerate(sequence):
        if item == target:
            return index
    return -1


def rec_linear_search(sequence: list, low: int, high: int, target: int) -> int:
    """
    Search a list recursively by checking both ends of the search range.

    :param sequence: A list of comparable items; sorting is not required.
    :param low: The inclusive lower index of the search range.
    :param high: The inclusive upper index of the search range.
    :param target: The value to search for.
    :return: A matching index, or -1 if the range is exhausted
        with valid bounds.
    :raises ValueError: If either index is outside the list boundaries,
        including during recursive calls.

    Unlike iterative linear search, this implementation does not
    necessarily return the first matching index.

    Worst-case time complexity: O(n).
    Worst-case auxiliary space complexity: O(n) due to recursion.

    Examples:
    >>> rec_linear_search([0, 30, 500, 100, 700], 0, 4, 0)
    0
    >>> rec_linear_search([0, 30, 500, 100, 700], 0, 4, 700)
    4
    >>> rec_linear_search([0, 30, 500, 100, 700], 0, 4, 30)
    1
    >>> rec_linear_search([0, 30, 500, 100, 700], 0, 4, -6)
    -1
    """
    if not (0 <= high < len(sequence) and 0 <= low < len(sequence)):
        raise ValueError("Invalid upper or lower bound!")
    if high < low:
        return -1
    if sequence[low] == target:
        return low
    if sequence[high] == target:
        return high
    return rec_linear_search(sequence, low + 1, high - 1, target)


if __name__ == "__main__":
    user_input = input("Enter numbers separated by comma:\n").strip()
    sequence = [int(item.strip()) for item in user_input.split(",")]

    target = int(input("Enter a single number to be found in the list:\n").strip())
    result = linear_search(sequence, target)
    if result != -1:
        print(f"linear_search({sequence}, {target}) = {result}")
    else:
        print(f"{target} was not found in {sequence}")
