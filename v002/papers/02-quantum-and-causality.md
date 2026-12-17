# Quantum interference, imaging and causal constraints
**Research working paper 0.02.2 | 17 December 2026 | Time Travel Associates project**

## Abstract
We derive conditional interference in a two-qubit which-path system and compare it with unconditional detector statistics. We use these results as reference tests for quantum imaging and recurrence claims. Correlations, postselection and simulated chronology violation do not demonstrate backward transmission. An executable simulator produces density-matrix and interference diagnostics with explicit provenance.

## 1. State and measurement
The signal path qubit S and marker M are prepared in (|00>+|11>)/sqrt(2). The signal reduced density matrix is I/2. In the signal interferometer let the detection state be |+φ>=(|0>+exp(iφ)|1>)/sqrt(2). Measurement on the marker in its X basis gives conditional signal states |+> and |−>, each with probability 1/2.

The conditional probabilities for the positive detector are p(D+|M+)= (1+cos φ)/2 and p(D+|M−)=(1−cos φ)/2. The signal-only distribution is half the sum: p(D+)=1/2. When the marker is measured without retaining outcomes, its local trace-preserving action leaves the reduced signal state unchanged. In the Z basis the conditional probabilities are also 1/2. Detector fringes appear only after conditional grouping; the marginal cannot transmit the later choice. This model reproduces the conceptual distinction underlying delayed-choice experiments [R10, R11], not the original optical apparatus.

## 2. Visibility and marker overlap
For normalized marker states with inner product η, tracing the marker yields a two-path density matrix with off-diagonal elements η/2 and its conjugate. In a balanced lossless interferometer the ideal visibility equals |η|. Partial distinguishability reduces visibility regardless of the timing of access to the marker. The relationship assumes coherent preparation and ideal projective readout; it is not a new physical coupling. The simulation plots a phase/overlap probability map, plus conditional and marginal curves. These are calculated detector images, not microscopy or experimental images.

## 3. Independent computational references
For the Bell state, choose A0=Z, A1=X, B0=(Z+X)/sqrt(2), B1=(Z−X)/sqrt(2). The CHSH combination E00+E01+E10−E11 equals 2sqrt(2), while each local expectation is zero. Bell tests such as Hensen et al. [R12] investigate nonclassical correlations; local settings do not create controllable faster-than-light communication. The calculation checks matrix conventions; it is not a reproduction of a laboratory Bell test.

Ringbauer et al. [R13] experimentally simulated a theoretical CTC interaction in quantum information. Such simulations reproduce mathematical predictions with a conventional apparatus, not physical passage through an actual CTC. If a future RSVU model modifies operational probabilities, it must state the state space, evolution, measurement rule, normalization, conserved quantities, consistency with no-signalling evidence, and a quantitative contrast with standard quantum theory. A numerical recurrence in a classical lattice does not supply that model.

## 4. Proposed next tests
Use the same simulation to sweep phase, distinguishability and dephasing, test state positivity, trace preservation and basis-independent marginals, and publish all raw calculated outputs. For physical data, compare independently acquired detector counts to predictions only with an appropriate professional optical facility or public dataset; the simple visible-light clock marker prototype is not a quantum experiment. A future optical or quantum-computing study should register circuit, backend, time, shots, calibration/noise model and analysis. No cloud quantum run is claimed here.

## 5. Interpretation
Time reversal of an equation or reversing a unitary gate is not reverse macroscopic elapsed time. Correlated records and retrospective sorting do not change earlier events. Require an independently randomized choice and an earlier, unconditioned outcome for a signalling test; statistical deviations need multiplicity correction and replication. Do not treat visual similarity to RSVU intersection diagrams as identification of particles or proof of time displacement.

References: [R10–R13](../references/literature.csv). [Reproduce the simulation](../computations/README.md).
