"""Offline JPEG importer. No Django startup, credentials, database or network required."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

from .photography import MASTERS, NAMES, SHOP_CROP_TOP, read_index, renditions, safe_directory

OUTPUT = Path(__file__).resolve().parents[1] / "static" / "catalogue"


def encode(work):
    if os.name != "nt":
        raise ValueError("This importer requires the Windows JPEG codec and Windows PowerShell.")
    shell = Path(os.environ["SystemRoot"]) / "System32/WindowsPowerShell/v1.0/powershell.exe"
    script = Path(__file__).with_name("resize_photos.ps1")
    result = subprocess.run(
        [str(shell), "-NoProfile", "-NonInteractive", "-File", str(script), str(work)],
        capture_output=True, timeout=180,
    )
    if result.returncode:
        raise ValueError(result.stderr.decode(errors="replace").strip()[:450] or "JPEG conversion failed.")


def prepare(source, work, output, replace):
    if (source.drive.startswith("\\") or source.is_symlink() or source.is_junction()
            or source.resolve().drive.startswith("\\") or not source.is_dir()):
        raise ValueError("Choose a local folder containing only registered JPEG files.")
    jobs = []
    for file in sorted(source.iterdir()):
        if file.name not in NAMES or file.is_symlink() or not file.is_file():
            raise ValueError(f"Unexpected file or directory: {file.name}")
        group, slug = NAMES[file.name]
        dest = safe_directory(output, group, slug)
        if dest.exists():
            if not replace:
                raise ValueError(f"{slug} already exists. Use --replace for intentional replacements.")
            expected = {name for name, _, _ in renditions(group)}
            if set(read_index(dest)) != expected or any(
                p.is_symlink() or not p.is_file() or p.name not in expected | {"index.json"}
                for p in dest.iterdir()
            ):
                raise ValueError(f"Refusing to replace an unmanaged folder: {slug}")
        with file.open("rb") as stream:
            data = stream.read(16 * 1024**2 + 1)
        if len(data) > 16 * 1024**2 or not data.startswith(b"\xff\xd8\xff") or not data.endswith(b"\xff\xd9"):
            raise ValueError(f"{file.name}: expected a complete JPEG up to 16 MiB.")
        # Decode a private copy. Only re-encoded outputs can reach the static directory.
        (work / file.name).write_bytes(data)
        (work / slug).mkdir()
        width, height = MASTERS[group]
        jobs.append({"file": file.name, "slug": slug, "group": group, "master": MASTERS[group],
                     "square_top": SHOP_CROP_TOP.get(slug, (height - width) // 2),
                     "outputs": list(renditions(group))})
    if not jobs:
        raise ValueError("The source folder is empty.")
    (work / "jobs.json").write_text(json.dumps(jobs), encoding="ascii")
    return jobs


def import_photos(source, output=OUTPUT, *, replace=False, check=False):
    with TemporaryDirectory(prefix="catalogue-") as scratch:
        work = Path(scratch)
        jobs = prepare(source, work, output, replace or check)
        encode(work)
        for job in jobs:
            stage = work / job["slug"]
            hashes = {name: sha256((stage / name).read_bytes()).hexdigest() for name, _, _ in job["outputs"]}
            (stage / "index.json").write_text(json.dumps(hashes, sort_keys=True), encoding="ascii")
        if not check:
            # Publish complete slots by directory rename on the same filesystem.
            output.mkdir(parents=True, exist_ok=True)
            with TemporaryDirectory(dir=output, prefix=".incoming-") as pending:
                for job in jobs:
                    slug = job["slug"]
                    dest = safe_directory(output, job["group"], slug)
                    dest.parent.mkdir(exist_ok=True)
                    stage = Path(pending) / slug
                    shutil.copytree(work / slug, stage)
                    old = Path(pending) / (slug + "-old")
                    if dest.exists() and replace:
                        dest.rename(old)
                    try:
                        stage.rename(dest)
                    except OSError:
                        if old.exists():
                            old.rename(dest)
                        raise
        return [job["file"] for job in jobs]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Folder of registered JPEG masters")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--check", action="store_true", help="Validate and encode without publishing")
    modes.add_argument("--replace", action="store_true", help="Replace the supplied slots only")
    args = parser.parse_args()
    try:
        names = import_photos(args.source, replace=args.replace, check=args.check)
    except (ValueError, OSError, subprocess.TimeoutExpired) as exc:
        parser.error(str(exc))
    print("Checked" if args.check else "Imported", len(names), "file(s):", ", ".join(names))


if __name__ == "__main__":
    main()
