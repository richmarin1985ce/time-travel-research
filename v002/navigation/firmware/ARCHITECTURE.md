# GPL-01.001 — bench logger firmware architecture
**Planning specification, not hardware firmware or validated safety-critical design.**

The first build records ordinary position/orientation/time data or sends synthetic events to the Python model. Do not connect it to field sources, actuators or a payload. Use consumer-rated USB-powered modules as supplied; do not use bare mixed-voltage connections without verifying datasheets.

| Component | Qty | Function | Selection criteria | Indicative budget USD |
|---|---:|---|---|---:|
| USB development board | 1 | Controller | ESP32-class, onboard flash, USB interface | 6–15 |
| GNSS receiver development module | 1 | Present-day position, GPS time if supported | Integrated antenna, documented NMEA/serial, optional PPS | 12–25 |
| Six-axis IMU breakout | 1 | Ordinary specific force / gyro data | Documented units, axes and calibration | 5–12 |
| RTC module | 1 | Independent ordinary clock comparison | Temperature compensation preferred, no charging circuit with incompatible cell | 5–12 |
| Display module | 1 | Source, quality, timestamps and mode | Small development-board-compatible display | 4–10 |
| Buttons | 3–4 | Record, cancel, simulated request | Momentary switches; no power-stage controls | 2–5 |
| MicroSD interface and card | 1 | Local CSV/JSONL storage | Documented voltage compatibility; optional if host logs | 8–15 |
| Enclosure and mounting | 1 | Ordinary bench housing | Stable, nonconductive | 5–12 |
| Rated USB cable and supply | 1 | Conventional electronics only | Certified consumer USB supply; use existing compatible cable | 0–10 |
| Wiring / breadboard | 1 | Low-power bench interconnect | Manufacturer-compatible logic levels | 5–10 |

**Estimated subtotal: $52–126**, before shipping/tax; planning allowances, not retailer quotes. Optional barometric and magnetic sensors can characterize present environment but do not determine absolute height or unique location. No gravity-generating hardware or physical travel subsystem is included.

## Firmware modules
1. SensorReader: drivers publish timestamped samples, units, source and quality; use known receiver fixes and report missing data.
2. ClockService: separate GNSS/UTC labels, monotonic ticks and RTC comparisons; report time source, synchronization uncertainty and drift; never silently substitute clock domains.
3. FrameConverter: WGS84 ECEF, local ENU conversion with units (host reference implementation first).
4. CheckpointWriter: send canonical records to host over read-only/logging protocol; write atomically or report failure. Do not store live locations publicly.
5. VGLComparator: compare calibrated, time-aligned ordinary acceleration vectors in the same orientation; no location validation. Stationary bias, vibration, tilt and motion remain confounders.
6. SimulationClient: optional synthetic events only; no physical commands.
7. UI: display source, age, uncertainty, checkpoint ID, simulated mode and cancellation status. Even a validated sensor sample must not enable physical activation.

## State machine
BOOT → SELF_TEST → LOGGING → CHECKPOINT_RECORDED → SIMULATION_ONLY → LOGGING. CANCEL clears pending requests; power loss resets to BOOT; fault stays in LOGGING_DISABLED until normal restart. The Python simulation is not firmware or a safety-certified controller.

## Data protocol
Suggested newline-delimited JSON, schema review pending: schema, device_id (nonpersonal), seq, observed_utc, monotonic_ticks, source, frame, measurement, units, uncertainty, quality. Host translates ordinary sensor records into checkpoint fields. No activation command, no private location examples and no remote control. Integration requires board-specific drivers, voltage checks, sensor calibration and physical bench verification.
