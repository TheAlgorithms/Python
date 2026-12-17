def aliquot_sequence(number: int) -> list[int]:
    """
    Generate the aliquot sequence starting from a positive integer.

    Each next term is the sum of the proper divisors of the
    previous term. The sequence stops when it reaches 0 or
    repeats a number.

    Wikipedia Explanation: https://en.wikipedia.org/wiki/Aliquot_sequence

    >>> aliquot_sequence(10)
    [10, 8, 7, 1, 0]
    >>> aliquot_sequence(6)
    [6, 6]
    >>> aliquot_sequence(12)
    [12, 16, 15, 9, 4, 3, 1, 0]
    >>> aliquot_sequence(1)
    [1, 0]
    >>> aliquot_sequence(0)
    Traceback (most recent call last):
        ...
    ValueError: Input must be positive
    >>> aliquot_sequence(-5)
    Traceback (most recent call last):
        ...
    ValueError: Input must be positive
    >>> aliquot_sequence(2.5)
    Traceback (most recent call last):
        ...
    ValueError: Input must be an integer
    """
    if not isinstance(number, int):
        raise ValueError("Input must be an integer")

    if number <= 0:
        raise ValueError("Input must be positive")

    sequence = [number]

    while number > 0:
        divisor_sum = 0

        for divisor in range(1, number):
            if number % divisor == 0:
                divisor_sum += divisor

        if divisor_sum in sequence:
            sequence.append(divisor_sum)
            break

        sequence.append(divisor_sum)
        number = divisor_sum

    return sequence


if __name__ == "__main__":
    import doctest

    doctest.testmod()
