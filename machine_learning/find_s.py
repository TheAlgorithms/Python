"""
Implement and demonstrate the FIND-S algorithm for finding the
most specific hypothesis based on a given set of training data samples.

Find-S finds the most specific hypothesis consistent with
the positive training examples.

Reference:
https://en.wikipedia.org/wiki/Concept_learning
"""


def find_s(concepts: list[list[str]], target: list[str]) -> list[str]:
    """
    Find the most specific hypothesis using positive examples.

    >>> concepts = [
    ...     ["sunny", "warm", "normal", "strong", "warm", "same"],
    ...     ["sunny", "warm", "high", "strong", "warm", "same"],
    ...     ["rainy", "cold", "high", "strong", "warm", "change"],
    ...     ["sunny", "warm", "high", "strong", "cool", "change"],
    ... ]
    >>> target = ["yes", "yes", "no", "yes"]
    >>> find_s(concepts, target)
    ['sunny', 'warm', '?', 'strong', '?', '?']
    """
    for i, val in enumerate(target):
        if val.lower() == "yes":
            specific_h = concepts[i].copy()
            break

    for i, val in enumerate(concepts):
        if target[i].lower() == "yes":
            for x in range(len(specific_h)):
                if val[x] != specific_h[x]:
                    specific_h[x] = "?"

    return specific_h


def main() -> None:
    """
    Demonstrate the Find-S algorithm.

    >>> main()
    Final hypothesis: ['sunny', 'warm', '?', 'strong', '?', '?']
    """
    concepts = [
        ["sunny", "warm", "normal", "strong", "warm", "same"],
        ["sunny", "warm", "high", "strong", "warm", "same"],
        ["rainy", "cold", "high", "strong", "warm", "change"],
        ["sunny", "warm", "high", "strong", "cool", "change"],
    ]

    target = ["yes", "yes", "no", "yes"]

    print("Final hypothesis:", find_s(concepts, target))


if __name__ == "__main__":
    main()
