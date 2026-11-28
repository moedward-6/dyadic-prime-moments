"""Compare both TeX tables and reproduce their inexpensive rows."""
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parent


def read_table(filename):
    source = (ROOT / filename).read_text(encoding="utf-8")
    rows = re.findall(r"(?m)^(\d+) & \$([+-]\d\.\d{6})\$ & \$([+-]\d\.\d{6})\$ \\\\", source)
    values = {int(k): (delta, residual) for k, delta, residual in rows}
    if len(rows) != 15 or list(values) != list(range(10, 25)):
        raise ValueError(f"Expected one ordered row for each k=10..24 in {filename}")
    return values


def main():
    sources = [(ROOT / name).read_text(encoding="utf-8")
               for name in ("two-windows.tex", "two-windows-en.tex")]
    structure = r"\\label\{[^}]+\}|\\begin\{(?:lemma|theorem|question)\}"
    if re.findall(structure, sources[0]) != re.findall(structure, sources[1]):
        raise ValueError("The editions differ in labels or theorem structure.")
    expected = read_table("two-windows-en.tex")
    if read_table("two-windows.tex") != expected:
        raise ValueError("The English and Chinese tables differ.")
    output = subprocess.check_output(
        [sys.executable, "-O", str(ROOT / "verify_window_parity.py"), *map(str, range(10, 16))],
        text=True,
    ).splitlines()
    fields = output[0].split()
    cases = set()
    for line in output[1:]:
        row = dict(zip(fields, line.split(), strict=True))
        k = int(row["k"])
        result = tuple(f"{float(row[field]):+.6f}" for field in ("delta_V", "real_minus_model"))
        if result != expected[k]:
            raise ValueError(f"k={k}: computed {result}, table gives {expected[k]}")
        cases.add(k)
    if cases != set(range(10, 16)):
        raise ValueError("Did not reproduce all six requested rows.")
    print("Both tables agree. Six arithmetic differences and residuals reproduced.")


if __name__ == "__main__":
    main()
