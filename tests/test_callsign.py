from fleet_tracker.callsign import airline_of

TRACKED = {"AFR", "QTR", "DLH"}


def test_airline_of_none_returns_none() -> None:
    assert airline_of(None, TRACKED) is None


def test_airline_of_empty_string_returns_none() -> None:
    assert airline_of("", TRACKED) is None


def test_airline_of_only_spaces_returns_none() -> None:
    assert airline_of("        ", TRACKED) is None


def test_airline_of_designator_only_returns_none() -> None:
    assert airline_of("DLH", TRACKED) is None


def test_airline_of_designator_then_lowest_digit_returns_airline() -> None:
    assert airline_of("DLH0", TRACKED) == "DLH"


def test_airline_of_opensky_padding_returns_airline() -> None:
    assert airline_of("AFR1234 ", TRACKED) == "AFR"


def test_airline_of_designator_then_only_spaces_returns_none() -> None:
    assert airline_of("DLH     ", TRACKED) is None


def test_airline_of_leading_spaces_highest_digit_returns_airline() -> None:
    assert airline_of("  QTR9", TRACKED) == "QTR"


def test_airline_of_lowercase_returns_airline() -> None:
    assert airline_of("dlh4ab", TRACKED) == "DLH"


def test_airline_of_mixed_case_returns_airline() -> None:
    assert airline_of("Qtr8", TRACKED) == "QTR"


def test_airline_of_letter_after_designator_returns_none() -> None:
    assert airline_of("DLHX4", TRACKED) is None


def test_airline_of_non_ascii_digit_returns_none() -> None:
    # "\u0663" is ARABIC-INDIC DIGIT THREE: str.isdigit() accepts it, F1.1 must not
    assert airline_of("DLH\u0663", TRACKED) is None


def test_airline_of_last_designator_letter_differs_returns_none() -> None:
    assert airline_of("DLX4AB", TRACKED) is None


def test_airline_of_designator_not_at_start_returns_none() -> None:
    assert airline_of("XDLH4", TRACKED) is None


def test_airline_of_nothing_tracked_returns_none() -> None:
    assert airline_of("DLH4AB", set()) is None


def test_airline_of_other_airline_tracked_returns_none() -> None:
    assert airline_of("AFR1234", {"DLH"}) is None
