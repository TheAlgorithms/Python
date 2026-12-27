from dataclasses import dataclass
from typing import Protocol


class Comparable(Protocol):
    def __eq__(self, other: object) -> bool: ...
    def __gt__(self, other: Comparable) -> bool: ...


@dataclass
class Person:
    first_name: str


def search[T: Comparable](
    list_data: list[T], key: T, left: int = 0, right: int | None = None
) -> int:
    """
    Iterate through the array to find the index of key using recursion.
    :param list_data: the list to be searched
    :param key: the key to be searched
    :param left: the index of first element
    :param right: the index of last element
    :return: the index of key value if found, -1 otherwise.

    >>> search(list(range(0, 11)), 5)
    5
    >>> search([1, 2, 4, 5, 3], 4)
    2
    >>> search([1, 2, 4, 5, 3], 6)
    -1
    >>> search([5], 5)
    0
    >>> search([], 1)
    -1
    >>> search([Person("Al"), Person("Bob"), Person("Carl")], Person("Bob"))
    1
    >>> search([Person("Al"), Person("Bob"), Person("Carl")], "Bob")
    -1
    """
    if right is None:
        right = len(list_data) - 1
    if left > right:
        return -1
    elif list_data[left] == key:
        return left
    elif list_data[right] == key:
        return right
    else:
        return search(list_data, key, left + 1, right - 1)


if __name__ == "__main__":
    import doctest

    doctest.testmod()
