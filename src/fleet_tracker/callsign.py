from collections.abc import Collection

DESIGNATOR_LENGTH = 3


def airline_of(callsign: str | None, tracked: Collection[str]) -> str | None:
    if callsign is None:
        return None
    designator = callsign[:DESIGNATOR_LENGTH]
    if designator in tracked and len(callsign) > DESIGNATOR_LENGTH:
        return designator
    return None
