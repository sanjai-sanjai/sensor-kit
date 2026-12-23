"""Detect slow drift that a fixed alarm limit would miss."""


def cusum(values, target, slack, limit):
    """Return the index where drift is first detected, or None.

    Adds up small deviations from target in both directions. Deviations
    smaller than slack are ignored.

    >>> cusum([10, 10, 11, 11, 11, 11], target=10, slack=0.5, limit=1.4)
    4
    >>> cusum([10, 10.2, 9.9, 10.1], target=10, slack=0.5, limit=1.4)
    """
    high = low = 0.0
    for i, value in enumerate(values):
        high = max(0.0, high + value - target - slack)
        low = max(0.0, low + target - value - slack)
        if high > limit or low > limit:
            return i
    return None
