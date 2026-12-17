# Checkpoint data, simulated modes and validation

## Checkpoint schema v1
Each SQLite checkpoint has a unique ID, canonical JSON payload and SHA-256 digest. The digest detects unintended corruption, not intentional rewriting or authentication. Fields: observed UTC label, nonnegative logical simulation seconds, geodetic position, ECEF velocity, unit quaternion, position uncertainty (meters), frame, source and schema. The schema permits ordinary-sensor provenance for conventional calculations; simulation requires a synthetic anchor. Duplicate IDs are rejected. SQLite transactions preserve each insert, and persisted events are ordered by integer sequence. Do not commit private location logs or populated measurement databases.

## Destination mode
Compare current and target records in a common WGS 84 frame. Return local vector, Euclidean chord distance, time-label and logical offsets, uncertainty assumption and physical destination unknown. The result is not guidance for a real temporal route.

## TB-01 buffer mode
A session begins at a synthetic checkpoint with two distinct synthetic participants, empty memory labels and a zero arbitrary recovery variable. Advance positive logical and elapsed time; add synthetic event labels. Two fresh approvals are required for each modeled reset. Advancing time clears approvals, withdrawal removes approval, Cancel latches the session closed. Full rollback clears synthetic labels; selective rollback retains labels and resets the arbitrary state variable. This is a programmed assumption, not a biological state model. Consent is not restored by rollback. Events disclose original logical time, reset time, cumulative simulation time, memory labels and no physical activation. Session state is in memory; on restart a new session may be created, but never resumes prior approvals. No physical controls or actual participant data are connected.

## Self-coexistence mode
Represent earlier and later modeled segments as two stationary spheres of defined radii in the same ENU chart over the same half-open logical interval [start,end). For overlapping intervals, test whether Euclidean separation is at most the sum of radii plus a nonnegative margin. Tangency counts as overlap. Separate modeled spheres are not evidence that a second body could exist, a destination is empty, or a worldline is causally consistent. The model does not compute continuous trajectories, stress-energy, worldline uniqueness, identity conservation, or earlier-time observations.

There is no physical activation path. Hypothetical displacement, reconstruction and chronology conditions are unresolved. The model intentionally does not designate any result as safe for human use.

## Failure model
- Naive timestamps, duplicate IDs, invalid geometry, nonfinite values, bad checksums and unknown database versions fail.
- Missing or revoked authorization prevents requests; cancellation is session-local and latched.
- Sensor provenance must be explicit; synthetic data never become physical evidence.
- Real-world uncertainty and occupancy remain unknown even if the simplified model reports separation.
- SHA-256 integrity is not signature validation; this is not a tamper-resistant or safety-critical controller.
