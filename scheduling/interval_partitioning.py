"""
Interval partitioning by earliest start time.

Assign every lecture to a classroom, using as few classrooms as possible.
The heap stores one entry per room, ordered by when the room becomes free.
If the earliest room is still busy when a lecture starts, every room is busy.
The new lecture therefore raises the minimum number of rooms needed by one.

Sorting and heap operations take O(n log n) time and O(n) extra space.

Reference: Kleinberg and Tardos, Algorithm Design, Section 4.1.
https://www.cs.princeton.edu/~wayne/kleinberg-tardos/pdf/04GreedyAlgorithmsI-2x2.pdf
"""

from heapq import heappop, heappush


def interval_partitioning(intervals: list[tuple[int, int]]) -> list[int]:
    """
    Return a zero-based room number for each interval in the input order.

    Each interval is half-open: a room is available at the end of a lecture.
    Reuse the room that became free first, breaking ties by room number.

    >>> interval_partitioning([(3, 5), (1, 4), (2, 3), (4, 6)])
    [1, 0, 1, 0]
    >>> interval_partitioning([(1, 2), (2, 3), (3, 4)])
    [0, 0, 0]
    >>> interval_partitioning([(1, 5), (1, 5), (2, 5), (5, 6)])
    [0, 1, 2, 0]
    >>> interval_partitioning([])
    []
    >>> interval_partitioning([(4, 4)])
    Traceback (most recent call last):
        ...
    ValueError: Each interval must start before it ends
    """
    assignments = [0] * len(intervals)
    rooms: list[tuple[int, int]] = []
    for index in sorted(
        range(len(intervals)), key=lambda position: intervals[position][0]
    ):
        start, end = intervals[index]
        if start >= end:
            raise ValueError("Each interval must start before it ends")

        if rooms and rooms[0][0] <= start:
            _, room = heappop(rooms)
        else:
            room = len(rooms)

        heappush(rooms, (end, room))
        assignments[index] = room

    return assignments


if __name__ == "__main__":
    import doctest

    doctest.testmod()
