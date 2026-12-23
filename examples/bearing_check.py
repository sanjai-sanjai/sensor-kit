"""Compare a healthy and a damaged bearing using simulated signals.

Run from the repo root: python -m examples.bearing_check
"""

import random

from sensorkit.health import health_index, score
from sensorkit.vibration import crest_factor, kurtosis, rms


def simulate(samples, impact_every=None, seed=1):
    """Return noise, with a sharp impact every few samples if damaged."""
    rng = random.Random(seed)
    signal = [rng.gauss(0, 1) for _ in range(samples)]
    if impact_every:
        for i in range(0, samples, impact_every):
            signal[i] += 8
    return signal


def report(name, signal):
    scores = {
        "rms": score(rms(signal), good=1.0, bad=2.0),
        "crest": score(crest_factor(signal), good=4.0, bad=8.0),
        "kurtosis": score(kurtosis(signal), good=3.0, bad=10.0),
    }
    index = health_index(scores, {"rms": 1, "crest": 1, "kurtosis": 2})
    print(f"{name}: health {index:.0f}/100")
    return index


if __name__ == "__main__":
    report("Healthy bearing", simulate(2000))
    report("Damaged bearing", simulate(2000, impact_every=50))
