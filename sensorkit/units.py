"""Unit conversions common on the shop floor."""

from math import pi


def celsius_to_fahrenheit(celsius):
    """
    >>> celsius_to_fahrenheit(100)
    212.0
    """
    return celsius * 9 / 5 + 32


def bar_to_psi(bar):
    """
    >>> round(bar_to_psi(1), 3)
    14.504
    """
    return bar * 14.5037738


def rpm_to_rad_per_s(rpm):
    """
    >>> round(rpm_to_rad_per_s(60), 4)
    6.2832
    """
    return rpm * 2 * pi / 60


def current_loop_to_value(milliamps, low, high):
    """Scale a 4-20 mA signal to the sensor range.

    >>> current_loop_to_value(12, 0, 100)
    50.0
    """
    if not 4 <= milliamps <= 20:
        raise ValueError("signal is outside 4-20 mA, check the wiring")
    return low + (milliamps - 4) / 16 * (high - low)
