"""Verify SHA-256 and size of every preserved source file."""
from pathlib import Path
import csv
import hashlib
import sys

root = Path(__file__).resolve().parents[1]
errors = []
with (root / "SOURCE_MANIFEST.tsv").open(encoding="utf-8", newline="") as handle:
    entries = list(csv.DictReader(handle, delimiter="\t"))
for entry in entries:
    path = root / entry["repository_path"]
    if not path.is_file():
        errors.append(f"Missing: {path.relative_to(root)}")
        continue
    payload = path.read_bytes()
    if hashlib.sha256(payload).hexdigest() != entry["sha256"] or len(payload) != int(entry["bytes"]):
        errors.append(f"Mismatch: {path.relative_to(root)}")
if errors:
    print("\n".join(errors), file=sys.stderr)
    raise SystemExit(1)
print(f"Verified {len(entries)} archived source and extract files.")
