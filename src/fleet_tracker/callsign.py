from collections.abc import Collection

DESIGNATOR_LENGTH = 3
ASCII_DIGITS = "0123456789"


def airline_of(callsign: str | None, tracked: Collection[str]) -> str | None:
    if callsign is None:
        return None
    normalized = callsign.strip().upper()
    designator = normalized[:DESIGNATOR_LENGTH]
    has_number = (
        len(normalized) > DESIGNATOR_LENGTH and normalized[DESIGNATOR_LENGTH] in ASCII_DIGITS
    )
    if designator in tracked and has_number:
        return designator
    return None
