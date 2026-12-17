# Chronology, source feasibility and the C101 research question
**Research working paper 0.02.1 | 17 December 2026 | Time Travel Associates project**

## Abstract
We distinguish elapsed proper time, relative clock offsets and closed timelike curves (CTCs). A conditional stationary-metric criterion from the RSVU archive is developed into benchmarkable predictions. The source of a chronology-violating geometry remains unspecified; ordinary electrical energy and field patterns cannot be identified with a spacetime geometry without a consistent field equation. We propose a hierarchy of controls and independent metrology rather than assigning an operating energy to an unvalidated device.

## 1. Operational definitions
The elapsed proper time along a timelike worldline is positive in its physical orientation. Differential aging compares two timelike routes reunited at two events. A negative coordinate difference between spatially separated events can be coordinate-dependent. A meaningful backward-arrival claim compares two events along the **same independently observed timelike reference worldline**, with a demonstrated causal connection of the identified payload from departure to arrival. A display clock resetting, a delayed network message or a phase shift does not meet this definition.

In flat spacetime for inertial motion, dτ/dt = sqrt(1−v²/c²), not a negative rate. In a weak stationary gravitational field with potential Φ and low speed v, dτ/dt ≈ 1 + Φ/c² − v²/(2c²). Hence upper minus lower stationary clock fractional rate is approximately g Δh/c². For 1 m separation near Earth, the expected magnitude is about 1.09e−16, equivalent to 9.43 ps over one day. Ordinary wristwatches, phones and consumer quartz oscillators cannot resolve this by a simple room-scale comparison. The same expression yields about 1.09e−19 at 1 mm, an optical-reference regime reported by Bothwell et al. [R03]. Chou et al. [R04] and satellite clock models [R05] give other conventional reference tests.

## 2. Conditional stationary geometry
Adopt signature (−,+,+,+), T=ct, stationary lapse N>0, positive spatial metric h and one-form A:
g = −N²(dT + A)² + h.
For a future-oriented timelike curve with proper length s=cτ, normalization gives
dT + A = sqrt(ds² + h(dx,dx))/N.
Integrating a regular closed spatial path C yields
ΔT = integral_C sqrt(ds² + h(dx,dx))/N − integral_C A.
Under a single-valued gauge T→T+ψ, A→A−dψ, the circulation remains unchanged. A timelike lift with ΔT<0 exists if the circulation strictly exceeds the optical arclength integral_C sqrt(h(dx,dx))/N. Necessity follows because ds²>0; sufficiency follows by continuity as ds/dl→0 positively. A subsequent stationary future-directed waiting segment would close the spacetime path under the assumed global geometry. The criterion is within the stationary ansatz and is not a source-construction theorem. Compare Gödel [R01] and stationary Randers geometry [R06].

For the illustrative metric g=−(dT+H dφ)² + dr² + D²dφ² + dz², q=H/D, a positive local tangential speed β=v/c gives, for one spatial circuit at fixed r,z:
Δt = (2πD/c)(1/β−q), Δτ = (2πD/c)sqrt(1−β²)/β.
Thus qβ=1 is coordinate closure, qβ>1 yields negative Δt, while Δτ remains positive. The plotted map in this release is a parameter study in a **prescribed** metric; neither D nor q is a hardware knob. With Gödel's hyperbolic profile q=(2ω/k)tanh(kr/2), the original case k²=2ω² limits q<sqrt(2). A prescribed curve need not be a geodesic or dynamically accessible.

## 3. Localized chronology and missing sources
In the archive's smooth stationary cylindrical ansatz, N,L,Z>0, write g=−N²(dT+f dφ)²+dr²+L²dφ²+Z²dz². Define q=Nf/L, a=N'/N, b=L'/L, d=Z'/Z, w=N f'/L and H_e=a−b+e w for e=±1. The archive's curvature result R(k_e,k_e)=(I_e H_e)'/I_e uses I_e=NLZ exp(e∫w dr). If a bounded interval where e q>1 has two regular finite endpoints, y=e q−1 satisfies y'=(a−b)y+H_e. For positive J=exp(−∫(a−b)dr), Jy is positive inside and zero at the endpoints. The mean value theorem requires a positive H_e followed by a negative H_e. Null convergence would make I_e H_e nondecreasing, a contradiction. Thus, **conditional on the asserted curvature identity**, the null energy condition cannot hold everywhere in that bounded region under the Einstein field equations. Independent symbolic derivation, sign audit and domain checks remain necessary. Related restrictions appear in Raeymaekers [R07] and Hawking [R08]. Frolov et al. [R09] analyze hypothetical wormholes with exotic sourcing; mathematical solutions do not establish realizable laboratory systems.

## 4. An energy ledger, not an engineering prescription
For conventional systems, E_in + E_external = ΔU + E_out + dissipated heat (define boundary and signs). Electrical input, mechanically stored energy, radiation and instrument load are ordinary channels. A proposed nonstandard source must specify a covariant stress-energy tensor, conservation, boundary conditions, stability and a quantitative observable. The metric alone determines what geometry was assumed, not how much apparatus energy generates it.

For a conventional localized energy E, the equivalent mass is E/c². A compactness comparison 2GE/(c⁴R) for an isolated, approximately spherical source of characteristic radius R illustrates scale. It does not hold as an engineering recipe for arbitrary fields. For E=1 J and R=0.1 m it is about 1.65e−43. Even a 1 MJ comparison gives only about 1.65e−37; this is not a target energy or a requirement for C101. Ordinary stress-energy cannot simply be replaced by an arbitrary negative mass term. An electromagnetic field null is not a singularity.

The previously described conceptual stages can be registered without implying implementation:
- Initiation: hypothesized change of local geometry; no established coupling or energy law.
- Transit: hypothesized change of endpoint relationship; no source solution.
- Assistance/capture: hypothetical destination interaction; no identified external energy reservoir, work transfer, or arrival controller.
- Payload coupling: hypothesis that neighboring matter follows a shared displacement; ordinary electrical contact is not evidence.

Track electrical and thermal input only if using ordinary rated instruments; no mechanism has been derived that maps this input to q or to a negative arrival time. No high-field path is proposed.

## 5. Discriminating experimental model
Use the conventional null m0: relative clock residual = initial synchronization offset + linear drift + temperature response + transport correction + measurement noise. A future alternative m1 must predict a signed additional term with units, dependence and range fixed before data inspection. Fit baseline terms using calibration periods only. Randomize and blind condition labels, retain all raw observations and report expanded uncertainty plus sensitivity. A residual is an anomaly pending replication and explanation, not evidence of earlier arrival. The [validation workflow](../validation/VALIDATION.md) sets a tiered evidence rule.

## 6. Limitations and next derivations
No sourced stationary or nonstationary solution for C101, no coupling model, no empirical chronology violation and no forecast power requirement are established. Next theoretical milestones are independent curvature derivation, a physically admissible Tμν, initial/boundary conditions, stability and a falsifiable measurement. Do not escalate experimental hardware based on these conditional equations.

References: [R01, R03–R09, R15–R18](../references/literature.csv). Source equations and archive notes: [unified RSVU draft](../../notes/RSVU_Unified_Research.md). Computations and figures in this release are checks of assumptions or textbook limits, not observations.
