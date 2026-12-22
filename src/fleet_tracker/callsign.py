from collections.abc import Collection

DESIGNATOR_LENGTH = 3
ASCII_DIGITS = "0123456789"


def airline_of(callsign: str | None, tracked: Collection[str]) -> str | None:
    """Return the tracked designator a callsign belongs to, or None.

    A callsign belongs to an airline when, after trimming spaces and ignoring
    case, it starts with the airline's designator followed by an ASCII digit,
    e.g. "dlh4ab " belongs to "DLH" (F1.1 to F1.3).
    """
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
