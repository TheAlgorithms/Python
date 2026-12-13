"""
Reservoir sampling (Algorithm R) selects a uniformly random sample of ``k``
items from a stream of unknown length in a single pass, using only ``O(k)``
extra memory.

The first ``k`` items fill the reservoir. Each subsequent item, the ``i``-th
item of the stream (1-indexed), replaces a uniformly chosen reservoir slot
with probability ``k / i``. After the whole stream has been seen, every item
has had the same probability ``k / n`` of ending up in the reservoir, where
``n`` is the total number of items in the stream.

Reference: https://en.wikipedia.org/wiki/Reservoir_sampling
"""

from collections.abc import Iterable
from random import Random


def reservoir_sample[T](
    stream: Iterable[T], sample_size: int, rng: Random | None = None
) -> list[T]:
    """
    Return a uniformly random sample of ``sample_size`` items from ``stream``.

    The stream is consumed exactly once, so it may be a generator or any
    other iterable whose length is not known in advance. If the stream
    contains fewer items than ``sample_size``, all of its items are returned.
    Passing a seeded ``random.Random`` instance as ``rng`` makes the result
    reproducible.

    >>> reservoir_sample(range(10), 10)
    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    >>> reservoir_sample(range(3), 5)
    [0, 1, 2]
    >>> reservoir_sample([], 3)
    []
    >>> reservoir_sample(range(10), 0)
    []
    >>> reservoir_sample(iter(range(100)), 5, Random(42))
    [35, 17, 52, 10, 99]
    >>> sorted(reservoir_sample(range(1000), 10, Random(1))) == sorted(
    ...     reservoir_sample(range(1000), 10, Random(1))
    ... )
    True
    >>> reservoir_sample(range(10), -1)
    Traceback (most recent call last):
        ...
    ValueError: sample_size must be non-negative
    """
    if sample_size < 0:
        raise ValueError("sample_size must be non-negative")
    if sample_size == 0:
        return []

    random = rng if rng is not None else Random()
    reservoir: list[T] = []

    for index, item in enumerate(stream):
        if index < sample_size:
            reservoir.append(item)
        else:
            # The (index + 1)-th item enters the reservoir with
            # probability sample_size / (index + 1).
            slot = random.randint(0, index)
            if slot < sample_size:
                reservoir[slot] = item

    return reservoir


if __name__ == "__main__":
    from doctest import testmod

    testmod()
