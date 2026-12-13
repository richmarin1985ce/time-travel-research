# Reproducing archived symbolic and numerical calculations

A clean execution pass was performed on December 12, 2026, in separate copies of the archived scripts, with Python 3.12 and the dependency versions in [requirements.txt](../requirements.txt). Original saved outputs in the archive were not overwritten.

## Reproduce

Install dependencies in an isolated Python environment and copy the computations folder into a separate working directory before running scripts, because some write CSV or JSON files next to themselves. For example, from the repository root:

```sh
python -m venv .venv
# Activate the environment for your platform.
python -m pip install -r requirements.txt
python tools/reproduce.py
python tools/verify_manifest.py
```

The runner uses a temporary directory; it preserves the archived source and data.

## Verification record

All 15 computational scripts under `computations/` exited successfully in the execution pass:

- stationary and restricted metrics, numerical geodesic checks, closure tests;
- coefficient dynamics, deep recurrence, intersections and primitive interactions;
- quantum recurrence, prime-phase test, polarity and vertex tests;
- paired-mode toy model and recursive dynamics.

Of 13 regenerated archived output files, 12 were byte-identical. The remaining file, `rsvu_prime_phase_results.csv`, differed only in four floating-point fields (maximum absolute difference approximately 1.12e-16). The original `rsvu_exact_recurrence_intersections.csv` is preserved but no script in this collection regenerated it.

These checks establish execution and reproducibility in this environment. They do not independently certify the mathematics, novelty, physical applicability, a proposed interaction law, or a time-displacement device. Some plots and data are generated illustrations or assumed model outputs, not laboratory measurements. No external peer review is claimed.
