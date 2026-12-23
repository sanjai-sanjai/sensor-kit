"""Alarm logic that does not chatter around the limit."""


def hysteresis_alarm(values, trip, reset):
    """Return the alarm state for each reading.

    The alarm turns on at trip and only turns off at or below reset.

    >>> hysteresis_alarm([70, 81, 78, 74, 79], trip=80, reset=75)
    [False, True, True, False, False]
    """
    if reset >= trip:
        raise ValueError("reset must be below trip")
    active = False
    states = []
    for value in values:
        if value >= trip:
            active = True
        elif value <= reset:
            active = False
        states.append(active)
    return states
