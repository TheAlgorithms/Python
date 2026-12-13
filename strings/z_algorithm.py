"""
Z-Algorithm for linear-time Z-array construction and pattern matching.

Reference: https://en.wikipedia.org/wiki/Z-algorithm
"""


def z_array(text: str) -> list[int]:
    """
    Build the Z-array of `text` in O(n) time.

    Each entry z_array[i] (for i > 0) gives the length of the longest
    substring starting at `text[i]` that matches a prefix of `text`.

    >>> z_array("aabcaabxaaaz")
    [0, 1, 0, 0, 3, 1, 0, 0, 2, 2, 1, 0]
    >>> z_array("aaaaa")
    [0, 4, 3, 2, 1]
    >>> z_array("a")
    [0]
    >>> z_array("")
    []
    """
    n = len(text)
    if n == 0:
        return []

    z = [0] * n
    left = right = 0

    for i in range(1, n):
        if i <= right:
            z[i] = min(right - i + 1, z[i - left])
        while i + z[i] < n and text[z[i]] == text[i + z[i]]:
            z[i] += 1
        if i + z[i] - 1 > right:
            left = i
            right = i + z[i] - 1

    return z


def find_pattern(pattern: str, text: str) -> list[int]:
    """
    Return all 0-based starting indices where `pattern` occurs in `text`.

    Runs in O(n + m) time without relying on a sentinel character.

    >>> find_pattern("aba", "ababa")
    [0, 2]
    >>> find_pattern("aa", "aaaa")
    [0, 1, 2]
    >>> find_pattern("needle", "haystack")
    []
    >>> find_pattern("abc", "ab")
    []
    >>> find_pattern("", "abc")
    Traceback (most recent call last):
        ...
    ValueError: pattern must not be empty
    """
    if not pattern:
        raise ValueError("pattern must not be empty")

    m = len(pattern)
    if m > len(text):
        return []

    z = z_array(pattern + text)
    return [i - m for i in range(m, len(z)) if z[i] >= m]


if __name__ == "__main__":
    import doctest

    doctest.testmod()
