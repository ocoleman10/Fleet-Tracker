# Fleet Tracker Requirements

Fleet Tracker shows where Air France, Qatar Airways and Lufthansa flights are
right now, and later, what patterns show up over time.

Each feature has an ID (F1, F2, ...). Each acceptance criterion has an ID
(F1.1, F1.2, ...) so BVA docs and tests can point back to it. Tests for a
feature live in `tests/test_f<N>_*.py`.

## Tracked airlines

| ICAO designator | Airline |
| --- | --- |
| AFR | Air France |
| QTR | Qatar Airways |
| DLH | Lufthansa |

A flight belongs to a tracked airline when its callsign starts with that
airline's designator, e.g. `DLH4AB` is Lufthansa.

---

## v1: "Right now"

### F1. Collect tracked flights

The system polls the OpenSky Network for live aircraft positions and keeps
only flights from tracked airlines.

- **F1.1** A callsign is tracked when its first three characters match a tracked
  designator and the next character is a digit from 0 to 9, e.g. `DLH4AB`.
- **F1.2** Leading and trailing whitespace in a callsign is ignored.
- **F1.3** Matching ignores letter case, e.g. `dlh4ab` is Lufthansa.
- **F1.4** An aircraft with no position (missing latitude or longitude) is
  skipped.
- **F1.5** Latitude must be within [-90, 90] and longitude within [-180, 180].
  An aircraft outside that range is skipped and logged; the rest of the
  snapshot is still stored.
- **F1.6** Each poll is stored as a snapshot with its time in UTC.
- **F1.7** Polling runs on a fixed interval, set by configuration. The default
  is 120 seconds, which fits OpenSky's free daily credit budget.
- **F1.8** If OpenSky is unreachable or refuses the request, the poll fails
  with an error that says why, and the next poll still runs.
- **F1.9** A poll that finds no tracked flights stores an empty snapshot, so
  the site shows 0 flights instead of older data.

### F2. Live map

- **F2.1** The web page shows a world map with one marker per tracked flight
  from the latest snapshot.
- **F2.2** Each marker is colored by airline.
- **F2.3** Each marker points in the flight's direction of travel.
- **F2.4** The map refreshes on its own after each new snapshot.
- **F2.5** If there is no snapshot yet, the page says so instead of showing an
  empty map.
- **F2.6** If the latest snapshot cannot be loaded, the page shows an error and
  tries again at the next refresh.
- **F2.7** A flight with no heading gets a marker that is not rotated.

### F3. Flight details

- **F3.1** Clicking a marker shows callsign, airline, altitude, ground speed
  and heading.
- **F3.2** Units are shown on every value: altitude in feet, ground speed in
  knots, heading in degrees.
- **F3.3** A missing value (e.g. no altitude reported) shows as "unknown", not
  0 or blank.
- **F3.4** If the selected flight is missing from a new snapshot, its details
  panel closes.

### F4. Live counts

- **F4.1** The page shows how many flights each tracked airline has airborne in
  the latest snapshot.
- **F4.2** An airline with no flights airborne shows 0, not missing.
- **F4.3** Flights reported as on the ground are not counted as airborne.

### F5. Airline toggle

- **F5.1** Each airline can be shown or hidden on the map.
- **F5.2** All airlines are shown by default.
- **F5.3** Hiding an airline hides its markers but does not change the counts
  in F4.
- **F5.4** When every airline is hidden, the map shows a hint saying so.
- **F5.5** A hidden airline stays hidden when the map refreshes.

---

## Later milestones

Specified when we reach them.

- **v1-online:** v1 deployed to Fly.io with Docker.
- **v2:** flight detection, trails, busiest airports, activity chart, fleet
  utilization, holding pattern detector.
- **v3:** aircraft types, cost so far, CO2 so far, jet stream race, hub
  heartbeat.
- **Later:** phase-based cost, replay.
