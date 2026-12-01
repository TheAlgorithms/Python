"""
Leftist heap: a mergeable min-heap stored as a binary tree.

Every node keeps its "rank" (the length of the shortest path down to a missing
child) and the tree maintains the leftist property: the rank of the left child is
never smaller than the rank of the right child. The right spine is therefore
at most log2(n + 1) nodes long, and merging two heaps only walks right spines,
so merge, insert and pop all run in O(log n).

https://en.wikipedia.org/wiki/Leftist_tree
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from typing import Protocol, Self


class Comparable(Protocol):
    def __lt__(self, other: Self, /) -> bool: ...


class LeftistNode[T: Comparable]:
    def __init__(self, value: T) -> None:
        self.value = value
        self.rank = 1
        self.left: LeftistNode[T] | None = None
        self.right: LeftistNode[T] | None = None


def _rank[T: Comparable](node: LeftistNode[T] | None) -> int:
    return 0 if node is None else node.rank


def _merge_nodes[T: Comparable](
    first: LeftistNode[T] | None, second: LeftistNode[T] | None
) -> LeftistNode[T] | None:
    """
    Merge two leftist trees and return the root of the result.

    >>> _merge_nodes(None, None) is None
    True
    >>> node = LeftistNode(3)
    >>> _merge_nodes(node, None) is node
    True
    >>> _merge_nodes(None, node) is node
    True
    >>> merged = _merge_nodes(LeftistNode(5), LeftistNode(2))
    >>> merged.value, merged.left.value
    (2, 5)
    """
    if first is None:
        return second
    if second is None:
        return first
    if second.value < first.value:
        first, second = second, first
    first.right = _merge_nodes(first.right, second)
    if _rank(first.left) < _rank(first.right):
        first.left, first.right = first.right, first.left
    first.rank = _rank(first.right) + 1
    return first


class LeftistHeap[T: Comparable]:
    """
    Min-heap supporting O(log n) insert, pop and merge.

    >>> heap = LeftistHeap([5, 3, 8, 1, 9, 2])
    >>> len(heap)
    6
    >>> heap.peek()
    1
    >>> [heap.pop() for _ in range(len(heap))]
    [1, 2, 3, 5, 8, 9]
    >>> bool(heap)
    False
    >>> heap.pop()
    Traceback (most recent call last):
        ...
    IndexError: pop from an empty heap
    >>> heap.peek()
    Traceback (most recent call last):
        ...
    IndexError: peek from an empty heap

    >>> first = LeftistHeap([4, 10, 6])
    >>> second = LeftistHeap([7, 1, 5])
    >>> first.merge(second)
    >>> list(first)
    [1, 4, 5, 6, 7, 10]
    >>> len(second)
    0
    >>> list(LeftistHeap(["pear", "apple", "fig"]))
    ['apple', 'fig', 'pear']
    >>> list(LeftistHeap([2, 2, 1, 1]))
    [1, 1, 2, 2]
    """

    def __init__(self, items: Iterable[T] = ()) -> None:
        self._root: LeftistNode[T] | None = None
        self._size = 0
        for item in items:
            self.insert(item)

    def __len__(self) -> int:
        """
        >>> len(LeftistHeap([1, 2]))
        2
        """
        return self._size

    def __iter__(self) -> Iterator[T]:
        """Yield the values in ascending order without modifying the heap."""
        copy = LeftistHeap[T]()
        copy._root = self._copy_tree(self._root)
        copy._size = self._size
        while copy:
            yield copy.pop()

    @staticmethod
    def _copy_tree(node: LeftistNode[T] | None) -> LeftistNode[T] | None:
        """
        >>> LeftistHeap._copy_tree(None) is None
        True
        """
        if node is None:
            return None
        clone = LeftistNode(node.value)
        clone.rank = node.rank
        clone.left = LeftistHeap._copy_tree(node.left)
        clone.right = LeftistHeap._copy_tree(node.right)
        return clone

    def insert(self, value: T) -> None:
        """
        >>> heap = LeftistHeap[int]()
        >>> heap.insert(4)
        >>> heap.insert(2)
        >>> heap.peek()
        2
        """
        self._root = _merge_nodes(self._root, LeftistNode(value))
        self._size += 1

    def peek(self) -> T:
        """
        >>> LeftistHeap([7, 3]).peek()
        3
        """
        if self._root is None:
            raise IndexError("peek from an empty heap")
        return self._root.value

    def pop(self) -> T:
        """
        >>> heap = LeftistHeap([7, 3])
        >>> heap.pop(), heap.pop()
        (3, 7)
        """
        if self._root is None:
            raise IndexError("pop from an empty heap")
        smallest = self._root.value
        self._root = _merge_nodes(self._root.left, self._root.right)
        self._size -= 1
        return smallest

    def merge(self, other: LeftistHeap[T]) -> None:
        """
        Move every element of ``other`` into this heap, leaving ``other`` empty.

        >>> heap = LeftistHeap([2])
        >>> heap.merge(heap)
        >>> len(heap)
        1
        """
        if other is self:
            return
        self._root = _merge_nodes(self._root, other._root)
        self._size += other._size
        other._root = None
        other._size = 0


if __name__ == "__main__":
    import doctest

    doctest.testmod()
