# BVA: state parsing

Module: `src/fleet_tracker/state.py` · Issue: #19 · Criteria: F1.4, F1.5, F3.3 · Security: S4

```python
@dataclass(frozen=True)
class Flight:
    icao24: str
    callsign: str               # trimmed and uppercase, e.g. "DLH4AB"
    airline: str                # e.g. "DLH"
    latitude: float
    longitude: float
    altitude_m: float | None    # None means unknown (F3.3)
    on_ground: bool
    speed_ms: float | None
    heading_deg: float | None


class InvalidStateError(ValueError): ...


def parse_state(state: Sequence[object], tracked: Collection[str]) -> Flight | None
```

OpenSky sends each aircraft as a list of at least 17 values. The ones we use:

| Index | Field | Type from OpenSky |
| --- | --- | --- |
| 0 | icao24 | string |
| 1 | callsign | string or null |
| 5 | longitude | number or null |
| 6 | latitude | number or null |
| 7 | baro_altitude (metres) | number or null |
| 8 | on_ground | boolean |
| 9 | velocity (metres per second) | number or null |
| 10 | true_track (degrees) | number or null |

## Three outcomes

- **`Flight`**: an aircraft from a tracked airline (by default Air France,
  Qatar Airways or Lufthansa) with a valid position.
- **`None`**: not a tracked airline, or no position yet (F1.4). Normal, not
  an error: OpenSky sends every aircraft it sees, and most are not tracked.
- **`InvalidStateError`**: OpenSky sent something impossible or of the wrong
  type (F1.5, S4). The message names the field, the value and the icao24.
  The poll loop (a later module) catches it, logs it and skips that aircraft,
  which completes F1.5's "skipped and logged".

Checks run in this order: list length, callsign, tracked airline, position,
then the optional fields. An aircraft from an airline we do not track returns
`None` before its position is looked at.

## Steps 1 to 3

| Step 1: input / output | Step 2: data type | Step 3: values |
| --- | --- | --- |
| Input: number of values in the list | Interval, at least 17 | 0; 16; 17; 18 (OpenSky's extended format) |
| Input: callsign | Pointer, String | tracked; not tracked; null; not a string |
| Input: icao24 | String | a string; not a string |
| Input: latitude | Pointer, Interval [-90, 90] | null; -90.000001; -90; 90; 90.000001; NaN; a string; a boolean |
| Input: longitude | Pointer, Interval [-180, 180] | null; -180.000001; -180; 180; 180.000001; a whole number |
| Input: altitude, speed, heading | Pointer, Number | null; 0; negative (altitude only); a string |
| Input: on_ground | Boolean | true; false; not a boolean |
| Output | Cases | `Flight`; `None`; `InvalidStateError` |

## Step 4: test cases (each-choice)

Every case starts from one valid Lufthansa state and changes only what the
"Change" column says. The valid state: icao24 `"3c6444"`, callsign
`"DLH4AB  "`, longitude `8.57`, latitude `50.03`, altitude `10972.8`,
on_ground `false`, speed `245.5`, heading `87.2`, 17 values. Tracked is
`{AFR, QTR, DLH}`.

| # | State under test | Change | Expected | Criteria | Implemented |
| --- | --- | --- | --- | --- | --- |
| 1 | Valid tracked aircraft | none | `Flight` with every field, callsign `"DLH4AB"`, airline `"DLH"` | F1.4, F1.5 | ⬜ |
| 2 | Not a tracked airline | callsign `"BAW123"` | `None` | F1.1 | ⬜ |
| 3 | No callsign | callsign `null` | `None` | S4 | ⬜ |
| 4 | Callsign not a string | callsign `123` | `InvalidStateError`, "callsign" | S4 | ⬜ |
| 5 | Not tracked, impossible position | callsign `"BAW123"`, latitude `91` | `None` | F1.5 | ⬜ |
| 8 | Lowest latitude | latitude `-90` | `Flight` | F1.5 | ⬜ |
| 9 | Just below lowest latitude | latitude `-90.000001` | `InvalidStateError`, "latitude" | F1.5 | ⬜ |
| 10 | Highest latitude | latitude `90` | `Flight` | F1.5 | ⬜ |
| 11 | Just above highest latitude | latitude `90.000001` | `InvalidStateError`, "latitude" | F1.5 | ⬜ |
| 12 | Lowest longitude | longitude `-180` | `Flight` | F1.5 | ⬜ |
| 13 | Just below lowest longitude | longitude `-180.000001` | `InvalidStateError`, "longitude" | F1.5 | ⬜ |
| 14 | Highest longitude | longitude `180` | `Flight` | F1.5 | ⬜ |
| 15 | Just above highest longitude | longitude `180.000001` | `InvalidStateError`, "longitude" | F1.5 | ⬜ |
| 16 | Latitude is NaN | latitude `NaN` | `InvalidStateError`, "latitude" | S4 | ⬜ |
| 17 | Latitude is text | latitude `"50.03"` | `InvalidStateError`, "latitude" | S4 | ⬜ |
| 18 | Latitude is a boolean | latitude `true` | `InvalidStateError`, "latitude" | S4 | ⬜ |
| 19 | Longitude is a whole number | longitude `8` | `Flight` with longitude `8.0` | S4 | ⬜ |
| 20 | No altitude | altitude `null` | `Flight` with altitude `None` | F3.3 | ⬜ |
| 21 | Altitude zero | altitude `0` | `Flight` with altitude `0.0`, not `None` | F3.3 | ⬜ |
| 22 | Below sea level | altitude `-3.0` | `Flight` with altitude `-3.0` | F3.3 | ⬜ |
| 23 | Altitude is text | altitude `"10972"` | `InvalidStateError`, "altitude" | S4 | ⬜ |
| 24 | No speed | speed `null` | `Flight` with speed `None` | F3.3 | ⬜ |
| 25 | Speed is text | speed `"245"` | `InvalidStateError`, "speed" | S4 | ⬜ |
| 26 | No heading | heading `null` | `Flight` with heading `None` | F3.3, F2.7 | ⬜ |
| 27 | Heading is text | heading `"87"` | `InvalidStateError`, "heading" | S4 | ⬜ |
| 28 | On the ground | on_ground `true` | `Flight` with on_ground `True` | F4.3 | ⬜ |
| 29 | on_ground not a boolean | on_ground `"false"` | `InvalidStateError`, "on_ground" | S4 | ⬜ |
| 30 | icao24 not a string | icao24 `None` | `InvalidStateError`, "icao24" | S4 | ⬜ |
| 31 | Extended format | 18 values | `Flight` | S4 | ⬜ |
| 32 | Too few values | 16 values | `InvalidStateError`, "17" | S4 | ⬜ |
| 33 | Empty list | 0 values | `InvalidStateError`, "17" | S4 | ⬜ |

Every output case is covered: `Flight` (1, 8, 10, 12, 14, 19 to 22, 24, 26,
28, 31), `None` (2, 3, 5 to 7), `InvalidStateError` (the rest).

## Notes

- Test names follow `test_parse_state_<state>_<expected>`, e.g.
  `test_parse_state_no_latitude_returns_none`.
- Tests build states with a small helper that returns the valid state with
  one change, so each test shows only what it is about.
- Case 16: `NaN` fails every comparison, so a check written as
  `lat < -90 or lat > 90` lets it through. The range check must be written so
  NaN fails it.
- Case 18: in Python `True` is an `int`, so `isinstance(True, int)` is `True`.
  The type check must reject booleans on purpose.
- Values stay in OpenSky's units (metres, metres per second). Converting to
  feet and knots is F3's job, in its own module.
