"""Linear calibration from raw sensor counts to real units."""


def fit_line(raw, actual):
    """Return (gain, offset) of the least-squares line through the points.

    >>> fit_line([0, 512, 1024], [0, 50, 100])
    (0.09765625, 0.0)
    """
    if len(raw) != len(actual) or len(raw) < 2:
        raise ValueError("need two or more matching points")
    mean_x = sum(raw) / len(raw)
    mean_y = sum(actual) / len(actual)
    spread = sum((x - mean_x) ** 2 for x in raw)
    if spread == 0:
        raise ValueError("raw readings are all the same")
    gain = sum(
        (x - mean_x) * (y - mean_y) for x, y in zip(raw, actual)
    ) / spread
    return gain, mean_y - gain * mean_x


def apply_line(raw, gain, offset):
    """Convert raw readings using a gain and an offset.

    >>> apply_line([256, 768], 0.09765625, 0.0)
    [25.0, 75.0]
    """
    return [x * gain + offset for x in raw]
