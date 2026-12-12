def luhn_validator(number: str) -> bool:
    """
    Validate a number using the Luhn algorithm.

    >>> luhn_validator("79927398713")
    True
    >>> luhn_validator("79927398714")
    False
    >>> luhn_validator("0000")
    True
    >>> luhn_validator("12a34")
    False
    """
    if not number or not number.isascii() or not number.isdigit():
        return False

    total = 0

    for index, digit in enumerate(reversed(number)):
        value = int(digit)

        if index % 2 == 1:
            value *= 2

            if value > 9:
                value -= 9

        total += value

    return total % 10 == 0


if __name__ == "__main__":
    number = input("Enter a number: ")

    if luhn_validator(number):
        print("Valid checksum!")
    else:
        print("Invalid checksum!")
