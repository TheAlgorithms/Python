def insert_interval(
    intervals: list[list[int]],
    new_interval: list[int],
) -> list[list[int]]:
    """
    Insert a new interval into a sorted list of non-overlapping intervals
    and merge overlapping intervals.

    Args:
        intervals: A sorted list of non-overlapping intervals.
        new_interval: The interval to insert.

    Returns:
        A list of sorted, non-overlapping intervals.

    Examples:
        >>> insert_interval([[1, 3], [6, 9]], [2, 5])
        [[1, 5], [6, 9]]

        >>> insert_interval(
        ...     [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]],
        ...     [4, 8]
        ... )
        [[1, 2], [3, 10], [12, 16]]

        >>> insert_interval([], [5, 7])
        [[5, 7]]

        >>> insert_interval([[1, 5]], [2, 3])
        [[1, 5]]

        >>> insert_interval([[3, 5]], [1, 2])
        [[1, 2], [3, 5]]

        >>> insert_interval([[1, 2]], [3, 4])
        [[1, 2], [3, 4]]

        >>> insert_interval([[1, 3], [6, 9]], [3, 6])
        [[1, 9]]

        >>> intervals = [[1, 3], [6, 9]]
        >>> new_interval = [2, 5]
        >>> insert_interval(intervals, new_interval)
        [[1, 5], [6, 9]]
        >>> intervals
        [[1, 3], [6, 9]]
        >>> new_interval
        [2, 5]

    Time Complexity:
        O(n), where n is the number of intervals.

    Space Complexity:
        O(n), for storing the resulting intervals.
    """

    result = []
    start, end = new_interval

    i = 0

    # Add intervals that end before the new interval starts.
    while i < len(intervals) and intervals[i][1] < start:
        result.append(intervals[i][:])
        i += 1

    # Merge overlapping intervals.
    while i < len(intervals) and intervals[i][0] <= end:
        start = min(start, intervals[i][0])
        end = max(end, intervals[i][1])
        i += 1

    result.append([start, end])

    # Add remaining intervals.
    while i < len(intervals):
        result.append(intervals[i][:])
        i += 1

    return result
