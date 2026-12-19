#!/usr/bin/env python3
"""Stage verified source notebooks at their original project-relative execution paths."""
import argparse
import csv
import hashlib
from pathlib import Path, PurePosixPath

REPOSITORY = Path(__file__).resolve().parents[1]
PROVENANCE = REPOSITORY / "docs" / "notebook_source_provenance.csv"


def relative_path(value, prefix):
    p = PurePosixPath(value)
    if p.is_absolute() or ".." in p.parts or not p.parts or p.parts[0] != prefix:
        raise ValueError(f"Unexpected path: {value}")
    if chr(92) in value or p.suffix != ".ipynb":
        raise ValueError(f"Unexpected notebook path: {value}")
    return Path(*p.parts)


def prepare(root):
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Project root must be an existing directory.")
    with PROVENANCE.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    sources, destinations, staged = set(), set(), []
    for row in rows:
        src = REPOSITORY / relative_path(row["distributed_notebook_path"], "notebooks")
        dst = root / relative_path(row["project_notebook_path"], "03_Notebooks")
        if src in sources or dst in destinations:
            raise ValueError("Duplicate notebook mapping.")
        sources.add(src)
        destinations.add(dst)
        if not src.resolve().is_relative_to(REPOSITORY) or not dst.resolve().is_relative_to(root):
            raise ValueError("Notebook path escapes its base directory.")
        data = src.read_bytes()
        if hashlib.sha256(data).hexdigest() != row["distributed_file_sha256"]:
            raise ValueError(f"Distributed notebook hash mismatch: {src.name}")
        if dst.exists() and (not dst.is_file() or dst.read_bytes() != data):
            raise FileExistsError(f"Refusing to overwrite a different file: {dst}")
        staged.append((dst, data))
    # Validate every source and destination before creating any file.
    count = 0
    for dst, data in staged:
        if not dst.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            with dst.open("xb") as stream:
                stream.write(data)
            count += 1
    return len(staged), count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_root", type=Path, help="Existing extracted evidence directory")
    args = parser.parse_args()
    total, created = prepare(args.project_root)
    print(f"Verified {total} notebooks; created {created}; {total-created} already identical.")


if __name__ == "__main__":
    main()
