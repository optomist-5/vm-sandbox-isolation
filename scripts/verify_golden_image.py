"""Compute and verify SHA-256 integrity manifests for golden VM images and lab configs."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys


def sha256_file(target: Path) -> str:
    h = hashlib.sha256()
    with target.open('rb') as fh:
        while chunk := fh.read(65536):
            h.update(chunk)
    return h.hexdigest()


def build_manifest(folder: Path) -> dict[str, str]:
    return {
        str(p.relative_to(folder)): sha256_file(p)
        for p in sorted(folder.rglob('*'))
        if p.is_file()
    }


if __name__ == '__main__':
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    print(json.dumps({'root': root.name, 'files': build_manifest(root)}, indent=2))
