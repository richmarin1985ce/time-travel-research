# Target acquisition and state transfer
Working research note — not peer reviewed.

## Abstract
We distinguish classical description transfer, quantum teleportation and hypothetical macroscopic spatial displacement. A simulated target-lock protocol is proposed.

## Model
A lock includes target identifier, spatial frame, segmented volume, timestamp, uncertainty and destination occupancy. Require explicit selection and reject ambiguous or stale locks. Classical descriptions can be copied; unknown arbitrary quantum states cannot be perfectly cloned.

Standard qubit teleportation consumes a shared Bell pair and two classical bits. Conditional Pauli correction recovers the input state at the receiver in the ideal protocol. It does not move the original material or permit faster-than-light signaling.

## Benchmark
For a pure target state psi and reconstructed density operator rho, fidelity is <psi|rho|psi>. For a depolarized qubit rho=(1-p)|psi><psi|+pI/2, fidelity is 1-p/2. At p=0.1 the analytic fidelity is 0.95.

## Test plan
Use synthetic nonliving objects and simulated qubits. Measure segmentation intersection-over-union, false lock rate, destination collision rejection and quantum fidelity separately. A fictional mass-displacement scenario may be used as a software failure case, not as historical evidence.

## References
- Bennett et al. (1993), https://doi.org/10.1103/PhysRevLett.70.1895
- Wootters and Zurek (1982), https://doi.org/10.1038/299802a0
- Nielsen and Caves (1997), https://doi.org/10.1103/PhysRevA.55.2547
