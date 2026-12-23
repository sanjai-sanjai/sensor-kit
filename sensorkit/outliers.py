"""Outlier detection that is not skewed by the outliers themselves."""

from statistics import median


def mad_outliers(values, limit=3.5):
    """Return indexes whose modified z-score is above limit.

    Uses the median absolute deviation (MAD) instead of the standard
    deviation, so one large spike cannot hide itself.

    >>> mad_outliers([10, 11, 10, 12, 11, 95])
    [5]
    >>> mad_outliers([5, 5, 5])
    []
    """
    if not values:
        return []
    centre = median(values)
    mad = median(abs(v - centre) for v in values)
    if mad == 0:
        return [i for i, v in enumerate(values) if v != centre]
    return [
        i for i, v in enumerate(values)
        if 0.6745 * abs(v - centre) / mad > limit
    ]
