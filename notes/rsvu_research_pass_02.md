# RSVU research pass 02 — 3 December 2026

Target: Foundations of Physics, original research, subscription route. Working note, not submission-ready or peer reviewed.

## Conventions and premises
Signature (-+++), T=ct, proper-length parameter s=c tau. The RSVU fundamental vector is an intrinsically oriented one-dimensional trajectory. Mandatory closure and nonzero intrinsic mass are hypotheses. A smooth projection X(s) into spacetime need not be injective. Closure of a projection is distinct from closure of a full dynamical state. The proper time of a timelike projection can be increasing even on a closed timelike curve, but is not then a globally single-valued time function on spacetime.

## Stationary displacement
For g=-N^2(dT+A)^2+h, N>0, h positive definite, future orientation relative to partial_T requires dT+A>0. Hence Delta T= integral sqrt(ds^2+h(dx,dx))/N - integral A. For spatial loops C the circulation is unchanged by T->T+psi(x), A->A-dpsi for smooth single-valued psi. A negative Delta T on a spatial loop, together with a future-directed stationary waiting segment, forms a CTC. Conversely any CTC projects to a loop with circulation greater than its optical length integral sqrt(h(dx,dx))/N. Any piecewise smooth regular spatial loop with this strict inequality can be lifted to a future timelike curve with Delta T<0 by choosing sufficiently small positive ds/dl; append waiting to close. This is a stationary chronology criterion, not a new fundamental law. A global temporal function rules out full spacetime closure.

## Radial obstruction (symbolically checked)
Metric g=-N(r)^2(dT+f(r)dphi)^2+dr^2+L(r)^2 dphi^2+Z(r)^2 dz^2, phi periodic. On a smooth radial interval N,L,Z>0. Define a=N'/N, b=L'/L, d=Z'/Z, w=N f'/L, q=N f/L. In the orthonormal frame, k_e=e_0+e e_phi, e=+/-1. Define H_e=a-b+e w and I_e=NLZ exp(e integral w dr). Direct curvature computation yields R(k_e,k_e)=H_e'+(a+b+d+e w)H_e=(I_e H_e)'/I_e.

Proposition: if a bounded component of e q>1 has two regular finite radial endpoints, the NEC cannot hold throughout that component. Proof: y=e q-1 obeys y'=(a-b)y+H_e. Thus J y has derivative J H_e, where J=exp(-integral(a-b)dr)>0. J y is zero at the endpoints and strictly positive inside. By the mean value theorem H_e is positive at an interior point and negative at a later point. Under Einstein equations (including a cosmological constant), NEC requires R(k_e,k_e)>=0, which makes I_e H_e nondecreasing; contradiction. This proof handles degenerate boundary crossings. It does not apply to arbitrary nonstationary or non-axisymmetric geometry or to regions extending to singular boundaries. Compare closely related results in Raeymaekers arXiv:1106.5098 and Hawking DOI:10.1103/PhysRevD.46.603; novelty not established.

## Geodesic calculation
With dimensionless lengths, conserved E=N gamma and ell=L gamma beta-E f on a circular orbit. V=1+(ell+E f)^2/L^2-E^2/N^2. Radial equation rdot^2+V=0 for z constant. V'=2 gamma^2(a+beta w-beta^2 b) at orbit, taking derivatives at fixed E and ell. Stable radial equilibrium requires V''>0. Example N=Z=1, L=r, f=r^2 exp(1-r^2)[3/2+2/5(r^2-1)+31/40(r^2-1)^2]. At r=1 and beta=4/5: V=V'=0, V''=40/9. Numerical perturbed orbit with fixed ell and adjusted E spans [0.9989931566,1.001] over 100 proper-length units. Delta t=-5.23961255 ns at scale 1 m. q>1 between approximately 0.2106693 and 1.9727950; azimuthal null curvature becomes negative. Radial stability alone is not full stability and the profile is not a sourced physical solution.

## Closure and mass
Autonomous locally Lipschitz flow on full state space: if y(s+T)=y(s), uniqueness implies subsequent periodicity. Projected closure X(s+T)=X(s) need not imply full-state closure, allowing different future projected paths. Compactness alone cannot enforce exact return: theta=(s,sqrt(2)s) mod 2pi is an irrational torus flow. A candidate closure-enforcing model is a phase theta in S^1 with dtheta/ds=omega(theta)>0, continuous and bounded away from zero: return time integral_0^{2pi} dtheta/omega(theta) is finite. This assumes a circle topology and does not derive it from RSVU or determine changing geometry between cycles.

For a massive timelike trajectory, P=m U and g(U,U)=-c^2 give g(P,P)=-m^2 c^2. This is compatible with positive proper-time orientation, but not a locally lightlike massive trajectory. The action -mc integral ds yields geodesic motion, not universal closure or emergent masses. A C1 curve in 4D has 4D measure zero (countable union of Lipschitz compact segments); if RSVU claims it literally covers an open four-dimensional region, an additional construction is required. Density, emergence, projection, and exact coverage are distinct.

## Coupling and next barriers
Ordinary binding and geodesic deviation describe neighboring matter moving together only approximately, with tidal stress. An additional RSVU interaction must specify a covariant action, sources, conservation, an initial-value or boundary-value prescription, and measurable deviations from GR. No validated source or displacement mechanism exists here. Do not infer a physical prototype from the test metrics.

## Reproduction
Run rsvu_general_metric.py and rsvu_closure_tests.py with Python, SymPy, NumPy, SciPy. Earlier scripts rsvu_metric_check.py and rsvu_numerical_check.py supply the restricted metric checks. Scripts are symbolic/numerical checks, not formal proof assistant certificates. The private toolkit has not been modified.

## Publication
https://link.springer.com/journal/10701/submission-guidelines — abstract 150–250 words, 4–6 keywords, editable LaTeX and compiled PDF recommended, declarations including competing interests and data availability. Document generative AI assistance in Methods; human author must verify and take responsibility. No journal submission yet. Verify overlap with stationary causality literature and independent derivations before claiming new results.
