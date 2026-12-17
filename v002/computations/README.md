# Computational laboratory

From a clean repository checkout:
```sh
python -m venv .venv
# Activate for your platform.
python -m pip install -r v002/computations/requirements.txt
python v002/computations/run.py
```
The script writes its CSV, JSON and PNG outputs in the v0.02 directories. Use a fresh copy if preserving the original outputs. It uses NumPy and Matplotlib (no quantum hardware, network services or paid tools). The reference constants are CODATA/SI [R15]. See [run_record.json](run_record.json) for environment versions, expected values, tolerances and pass counts. The tests are internally implemented mathematical consistency checks, not independent validation.

## Generated figures
### Prescribed stationary metric
![Calculated chronological boundary map](../figures/metric.png)
The black line marks qβ=1 for a spatial circle in an assumed metric. Blue indicates negative coordinate interval in this stipulated geometry; the proper time remains positive. q is not a measured or controllable laboratory variable.

### Quantum virtual detector
![Calculated quantum interference and detector probability](../figures/quantum.png)
The conditional fringes sum to a flat unconditional probability. The right panel varies marker-state overlap. These are calculated probabilities from a quantum-state model, not detector photographs.

### Recurrence and invariant mass
![Mathematical closure and mass benchmarks](../figures/recurrence_mass.png)
A rational flow returns exactly; irrational winding can approach closure without returning. The mass diagram is the standard two-null-momentum invariant, not a fitted particle spectrum.

## Data
- [relativity.csv](relativity.csv) and [source_scale.csv](source_scale.csv): weak-field clock prediction and ordinary-energy compactness comparison.
- [metric.csv](metric.csv): conditional metric sweep.
- [quantum.csv](quantum.csv) and [quantum_image.csv](quantum_image.csv): ideal conditional and marginal probabilities.
- [recurrence.csv](recurrence.csv) and [mass.csv](mass.csv): model recurrence mismatch and dimensionless invariant mass.
- [run_record.json](run_record.json): test results, dependencies and explicit nonexperimental provenance.

Archived main-repository computations are unchanged. The source feasibility comparison is explanatory, not a power requirement or hardware design. No physical runs are represented. The small mismatch of irrational winding cannot prove exact closure.
