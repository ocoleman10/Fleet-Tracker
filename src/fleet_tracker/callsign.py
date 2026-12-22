from collections.abc import Collection

DESIGNATOR_LENGTH = 3


def airline_of(callsign: str | None, tracked: Collection[str]) -> str | None:
    if callsign is None:
        return None
    normalized = callsign.strip().upper()
    designator = normalized[:DESIGNATOR_LENGTH]
    if designator in tracked and len(normalized) > DESIGNATOR_LENGTH:
        return designator
    return None
