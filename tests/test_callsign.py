from fleet_tracker.callsign import airline_of

TRACKED = {"AFR", "QTR", "DLH"}


def test_airline_of_none_returns_none() -> None:
    assert airline_of(None, TRACKED) is None
