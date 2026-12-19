"""Measure the strength of a single tone with the Goertzel algorithm.

https://en.wikipedia.org/wiki/Goertzel_algorithm
"""

from collections.abc import Iterable
from math import cos, isfinite, sin, tau


def goertzel_power(
    samples: Iterable[float], frequency: float, sample_rate: float
) -> float:
    """
    Return the squared magnitude of the Fourier sum at one frequency in Hz.

    The result is not normalized by the number of samples. Compare tones
    over the same block length. Only the two latest filter states are needed,
    so the input can be a single-pass iterable.

    A 1 kHz tone sampled at 4 kHz has no energy at DC or 2 kHz:

    >>> tone = [1, 0, -1, 0] * 2
    >>> goertzel_power(iter(tone), 1000, 4000)
    16.0
    >>> goertzel_power(tone, 0, 4000)
    0.0
    >>> round(goertzel_power(tone, 2000, 4000), 10)
    0.0
    >>> goertzel_power([], 440, 44100)
    0.0
    >>> goertzel_power(tone, 1000, 0)
    Traceback (most recent call last):
        ...
    ValueError: sample_rate must be positive and finite
    >>> goertzel_power(tone, 3000, 4000)
    Traceback (most recent call last):
        ...
    ValueError: frequency must be between 0 and half the sample rate
    """
    if not isfinite(sample_rate) or sample_rate <= 0:
        raise ValueError("sample_rate must be positive and finite")
    if not 0 <= frequency <= sample_rate / 2:
        raise ValueError("frequency must be between 0 and half the sample rate")

    angle = tau * (frequency / sample_rate)
    cosine = cos(angle)
    coefficient = 2 * cosine
    previous = previous_two = 0.0
    for sample in samples:
        current = sample + coefficient * previous - previous_two
        previous_two, previous = previous, current

    # The final phase rotation does not affect the squared magnitude.
    real = previous - cosine * previous_two
    imaginary = sin(angle) * previous_two
    return real * real + imaginary * imaginary
