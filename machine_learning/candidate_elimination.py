"""
Implement and demonstrate the Candidate Elimination algorithm for finding the
version space (most specific and most general hypotheses) based on a given set
of training data samples.

Reference:
https://wikipedia.org
"""


def candidate_elimination(
    concepts: list[list[str]], target: list[str]
) -> tuple[list[str], list[list[str]]]:
    """
    Find the most specific and most general hypotheses using training examples.

    >>> concepts = [
    ...     ["sunny", "warm", "normal", "strong", "warm", "same"],
    ...     ["sunny", "warm", "high", "strong", "warm", "same"],
    ...     ["rainy", "cold", "high", "strong", "warm", "change"],
    ...     ["sunny", "warm", "high", "strong", "cool", "change"],
    ... ]
    >>> target = ["yes", "yes", "no", "yes"]
    >>> specific_h, general_h = candidate_elimination(concepts, target)
    >>> specific_h
    ['sunny', 'warm', '?', 'strong', '?', '?']
    >>> general_h
    [['sunny', '?', '?', '?', '?', '?'], ['?', 'warm', '?', '?', '?', '?']]
    """
    specific_h = concepts[0].copy()
    general_h = [["?" for _ in range(len(specific_h))] for _ in range(len(specific_h))]

    for i, h in enumerate(concepts):
        if target[i].lower() == "yes":
            for x in range(len(specific_h)):
                if h[x] != specific_h[x]:
                    specific_h[x] = "?"
                    general_h[x][x] = "?"

        if target[i].lower() == "no":
            for x in range(len(specific_h)):
                if h[x] != specific_h[x]:
                    general_h[x][x] = specific_h[x]
                else:
                    general_h[x][x] = "?"

    empty_hypothesis = ["?" for _ in range(len(specific_h))]
    indices = [i for i, val in enumerate(general_h) if val == empty_hypothesis]
    for _ in indices:
        general_h.remove(empty_hypothesis)

    return specific_h, general_h


def main() -> None:
    """
    Demonstrate the Candidate Elimination algorithm.

    >>> main()  # doctest: +NORMALIZE_WHITESPACE
    Final Specific_h: ['sunny', 'warm', '?', 'strong', '?', '?']
    Final General_h: [['sunny', '?', '?', '?', '?', '?'],
                      ['?', 'warm', '?', '?', '?', '?']]
    """
    concepts = [
        ["sunny", "warm", "normal", "strong", "warm", "same"],
        ["sunny", "warm", "high", "strong", "warm", "same"],
        ["rainy", "cold", "high", "strong", "warm", "change"],
        ["sunny", "warm", "high", "strong", "cool", "change"],
    ]
    target = ["yes", "yes", "no", "yes"]

    s_final, g_final = candidate_elimination(concepts, target)
    print("Final Specific_h:", s_final)
    print("Final General_h:", g_final)


if __name__ == "__main__":
    main()
