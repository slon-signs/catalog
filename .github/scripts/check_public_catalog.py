"""SLON public catalog guard.

Checks every products.csv in the repo before it is accepted as public data.
Fails (red X on GitHub + email to the owners) if anything private slips in.
Rules: see Z8100-SLON Public Website Data / 00_RULES_READ_FIRST.
"""
import csv
import pathlib
import re
import sys

ALLOWED_HEADER = ["Product Code", "Name", "Category", "Description",
                  "Picture", "Installation", "Type", "Status"]
ALLOWED_URL = "https://slon-signs.github.io/"
PICTURE_RE = re.compile(r"^https://slon-signs\.github\.io/catalog/products-img/[A-Za-z0-9_-]+\.png$")
FORBIDDEN = re.compile(
    r"docs\.google|drive\.google|firebase|appspot|moonsign|\$|unit cost|cost price|our cost"
    r"|\bco[uû]ts?\b|\bprix\b|price list|\bmargins?\b|\bmarge\b|markup|supplier|fournisseur"
    r"|\bvendor|spreadsheet|quotespec|\bsfq\b|materials:|machines:|notes:|finishing:",
    re.IGNORECASE)
URL_RE = re.compile(r"https?://[^\s,\"]+|www\.[^\s,\"]+", re.IGNORECASE)


def check(path):
    problems = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = [r for r in csv.reader(f) if any(c.strip() for c in r)]
    if not rows:
        return [f"{path}: file is empty"]
    if rows[0] != ALLOWED_HEADER:
        problems.append(f"{path}: columns must be exactly {ALLOWED_HEADER}, found {rows[0]}")
        return problems
    for n, row in enumerate(rows[1:], start=2):
        if len(row) != len(ALLOWED_HEADER):
            problems.append(f"{path} row {n}: {len(row)} cells, expected {len(ALLOWED_HEADER)}")
            continue
        for col, value in zip(ALLOWED_HEADER, row):
            m = FORBIDDEN.search(value)
            if m:
                problems.append(f"{path} row {n} [{col}]: forbidden text '{m.group(0)}'")
            for url in URL_RE.findall(value):
                if not url.startswith(ALLOWED_URL):
                    problems.append(f"{path} row {n} [{col}]: outside link {url}")
        status, picture = row[7], row[4]
        if status != "Active":
            problems.append(f"{path} row {n}: Status is '{status}' (only Active products may be public)")
        if picture and not PICTURE_RE.match(picture):
            problems.append(f"{path} row {n}: Picture must be {ALLOWED_URL}catalog/products-img/CODE.png")
    return problems


def main():
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    files = [p for p in root.rglob("*.csv") if "node_modules" not in p.parts]
    if not files:
        print("No CSV files found - nothing to check.")
        return 0
    problems = []
    for p in files:
        found = check(p)
        problems += found
        print(f"{'FAIL' if found else 'OK  '} {p}")
    if problems:
        print("\nPRIVATE OR INVALID DATA FOUND - fix before publishing:")
        for line in problems:
            print(" -", line)
        return 1
    print("\nAll catalog files passed the public-data check.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
