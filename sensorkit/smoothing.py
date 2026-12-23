"""Smoothing filters for noisy sensor readings."""


def moving_average(values, window):
    """Return the trailing moving average of values.

    >>> moving_average([1, 2, 3, 4], 2)
    [1.0, 1.5, 2.5, 3.5]
    """
    if window < 1:
        raise ValueError("window must be at least 1")
    result = []
    for i in range(len(values)):
        chunk = values[max(0, i - window + 1): i + 1]
        result.append(sum(chunk) / len(chunk))
    return result


def exponential(values, alpha):
    """Return exponentially smoothed values. Higher alpha reacts faster.

    >>> exponential([10, 20, 20], 0.5)
    [10.0, 15.0, 17.5]
    """
    if not 0 < alpha <= 1:
        raise ValueError("alpha must be in (0, 1]")
    result = []
    for value in values:
        previous = result[-1] if result else value
        result.append(float(alpha * value + (1 - alpha) * previous))
    return result
