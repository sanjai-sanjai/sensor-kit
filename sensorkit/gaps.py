"""Find and fill missing samples in a time series."""


def find_gaps(times, expected_step, tolerance=0.5):
    """Return (start, end) pairs where samples are missing.

    >>> find_gaps([0, 1, 2, 6, 7], expected_step=1)
    [(2, 6)]
    """
    limit = expected_step * (1 + tolerance)
    return [(a, b) for a, b in zip(times, times[1:]) if b - a > limit]


def fill_missing(values):
    """Replace None between two known readings by linear interpolation.

    Missing values at either end stay None, because there is nothing to
    interpolate towards.

    >>> fill_missing([10, None, None, 40, None])
    [10, 20.0, 30.0, 40, None]
    """
    result = list(values)
    known = [i for i, v in enumerate(values) if v is not None]
    for a, b in zip(known, known[1:]):
        step = (values[b] - values[a]) / (b - a)
        for i in range(a + 1, b):
            result[i] = values[a] + step * (i - a)
    return result
