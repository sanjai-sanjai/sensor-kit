"""Time-domain vibration features used in bearing monitoring."""

from math import sqrt


def rms(signal):
    """Return the root mean square of the signal.

    >>> rms([3, -3, 3, -3])
    3.0
    """
    if not signal:
        raise ValueError("signal is empty")
    return sqrt(sum(x * x for x in signal) / len(signal))


def crest_factor(signal):
    """Return peak divided by RMS. Sharp impacts raise this value.

    >>> crest_factor([1, -1, 1, -1])
    1.0
    """
    level = rms(signal)
    if level == 0:
        raise ValueError("signal has no energy")
    return max(abs(x) for x in signal) / level


def kurtosis(signal):
    """Return kurtosis. It is about 3 for healthy, Gaussian-like noise.

    >>> kurtosis([1, -1, 1, -1])
    1.0
    """
    if not signal:
        raise ValueError("signal is empty")
    mean = sum(signal) / len(signal)
    variance = sum((x - mean) ** 2 for x in signal) / len(signal)
    if variance == 0:
        raise ValueError("signal is constant")
    fourth = sum((x - mean) ** 4 for x in signal) / len(signal)
    return fourth / variance ** 2
