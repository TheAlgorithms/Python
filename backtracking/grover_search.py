"""
Grover's quantum search algorithm (statevector simulation).

Finds a marked item in an unsorted search space of size N = 2**n
in O(sqrt(N)) oracle queries using amplitude amplification.

    Grover, L. K. (1996). A fast quantum mechanical algorithm for database search.
    Proceedings of the 28th Annual ACM Symposium on Theory of Computing, 212-219.
"""

from __future__ import annotations

import math


def _apply_oracle(amplitudes: list[float], target: int) -> None:
 
    amplitudes[target] = -amplitudes[target]


def _apply_diffusion(amplitudes: list[float]) -> None:
  
    mean = sum(amplitudes) / len(amplitudes)
    for i, amp in enumerate(amplitudes):
        amplitudes[i] = 2.0 * mean - amp


def grover_probabilities(num_qubits: int, target: int) -> list[float]:
  
    if num_qubits < 1:
        raise ValueError("num_qubits must be at least 1")

    num_states = 1 << num_qubits
    if not 0 <= target < num_states:
        raise ValueError(f"target must be between 0 and {num_states - 1}")

    initial_amp = 1.0 / math.sqrt(num_states)
    amplitudes = [initial_amp] * num_states

    iterations = math.floor((math.pi / 4.0) * math.sqrt(num_states))
    for _ in range(iterations):
        _apply_oracle(amplitudes, target)
        _apply_diffusion(amplitudes)

    return [amp * amp for amp in amplitudes]


def grover_search(num_qubits: int, target: int) -> int:
    probabilities = grover_probabilities(num_qubits, target)
    return max(range(len(probabilities)), key=probabilities.__getitem__)


if __name__ == "__main__":
    import doctest

    doctest.testmod()
