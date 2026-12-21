# Selective state restoration and reversible dynamics
Working research note — not peer reviewed.

## Abstract
We distinguish inversion of known dynamics from restoration using stored classical checkpoints. A selective rollback operator is proposed for simulation, with explicit treatment of correlations crossing the restored boundary.

## Model
Let a classical state be (A,B), where A is restored and B is protected. The map R(A_t,B_t)=(A_0,B_t) is generally many-to-one, not a reversible physical operation. For a closed quantum system U=exp(-iHt/hbar), U†U=I; applying the inverse requires control of the relevant degrees of freedom. A subsystem interacting with an environment cannot generally be reversed by acting locally alone.

## Benchmark
Use a two-bit reversible controlled-NOT: (a,b) -> (a,b XOR a). Applying twice restores all four inputs. In contrast, restoring only a to zero maps (0,b) and (1,b) to the same output. This is an analytic counterexample to universal selective reversibility.
At 300 K, ideal isothermal erasure of one unbiased bit has a Landauer bound kBT ln 2 = 2.87e-21 J. This is not the energy cost of reversing history.

## Test plan
Compare full inverse, checkpoint rollback and protected-subsystem rollback. Measure exact state recovery, boundary invariant violations and storage overhead. Reject any claimed universal reversal when distinct inputs collapse to the same output without retained information.

## References
- Bennett (1973), https://doi.org/10.1147/rd.176.0525
- Landauer (1961), https://doi.org/10.1147/rd.53.0183
- Nielsen and Caves (1997), https://doi.org/10.1103/PhysRevA.55.2547
