# Evidence, validation and attestation

## Gold-standard reference hierarchy
**Reference methods, not project certification:** ISO/IEC 17025:2017 is a laboratory competence and accreditation framework. JCGM GUM provides measurement uncertainty guidance; VIM defines metrological concepts; NIST SP 1065 provides frequency stability analysis guidance. Use traceable calibrations with documented uncertainty (traceability is a property of the result), and external laboratory accreditation within the relevant scope where appropriate. For discrimination of physical models, reproduce established results for special and general relativity and quantum measurement. See [benchmark register](benchmarks.csv) and [bibliography](../references/literature.csv).

## Gate table
| Gate | Requirement | Current v0.02 status |
|---|---|---|
| G0 | Complete public protocol, version, inputs and limits | Published draft |
| G1 | Numerical analytic controls; scripts, tolerances, hashes | See generated run and tests |
| G2 | Independently reproduced calculations | Pending, not certified |
| G3 | Bench instrumentation characterized, traceability and uncertainty budget fit for intended signal | Pending |
| G4 | Preregistered randomized blinded physical runs with raw data | Not performed |
| G5 | Independent laboratory replication and expert review | Pending |
| G6 | Applicable accreditation/certification issued by named organization, scope and dates | None |

G1 never substitutes for G3–G6. Digital checks are not signatures from an accreditation body. The supplied [attestation template](replication_template.json) defaults to no approval; a real reviewer records artifact hash, role, method, finding, scope, conflicts, date and issuer where applicable.

## Measurement plan
Define measurand, units, instrument IDs, calibration date, environmental limits and minimum distinguishable effect in advance. Use a common-clock or simultaneous-observation control for synchronization. Characterize resolution, drift and relative frequency stability before using differences. Preserve original files with timestamps and checksum; record clock resets, packet delay, temperature, transport and camera gaps.

Use separate baseline/calibration and test data. Register sample count according to precision and independent pilot noise (not arbitrary trial totals), randomization seed, exact analysis, stopping rule and exclusions. For paired comparisons use a predeclared difference of each test and matched baseline under the same observation method. Evaluate the mean difference and uncertainty; correlated noise requires an appropriate covariance or time-series model. Do not assume each clock frame is independent. Analyze Allan deviation over suitable sampling intervals for stability, not a substitute for calibration.

For a measurement model y=f(x), propagate independent input standard uncertainties u_i with sensitivity coefficients c_i, u_c=sqrt(sum((c_i u_i)^2)), only when independence and linearization are justified. Otherwise include covariance terms or Monte Carlo. State coverage factor and distribution before computing expanded uncertainty U=k u_c; k=2 is not automatically exactly 95% coverage. The blank uncertainty sheet distinguishes resolution, drift, synchronization, temperature, transport and analysis.

A valid timing measurement needs an uncertainty small relative to the predicted effect. A null outcome bounds only a specified model at tested parameters and sensitivity. Statistical significance is not sufficient to infer chronology violation; investigate conventional causes, protocol leakage, hardware faults and false positives.

## Claim policy
- **Established external benchmark:** conventional physical result with a literature link.
- **Calculated:** deterministic result under stated inputs and model.
- **Synthetic:** simulated observations with declared seed/noise.
- **Measured:** original calibrated instrument output, never a generated plot.
- **Independently reproduced:** externally documented run of the same stated scope.
- **Certified/accredited:** actual issuer, certificate ID and scope verifiable at origin. No self-issued “certified time machine” documents.

A backward arrival claim would need two causally ordered events on a common reference worldline, continuous independent tracking of identity and route, robust controls and external verification. A synchronized clock offset alone, quantum conditional fringe or software CTC is insufficient.

## Safety and reporting
Use only passive fixtures and ordinary commercial measurement products in their intended use. Do not attempt exotic-matter generation, pulsed/high power, high voltage, modified mains, concentrated energy, strong fields, biological exposure or scale-up. Stop if products show damage, overheating, malfunction or unsafe placement. The release contains no validated operating parameters or certified experimental apparatus.

Submit completed logs, raw data hashes, code version, uncertainties, controls, negative outcomes, missing evidence and reviewer disclosures. Keep personal data out of public uploads. Never replace raw observations with cleaned values.
