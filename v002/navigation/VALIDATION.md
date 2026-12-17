# GPL-01 validation record

Date: 2026-12-17. Python 3.12.16; standard-library unittest, SQLite and math. No real sensor or physical device was connected.

| Suite | Result |
|---|---|
| Coordinate frames | 12 tests passed, including exact axis references, poles, supported height boundaries, ENU, nominal rotation and seeded 1,000-point geodetic/ECEF round trips |
| Checkpoint store | 7 tests passed, including reopening across sessions, duplicate IDs, corrupt payload, UTC and unsupported database version |
| Destination comparison | 1 test passed, including signed label-time difference and known vertical displacement |
| Synthetic modes | 18 tests passed, including full/selective rollback, repeated approvals, revocation, cancellation, overlap, disjoint interval, VGL comparison and invalid/overflow inputs |
| Total | 38/38 passed |

Seed 1001; the sampled round-trip maximum absolute differences were latitude 1.4211e−14 degrees, longitude 2.8422e−14 degrees and height 1.1176e−8 m. These are internal numerical consistency results, not measured geographic precision. Neither an external geodetic library comparison nor hardware calibration was performed. Exact axis, pole and basis checks serve as analytic references. Two identical runs of the CLI produced byte-identical synthetic JSON output. Test source and output are provided.

Reproduce:

    cd v002/navigation
    python -m unittest discover -s tests -v
    python -m gpl01

No observed physical backward temporal displacement, human duplication or state restoration, past-destination sensing or third-party certification. Model checks do not authorize hardware activation.
