#!/usr/bin/env python3
"""Build a source-only ZIP of the local NewInformationTheory project."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import hashlib

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "packages" / "NewInformationTheory_source.zip"
EXCLUDED_PARTS = {".git", "__pycache__"}
EXCLUDED_SUFFIXES = {".pyc", ".log"}

files = [
    p for p in ROOT.rglob("*")
    if p.is_file()
    and not any(part in EXCLUDED_PARTS for part in p.parts)
    and p.suffix.lower() not in EXCLUDED_SUFFIXES
    and p != OUT
]
files.sort(key=lambda p: p.relative_to(ROOT).as_posix())
OUT.parent.mkdir(parents=True, exist_ok=True)
with ZipFile(OUT, "w", compression=ZIP_DEFLATED, compresslevel=9) as zf:
    for path in files:
        zf.write(path, Path("NewInformationTheory") / path.relative_to(ROOT))

hash_path = OUT.with_suffix(".zip.sha256")
hash_path.write_text(f"{hashlib.sha256(OUT.read_bytes()).hexdigest()}  {OUT.name}\n", encoding="ascii")
print(f"Created {OUT} ({OUT.stat().st_size:,} bytes; {len(files)} files)")
print(f"SHA-256: {hashlib.sha256(OUT.read_bytes()).hexdigest()}")
