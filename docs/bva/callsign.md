# BVA: callsign filter

Module: `src/fleet_tracker/callsign.py` · Issue: #17 · Criteria: F1.1, F1.2, F1.3 · Security: S4

```python
def airline_of(callsign: str | None, tracked: Collection[str]) -> str | None
```

Returns the tracked designator a callsign belongs to (`"DLH"` for `"DLH4AB"`),
or `None` if it belongs to none. A callsign belongs to an airline when it starts
with the airline's designator followed by a digit. OpenSky sends callsigns
padded to 8 characters with spaces, and sometimes sends no callsign at all.

## Steps 1 to 3

| Step 1: input / output | Step 2: data type | Step 3: values |
| --- | --- | --- |
| Input: the callsign | Pointer, String | `None`; empty; only spaces; 3 characters (designator only); 4 characters (shortest tracked); 8 characters with padding (OpenSky format); leading spaces; lowercase; mixed case; last designator letter differs; designator not at the start |
| Input: the character after the designator | Interval `'0'` to `'9'` | `'0'` (lowest); `'9'` (highest); a letter; a non-ASCII digit such as `'٣'` |
| Input: the tracked designators | Collection | empty; one element; more than one element (the default AFR, QTR, DLH) |
| Output: the airline | Cases | `"AFR"`; `"QTR"`; `"DLH"`; `None` |

## Step 4: test cases (each-choice)

Tracked is `{AFR, QTR, DLH}` unless a case says otherwise.

| # | State under test | Callsign | Tracked | Expected | Criteria | Implemented |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | No callsign sent | `None` | default | `None` | S4 | ✅ |
| 2 | Empty callsign | `""` | default | `None` | S4 | ✅ |
| 3 | Only spaces | `"        "` | default | `None` | F1.2 | ✅ |
| 4 | Designator with nothing after it | `"DLH"` | default | `None` | F1.1 | ✅ |
| 5 | Shortest tracked callsign, lowest digit | `"DLH0"` | default | `"DLH"` | F1.1 | ✅ |
| 6 | OpenSky padding | `"AFR1234 "` | default | `"AFR"` | F1.2 | ✅ |
| 7 | Designator then only spaces | `"DLH     "` | default | `None` | F1.1, F1.2 | ✅ |
| 8 | Leading spaces, highest digit | `"  QTR9"` | default | `"QTR"` | F1.2 | ✅ |
| 9 | Lowercase | `"dlh4ab"` | default | `"DLH"` | F1.3 | ✅ |
| 10 | Mixed case | `"Qtr8"` | default | `"QTR"` | F1.3 | ✅ |
| 11 | Letter after the designator | `"DLHX4"` | default | `None` | F1.1 | ✅ |
| 12 | Non-ASCII digit after the designator | `"DLH٣"` | default | `None` | F1.1, S4 | ✅ |
| 13 | Last designator letter differs | `"DLX4AB"` | default | `None` | F1.1 | ✅ |
| 14 | Designator not at the start | `"XDLH4"` | default | `None` | F1.1 | ✅ |
| 15 | Nothing tracked | `"DLH4AB"` | `{}` | `None` | F1.1 | ⬜ |
| 16 | One airline tracked, callsign is another | `"AFR1234"` | `{DLH}` | `None` | F1.1 | ⬜ |

Every output case is covered: `"AFR"` (6), `"QTR"` (8, 10), `"DLH"` (5, 9),
`None` (the rest).

## Notes

- Test names follow `test_airline_of_<state>_<expected>`, e.g.
  `test_airline_of_none_returns_none`.
- Case 12 exists because Python's `str.isdigit()` returns `True` for digits from
  other scripts (`"٣".isdigit()` is `True`). The digit check must only accept
  ASCII `0` to `9`.
- Reading `TRACK_AIRLINES` from config is a separate module with its own BVA.
  Here `tracked` is assumed to be uppercase three-letter designators.
- Whitebox cases found while coding get added here before their test.
