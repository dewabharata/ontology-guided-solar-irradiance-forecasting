#!/usr/bin/env python3
"""Verify the companion evidence archive without extracting or loading model weights."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import zipfile

EXPECTED_SHA256 = '85f91a8e402d598699b0751e49834cdeb973bab53027c6fddaaf9f1b67a9567b'
INVENTORY = 'ZENODO_RELEASE_FILE_INVENTORY.csv'

def digest(stream):
    h = hashlib.sha256()
    size = 0
    for block in iter(lambda: stream.read(1024 * 1024), b''):
        h.update(block)
        size += len(block)
    return h.hexdigest(), size

def verify(path):
    with path.open('rb') as stream:
        archive_hash, archive_bytes = digest(stream)
    if archive_hash != EXPECTED_SHA256:
        raise ValueError('Evidence archive SHA-256 does not match the expected release.')
    with zipfile.ZipFile(path) as archive:
        rows = list(csv.DictReader(io.StringIO(archive.read(INVENTORY).decode('utf-8'))))
        names = [r['relative_path'] for r in rows]
        if len(names) != len(set(names)) or len(archive.namelist()) != len(set(archive.namelist())):
            raise ValueError('Duplicate archive members.')
        if len(names) != 2155 or set(archive.namelist()) != set(names) | {INVENTORY}:
            raise ValueError('Archive member inventory differs from the expected release.')
        for row in rows:
            name = row['relative_path']
            rel = PurePosixPath(name)
            if rel.is_absolute() or '..' in rel.parts or chr(92) in name:
                raise ValueError('Invalid relative archive path.')
            with archive.open(name) as stream:
                actual_sha, actual_size = digest(stream)
            if actual_sha != row['sha256'] or actual_size != int(row['bytes']):
                raise ValueError(f'Member mismatch: {name}')
    return {'status': 'VERIFIED', 'sha256': archive_hash, 'bytes': archive_bytes, 'files_verified': len(rows)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    args = parser.parse_args()
    print(json.dumps(verify(args.archive), indent=2))

if __name__ == '__main__':
    main()
