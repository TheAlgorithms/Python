"""
Count-Min Sketch is a probabilistic data structure for estimating the
frequency of items in a data stream using sub-linear space. It keeps a
table of counters with `depth` rows and `width` columns. Each row uses
an independent hash function; adding an item increments one counter per
row, and the estimated frequency of an item is the minimum of its
counters. The estimate never undercounts, but hash collisions can make
it overcount.

Reference: https://en.wikipedia.org/wiki/Count%E2%80%93min_sketch

>>> sketch = CountMinSketch(width=100, depth=5)
>>> sketch.add("apple")
>>> sketch.add("apple")
>>> sketch.add("banana")
>>> sketch.estimate("apple")
2
>>> sketch.estimate("banana")
1
>>> sketch.estimate("cherry")
0
>>> sketch.add("apple", 3)
>>> sketch.estimate("apple")
5
"""

import hashlib


class CountMinSketch:
    """
    A Count-Min Sketch with a fixed-size table of counters.

    The width and depth trade memory against accuracy: a wider table
    means fewer collisions per row, and a deeper table means the
    minimum is taken over more independent estimates.

    >>> sketch = CountMinSketch(width=10, depth=3)
    >>> sketch.width
    10
    >>> sketch.depth
    3
    >>> sketch.estimate("anything")
    0
    """

    def __init__(self, width: int = 1000, depth: int = 5) -> None:
        """
        Create a sketch with `depth` rows and `width` columns.

        >>> CountMinSketch(width=0)
        Traceback (most recent call last):
        ...
        ValueError: width must be positive
        >>> CountMinSketch(depth=0)
        Traceback (most recent call last):
        ...
        ValueError: depth must be positive
        """
        if width <= 0:
            raise ValueError("width must be positive")
        if depth <= 0:
            raise ValueError("depth must be positive")
        self.width = width
        self.depth = depth
        self.table = [[0] * width for _ in range(depth)]

    def _hash(self, item: str, row: int) -> int:
        """Return the column index for `item` in the given row."""
        digest = hashlib.sha256(f"{row}:{item}".encode()).hexdigest()
        return int(digest, 16) % self.width

    def add(self, item: str, count: int = 1) -> None:
        """
        Record `count` occurrences of `item`.

        >>> sketch = CountMinSketch(width=100, depth=5)
        >>> sketch.add("apple", 4)
        >>> sketch.estimate("apple")
        4
        >>> sketch.add("apple", 0)
        Traceback (most recent call last):
        ...
        ValueError: count must be positive
        """
        if count <= 0:
            raise ValueError("count must be positive")
        for row in range(self.depth):
            self.table[row][self._hash(item, row)] += count

    def estimate(self, item: str) -> int:
        """
        Return the estimated frequency of `item`.

        The estimate is the minimum counter for the item across all
        rows, so it is never lower than the true count.

        >>> sketch = CountMinSketch(width=100, depth=5)
        >>> for fruit in ["apple", "banana", "apple", "cherry", "apple"]:
        ...     sketch.add(fruit)
        >>> sketch.estimate("apple")
        3
        >>> sketch.estimate("banana")
        1
        >>> sketch.estimate("durian")
        0
        """
        return min(self.table[row][self._hash(item, row)] for row in range(self.depth))
