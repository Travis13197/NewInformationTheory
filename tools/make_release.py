#!/usr/bin/env python3
"""Build independent per-paper bundles and a source bundle without nested archives."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import hashlib
import re

ROOT = Path(__file__).resolve().parents[1]
PACKAGES = ROOT / "packages"
EXCLUDED_PARTS = {".git", "__pycache__"}


def write_zip(path, entries):
    with ZipFile(path, "w", compression=ZIP_DEFLATED, compresslevel=9) as zf:
        for source, arcname in entries:
            if source == PACKAGES / 'README.md':
                # Standalone source copies do not include the generated archives.
                page = source.read_text(encoding='utf-8')
                page = re.sub(r'\[([^\]]+)\]\(([^()]+\.zip(?:\.sha256)?)\)',
                              r'\1 (`\2`)', page)
                page = page.replace('## Archives | 压缩包',
                                    '## Files created by the build command | 运行打包命令后生成的文件')
                zf.writestr(arcname.as_posix(), page.encode('utf-8'))
            else:
                zf.write(source, arcname)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    path.with_suffix(path.suffix + ".sha256").write_text(
        f"{digest}  {path.name}\n", encoding="ascii"
    )
    return digest


def main():
    PACKAGES.mkdir(parents=True, exist_ok=True)
    for i in range(7):
        folder = next((ROOT / "preprint").glob(f"P{i}_*"))
        code_folder = next((ROOT / "code").glob(f"P{i}_*"))
        pdf = next(folder.glob("*.pdf"))
        entries = [
            (pdf, Path("preprint") / folder.name / pdf.name),
            (folder / "README.md", Path("preprint") / folder.name / "README.md"),
            (code_folder / "README.md", Path("code") / code_folder.name / "README.md"),
            (code_folder / "check.py", Path("code") / code_folder.name / "check.py"),
        ]
        bundle = PACKAGES / f"P{i}_paper_and_guide.zip"
        digest = write_zip(bundle, entries)
        print(f"P{i}: {bundle.name} ({bundle.stat().st_size:,} bytes; SHA-256 {digest})")

    # Do not include generated archives or their sidecar hashes in the source bundle.
    files = [ROOT / name for name in ('README.md', 'requirements.txt', 'SHA256SUMS',
                                     '.gitattributes', '.gitignore', 'CITATION.cff',
                                     'packages/README.md', '.github/workflows/checks.yml',
                                     'tools/make_release.py')]
    for directory, suffixes in [('code', {'.py', '.md', '.txt'}),
                                ('preprint', {'.pdf', '.md'}),
                                ('docs', {'.md', '.csv'}), ('references', {'.md'})]:
        for path in (ROOT / directory).rglob('*'):
            if (path.is_file() and not path.is_symlink() and path.suffix in suffixes
                    and not EXCLUDED_PARTS.intersection(path.parts)
                    and not any(p.startswith('.') for p in path.relative_to(ROOT).parts)):
                files.append(path)
    files.sort(key=lambda path: path.relative_to(ROOT).as_posix())
    out = PACKAGES / "NewInformationTheory_source.zip"
    digest = write_zip(out, [(path, Path("NewInformationTheory") / path.relative_to(ROOT)) for path in files])
    print(f"Source bundle: {out} ({out.stat().st_size:,} bytes; {len(files)} files)")
    print(f"SHA-256: {digest}")


if __name__ == "__main__":
    main()
