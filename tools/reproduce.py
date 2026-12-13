"""Run the original calculations in a temporary copy, not in the source archive."""
from pathlib import Path
import csv
import math
import os
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
source = root / "computations"
failed = False
with tempfile.TemporaryDirectory(prefix="rsvu-reproduce-") as tmp:
    work = Path(tmp)
    for script in source.glob("*.py"):
        shutil.copyfile(script, work / script.name)
    for script in sorted(work.glob("*.py")):
        try:
            result = subprocess.run(
                [sys.executable, str(script)], cwd=work, check=False,
                env={**os.environ, "OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1"},
                timeout=120, capture_output=True, text=True,
            )
            print(f"{script.name}: {'PASS' if result.returncode == 0 else 'FAIL'}")
            if result.returncode:
                failed = True
                print(result.stdout, result.stderr)
        except subprocess.TimeoutExpired:
            print(f"{script.name}: TIMEOUT")
            failed = True
    for archived in sorted(list(source.glob("*.csv")) + list(source.glob("*.json"))):
        regenerated = work / archived.name
        if not regenerated.exists():
            print(f"{archived.name}: NOT REGENERATED (archived only)")
        elif archived.read_bytes() == regenerated.read_bytes():
            print(f"{archived.name}: byte-identical")
        elif archived.suffix == ".csv":
            with archived.open(newline="") as a, regenerated.open(newline="") as b:
                rows_a, rows_b = list(csv.reader(a)), list(csv.reader(b))
            equal = [len(row) for row in rows_a] == [len(row) for row in rows_b]
            if equal:
                for row_a, row_b in zip(rows_a, rows_b):
                    for x, y in zip(row_a, row_b):
                        if x == y:
                            continue
                        try:
                            equal &= math.isclose(float(x), float(y), rel_tol=1e-8, abs_tol=1e-10)
                        except ValueError:
                            equal = False
            print(f"{archived.name}: {'numerical values match within tolerance' if equal else 'DIFFERS'}")
            failed |= not equal
        else:
            print(f"{archived.name}: DIFFERS")
            failed = True
raise SystemExit(int(failed))
