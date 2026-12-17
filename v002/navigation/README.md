# GPL-01 — Spacetime Positioning and Navigation System
**Version 0.2.0 | research module | December 17, 2026**

GPL-01 is the shared navigation and checkpoint-recording layer proposed for C101, TB-01 and self-coexistence research. It is functional **conventional navigation software and a synthetic simulator**, not a physical temporal navigation instrument. No backward displacement, copying of a person, selective physiological restoration or measurement of a past destination has been demonstrated. GPL is this project's designation; John Titor's historical term was VGL (Variable Gravity Lock), a claim in online posts, not validated technology.

## Quick start (Python 3.10+, standard library only)

From the repository root:

    cd v002/navigation
    python -m unittest discover -s tests -v
    python -m gpl01
    # Optional: persist a fresh synthetic demo database.
    python -m gpl01 --db demo.sqlite3

Rerunning against the same file rejects duplicate checkpoint IDs. The demo creates synthetic coordinate records, compares positions and UTC labels, models a buffer return, evaluates two stationary modeled worldline segments, and compares synthetic acceleration vectors. It has no network or hardware control, no GPIO activation and no interface to C101 power systems. All outputs explicitly deny physical activation.

- [Navigation mathematics and time frames](MATHEMATICS.md)
- [Modes, checkpoint schema and validation](MODES.md)
- [Historical and technical references](REFERENCES.md)
- [Firmware architecture and parts list](firmware/ARCHITECTURE.md)
- [Test results](VALIDATION.md) and [reproducible synthetic demo](demo_output.json)
- [TB-01 concept](../temporal-buffer/README.md)
- [Broader v0.02 research](../README.md)

## Architecture

```mermaid
flowchart TD
  S[Ordinary GNSS / IMU / clock records] --> Q[Quality and provenance checks]
  Q --> F[WGS84 ECEF and ENU transforms]
  F --> DB[Versioned checkpoint store]
  DB --> D[Destination coordinate comparison]
  DB --> B[Buffer state simulator]
  DB --> C[Coexistence interval simulator]
  Q --> V[VGL-inspired acceleration comparison]
  D --> O[Read-only report]
  B --> O
  C --> O
  V --> O
  O --> X[Physical activation unavailable]
```

Sensor integrations are architectural proposals; the current Python implementation accepts explicitly supplied, validated records. The calculation of geographic coordinates from a real sensor does not imply a method to travel there at a different time. A reported synthetic separation is never a safety clearance. All demonstration coordinates and participant IDs are synthetic.

## Scope
The module has no dependency on any external paid service. Real sensor drivers, geodetic datum realization transformations, uncertainty calibration, full Earth orientation, rigorous trajectory modeling and independently validated physical predictions remain future work. No machine activation interface is intended.
