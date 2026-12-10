__author__ = "Tobias Carryer"

from time import time


class LinearCongruentialGenerator:
    """
    A pseudorandom number generator.
    """

    # The default value for **seed** is the result of a function call, which is not
    # normally recommended and causes ruff to raise a B008 error. However, in this case,
    # it is acceptable because `LinearCongruentialGenerator.__init__()` will only be
    # called once per instance and it ensures that each instance will generate a unique
    # sequence of numbers.

    def __init__(self, multiplier, increment, modulo, seed=int(time())) -> None:  # noqa: B008
        """
        These parameters are saved and used when nextNumber() is called.

        modulo is the largest number that can be generated (exclusive). The most
        efficient values are powers of 2. 2^32 is a common value.

        >>> lcg = LinearCongruentialGenerator(5, 3, 16, 7)
        >>> lcg.multiplier, lcg.increment, lcg.modulo, lcg.seed
        (5, 3, 16, 7)
        """
        self.multiplier = multiplier
        self.increment = increment
        self.modulo = modulo
        self.seed = seed

    def next_number(self):
        """
        The smallest number that can be generated is zero.
        The largest number that can be generated is modulo-1. modulo is set in the
        constructor.

        With a fixed seed, the sequence is always the same:

        >>> lcg = LinearCongruentialGenerator(5, 3, 16, 7)
        >>> [lcg.next_number() for _ in range(4)]
        [6, 1, 8, 11]

        The sequence repeats after 16 numbers here:

        >>> lcg = LinearCongruentialGenerator(5, 3, 16, 7)
        >>> first = [lcg.next_number() for _ in range(16)]
        >>> second = [lcg.next_number() for _ in range(16)]
        >>> first == second
        True

        Every number is from 0 to modulo - 1:

        >>> lcg = LinearCongruentialGenerator(5, 3, 16, 7)
        >>> all(0 <= lcg.next_number() < 16 for _ in range(1000))
        True

        A common real setup (numbers from a known LCG):

        >>> lcg = LinearCongruentialGenerator(1664525, 1013904223, 2 << 31, 0)
        >>> [lcg.next_number() for _ in range(3)]
        [1013904223, 1196435762, 3519870697]
        """
        self.seed = (self.multiplier * self.seed + self.increment) % self.modulo
        return self.seed


if __name__ == "__main__":
    # Show the LCG in action.
    lcg = LinearCongruentialGenerator(1664525, 1013904223, 2 << 31)
    while True:
        print(lcg.next_number())
