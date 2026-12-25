#!/usr/bin/env python3
"""Verify the individual-file representation against the exact v1.1 archive."""
import argparse
import hashlib
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import subprocess
import zipfile

EXPECTED_SHA = "18eaaf83f70d4253875365042943e7562de20642dce74781f071ced1f03a9c93"
EXPECTED_COUNT = 2145

def digest(stream):
    h = hashlib.sha256()
    for block in iter(lambda: stream.read(1024 * 1024), b""):
        h.update(block)
    return h.hexdigest()

def check(condition, message):
    if not condition:
        raise SystemExit(message)

def inventory(archive):
    items = {}
    for member in archive.infolist():
        if member.is_dir():
            continue
        name = member.filename
        p = PurePosixPath(name)
        check(not p.is_absolute() and ".." not in p.parts and "\\" not in name
              and str(p) == name and not p.parts[0].endswith(":"),
              "Unsafe archive path: " + name)
        check(not stat.S_ISLNK(member.external_attr >> 16), "Symlink in archive: " + name)
        check(name not in items, "Duplicate archive path: " + name)
        with archive.open(member) as f:
            items[name] = digest(f)
    check(len(items) == EXPECTED_COUNT, "Unexpected archive file count")
    return items

def verify_tree(root, expected):
    check(root.is_dir() and not root.is_symlink(), "Missing or unsafe evidence directory")
    actual = set()
    for path in root.rglob("*"):
        check(not path.is_symlink(), f"Unexpected symlink: {path}")
        if path.is_file():
            actual.add(path.relative_to(root).as_posix())
        else:
            check(path.is_dir(), f"Unexpected special file: {path}")
    check(actual == set(expected), f"Missing: {sorted(set(expected)-actual)[:10]}; extras: {sorted(actual-set(expected))[:10]}")
    for name, sha in expected.items():
        with (root/name).open("rb") as f:
            check(digest(f) == sha, "File mismatch: " + name)

def verify_git(repo, ref, expected):
    out = subprocess.check_output(["git", "-C", str(repo), "ls-tree", "-r", "-z", ref, "--", "evidence/"])
    entries = {}
    for entry in out.split(b"\0"):
        if not entry:
            continue
        info, name = entry.split(b"\t", 1)
        mode, kind, oid = info.decode().split()
        path = name.decode("utf-8")
        check(kind == "blob" and mode in ("100644", "100755"), "Non-regular Git file: " + path)
        entries[path.removeprefix("evidence/")] = oid
    check(set(entries) == set(expected), "Git tree evidence file set differs from archive")
    with subprocess.Popen(["git", "-C", str(repo), "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE) as proc:
        for name, oid in entries.items():
            proc.stdin.write((oid + "\n").encode())
            proc.stdin.flush()
            header = proc.stdout.readline().decode().strip().split()
            check(len(header) == 3 and header[1] == "blob", "Invalid Git blob: " + name)
            remaining = int(header[2]); h = hashlib.sha256()
            while remaining:
                chunk = proc.stdout.read(min(remaining, 1024*1024))
                check(bool(chunk), "Truncated Git blob: " + name)
                h.update(chunk); remaining -= len(chunk)
            check(proc.stdout.read(1) == b"\n" and h.hexdigest() == expected[name], "Git byte mismatch: " + name)
        proc.stdin.close()
        proc.wait()
        check(proc.returncode == 0, "Git verification failed")
    print(f"PASS: Git tree {ref} contains {len(entries)} exact archive files.")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", required=True, type=Path)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--prepare", action="store_true", help="Extract only to a new evidence directory, or verify existing contents.")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--git-ref", help="Verify stored Git object bytes at a commit/tag/tree")
    group.add_argument("--git-index", action="store_true", help="Verify the entire staged evidence directory")
    args = parser.parse_args()
    root = args.repo.resolve() / "evidence"
    with args.package.open("rb") as f:
        check(digest(f) == EXPECTED_SHA, "Archive SHA-256 mismatch")
    with zipfile.ZipFile(args.package) as archive:
        expected = inventory(archive)
        if args.prepare and not root.exists():
            check(not root.is_symlink(), "Unsafe evidence directory")
            root.mkdir()
            try:
                for name in expected:
                    file_path = root / name
                    file_path.parent.mkdir(parents=True, exist_ok=True)
                    with archive.open(name) as src, file_path.open("xb") as dst:
                        shutil.copyfileobj(src, dst)
                verify_tree(root, expected)
            except BaseException:
                shutil.rmtree(root)
                raise
        else:
            verify_tree(root, expected)
    print(f"PASS: archive SHA-256 and all {len(expected)} individual files match.")
    ref = args.git_ref
    if args.git_index:
        ref = subprocess.check_output(["git", "-C", str(args.repo), "write-tree"], text=True).strip()
    if ref:
        verify_git(args.repo, ref, expected)

if __name__ == "__main__":
    main()
