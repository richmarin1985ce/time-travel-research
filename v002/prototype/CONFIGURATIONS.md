# C101-R02 experimental configurations
Eight independent investigations of the original C101 research questions. All diagrams are **functional block schematics**, not validated electrical or time-displacement schematics. The physical configurations use ordinary consumer devices only as supplied, indoors on stable surfaces. No wiring to a payload, exposed electronics, mains modifications, pressure systems, lasers, high fields or experimental human/animal exposure.

The speculative energy stages from C101 are explicitly tracked in [the energy analysis](../papers/01-chronology-and-energy.md). The following energy labels describe **real conventional mechanisms**: E0 passive; E1 ordinary electronics; E2 equilibrium gravitational potential comparison; E3 low-power visible optical marker; E4 computer-only numerical energy variable. A hypothesized displacement channel E? is **unvalidated and not connected to hardware**. None of these configurations provides a path to manufacture an unknown effect. Parts and acceptable substitutions are in [parts.csv](parts.csv); use safe consumer products without alteration.

## R02-A — Passive P01 fit and identification
**Energy:** E0. **Purpose:** mechanical repeatability, payload identity and ordinary observation.
```mermaid
flowchart LR
  F["Passive P01 fixture / tray (E0)"] --- C["Inert numbered coupon"]
  C --> V["Camera: identity and position"]
  V --> L["Timestamped record"]
```
**Build:** use an inert flat tray or archived P01 mechanical fixture; compare the printed design with actual dimensions before assembly. Place a lightweight numbered paper card in the tray. Record ID and photos at fixed camera positions. No actuation, excitation, clamps on living subjects, or tests of structural capacity.
**Test:** remove and replace the card ten times; blind the reviewer to the sequence. Control: identical tray without the card plus alternate numbered card. Record visibility, identity mismatches and positioning variation. Expected: no anomalous appearance, disappearance, or chronological reversal. Any unexpected result calls for checking labels, camera gaps and physical handling.

## R02-B — Dual-clock stability and sham comparator
**Energy:** E1, as-sold clocks and camera. **Purpose:** establish ordinary clock drift and observation uncertainty.
```mermaid
flowchart LR
  A["Clock A (E1)"] --> C["Single camera"]
  B["Clock B (E1)"] --> C
  S["Temperature log"] --> L["Raw record"]
  C --> L
  L --> D["Offset, drift, uncertainty"]
```
**Build:** position two consumer battery clocks side by side, plus a room thermometer. Use a fixed camera or simultaneous photos; note display resolution and whether either device automatically syncs. Select independent clocks for drift investigation, and don't treat a phone operating-system clock as traceable.
**Test:** log initial and final difference plus intermediate observations during a predeclared day-long period. Repeat with clock positions swapped; keep all records. Sham: two labels on photographs of the same clock (analysis pipeline only). Expected: finite display quantization and drift. Do not claim nanosecond accuracy using second-resolution observations.

## R02-C — Ordinary height comparison and sensitivity check
**Energy:** E2 plus E1 measurement. **Purpose:** compare the predicted gravitational redshift to instrument resolution.
```mermaid
flowchart TD
  H["Reference clock: upper stable surface"] --> R["Clock comparison"]
  L["Reference clock: lower stable surface"] --> R
  M["Measured height difference and elapsed time"] --> P["Weak-field GR prediction"]
  P --> Q["Sensitivity comparison"]
  R --> Q
```
**Build:** use the dual-clock kit with two safe stable surfaces; measure the existing height difference, not a constructed tower. No ladders or elevated loads.
**Test:** same-height baseline, two-height condition, then swap which clock is above; measure temperature and elapsed interval. Compute Δτ = T*g*Δh/c² with upper minus lower sign. Ordinary consumer clocks are insufficient; expected bench result is unresolved, not evidence against GR. Compare prediction to R03/R04 optical-clock research in the reference register. Refrain from interpreting offset as measured gravitational redshift unless uncertainty meets the predicted scale.

