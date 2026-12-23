"""Combine several measurements into one machine health score."""


def score(value, good, bad):
    """Map a value to 0-100, where good is 100 and bad is 0.

    >>> score(3, good=2, bad=4)
    50.0
    >>> score(9, good=2, bad=4)
    0.0
    """
    if good == bad:
        raise ValueError("good and bad must differ")
    fraction = (bad - value) / (bad - good)
    return 100.0 * min(1.0, max(0.0, fraction))


def health_index(scores, weights):
    """Return the weighted average of the scores.

    >>> health_index({"temp": 90, "vibration": 50}, {"temp": 1, "vibration": 3})
    60.0
    """
    if set(scores) != set(weights):
        raise ValueError("scores and weights need the same keys")
    total = sum(weights.values())
    if total <= 0:
        raise ValueError("weights must add up to more than 0")
    return sum(scores[k] * weights[k] for k in scores) / total