## R02-D — Event-order optical marker
**Energy:** E3 ordinary battery indicator light; E1 camera. **Purpose:** timestamping latency and frame-order artifacts.
```mermaid
flowchart LR
  I["As-sold indicator lamp (E3)"] --> V["Fixed camera (E1)"]
  K["Visible clock / numbered sign"] --> V
  V --> F["Frame index and raw video"]
  F --> P["Latency / missed-event audit"]
```
**Build:** use a small ordinary battery-powered indicator or flashlight aimed at a nonreflective card, never at eyes; no focused beam or strobing. Put a visible clock/card next to it and record with a camera.
**Test:** capture several slow manual on/off transitions and a matched no-transition recording. Export frame indices and compare observation order. Frame quantization is at least governed by the actual frame sampling; buffering, variable frame rate and file metadata can distort elapsed time. Use original video and per-frame presentation timestamps when available. Expected: ordinary event sequence, possible missed events. The arrangement cannot measure light flight time across a tabletop or simulate quantum interference.

## R02-E — Portable clock reunion
**Energy:** E0 transport + E1 clocks. **Purpose:** compare two clock histories without confusing resets and motion effects.
```mermaid
flowchart LR
  J["Joint initial comparison"] --> A["Stationary clock"]
  J --> B["Second clock relocated normally on same level"]
  A --> K["Joint final comparison"]
  B --> K
  K --> D["Residual vs uncertainty"]
```
**Build:** same consumer products as B, inert protective case and log. Keep them together initially; move one between ordinary nearby indoor locations using normal handling, with no speed or exposure experiment.
**Test:** make an initial comparison, transport and reunite at the reference location; repeat with clocks reversed and one no-transport run. Log trip duration, height changes and temperature. Use only already available motion estimates for the relativistic calculation; do not increase speed to obtain a larger signal. The signed differential-aging prediction at walking speeds is far below consumer-clock capability. This is a handling and synchronization control, not a measured relativistic aging experiment.

## R02-F — Stationary metric digital test bench
**Energy:** E4, model variable; no physical power channel. **Purpose:** check chronology criterion and source-scale limitations.
```mermaid
flowchart LR
  Q["Prescribed q and beta"] --> M["Metric normalization"]
  M --> T["Coordinate elapsed and proper elapsed"]
  T --> P["Closure-boundary map"]
  E["Conventional E / R scale"] --> C["Compactness comparison"]
  C --> P
```
**Build:** Python, NumPy, matplotlib, supplied scripts and a computer. No physical test source.
**Test:** run the benchmark suite, confirm qβ=1 closure boundary and τ>0 on both sides, compare flat-space limit q=0. Vary q in the stated mathematical domain only. Negative coordinate time above the boundary is a property of the prescribed geometry; no laboratory q source exists.

## R02-G — Quantum paths and virtual detector
**Energy:** E4, dimensionless quantum-state simulator. **Purpose:** compare conditional interference with no-signalling marginal.
```mermaid
flowchart LR
  S["Two-qubit Bell state"] --> A["Signal phase / detector"]
  S --> B["Marker basis / outcome"]
  A --> C["Unconditional detector image"]
  A --> D["Conditional grouping"]
  B --> D
  D --> E["Fringe/anti-fringe images"]
  C --> F["Marginal-invariance check"]
  E --> F
```
**Build:** same software, no photon source or quantum hardware required. The code implements complex matrices directly, not Qiskit/cloud access.
**Test:** compare X and Z marker bases and verify trace, positivity, probability normalization, CHSH and marginal invariance. Sweep phase and overlap for image formation. The quantum plots are analytic/numerical detector probability maps; not measured images or evidence of retrocausal signaling.

## R02-H — RSVU recurrence and mass test bench
**Energy:** E4, dimensionless torus or specified constituent energy; not a device energy. **Purpose:** test exact versus approximate projected closure and a standard composite-mass calculation.
```mermaid
flowchart LR
  R["Rational / irrational winding"] --> N["Return mismatch"]
  N --> P["Tolerance vs exact-closure audit"]
  A["Two null four-momenta"] --> M["Invariant mass"]
  P --> X["RSVU hypothesis register"]
  M --> X
```
**Build:** same Python software; compare rational 3/2 and irrational sqrt(2) winding, and the two-null-momentum invariant as a known kinematic benchmark.
**Test:** measure phase mismatch after integer first-coordinate turns. Verify rational exact return and increasingly close approximate irrational recurrence; the irrational proof is mathematical, not finite-time numerical. Confirm zero mass for parallel equal null energies and maximal invariant mass at opposite directions. No measured particles or physical temporal drive involved.

## Access and next steps
The parts list intentionally has no experimental electrical field generator, power stage or destination coupling; those have no validated physics or engineering design. The [validation gates](../validation/VALIDATION.md) apply to all configurations. A good reproduction, including null outcomes, is a contribution.
