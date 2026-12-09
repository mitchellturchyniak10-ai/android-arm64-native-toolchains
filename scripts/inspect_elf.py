#!/usr/bin/env python3
"""Read-only ELF metadata and SHA-256 inspector for Android ARM64 artifacts.

Uses readelf; never loads or executes the inspected artifact. Dependency
availability and runtime compatibility are intentionally not inferred.
"""
import argparse
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys


def run_readelf(tool, flag, path):
    proc = subprocess.run([tool, flag, str(path)], text=True, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"readelf {flag} failed ({proc.returncode}): {proc.stderr.strip()}")
    return proc.stdout


def parse_header(text):
    def field(name):
        match = re.search(rf"^\s*{re.escape(name)}:\s*(.*?)\s*$", text, re.M)
        return match.group(1) if match else None
    return {
        "class": field("Class"),
        "data": field("Data"),
        "os_abi": field("OS/ABI"),
        "abi_version": field("ABI Version"),
        "type": field("Type"),
        "machine": field("Machine"),
        "entry_point": field("Entry point address"),
    }


def parse_program_headers(text):
    match = re.search(r"Requesting program interpreter:\s*([^]]+)\]", text)
    return match.group(1).strip() if match else None


def parse_dynamic(text):
    needed = re.findall(r"\(NEEDED\).*?Shared library:\s*\[([^]]+)\]", text)
    soname_match = re.search(r"\(SONAME\).*?Library soname:\s*\[([^]]+)\]", text)
    runpath_match = re.search(r"\(RUNPATH\).*?Library runpath:\s*\[([^]]*)\]", text)
    rpath_match = re.search(r"\(RPATH\).*?Library rpath:\s*\[([^]]*)\]", text)
    split_paths = lambda m: [x for x in (m.group(1).split(":")) if x] if m else []
    return {
        "needed": needed,
        "soname": soname_match.group(1) if soname_match else None,
        "runpath": split_paths(runpath_match),
        "rpath": split_paths(rpath_match),
    }


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inspect(path, readelf):
    original = pathlib.Path(path).expanduser()
    if not original.exists():
        raise FileNotFoundError(f"artifact does not exist: {original}")
    if not original.is_file():
        raise ValueError(f"artifact is not a regular file: {original}")
    resolved = original.resolve(strict=True)
    header_text = run_readelf(readelf, "-h", resolved)
    phdr_text = run_readelf(readelf, "-l", resolved)
    dynamic_text = run_readelf(readelf, "-d", resolved)
    notes_text = run_readelf(readelf, "-n", resolved)
    header = parse_header(header_text)
    dynamic = parse_dynamic(dynamic_text)
    interpreter = parse_program_headers(phdr_text)
    android_notes = [line.strip() for line in notes_text.splitlines()
                     if "Android" in line or "android" in line or "ABI" in line]
    return {
        "schema_version": "1.0.0",
        "inspection": {
            "method": "readelf static inspection; artifact was not executed or loaded",
            "readelf": subprocess.run([readelf, "--version"], text=True,
                                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                       check=False).stdout.splitlines()[0],
        },
        "artifact": {
            "input_path": str(original),
            "resolved_path": str(resolved),
            "is_symlink": original.is_symlink(),
            "size_bytes": resolved.stat().st_size,
            "sha256": sha256_file(resolved),
        },
        "elf": {
            **header,
            "interpreter": interpreter,
            **dynamic,
            "android_related_notes": android_notes,
            "aarch64_android_candidate": header.get("class") == "ELF64" and
                header.get("machine", "").startswith("AArch64") and
                interpreter == "/system/bin/linker64",
        },
        "qualification": {
            "static_inspection": "PASS",
            "dependency_resolution": "NOT_RUN",
            "runtime": "NOT_RUN",
            "portability": "NOT_RUN",
            "notes": [
                "DT_NEEDED entries are names, not proof that dependencies are present or compatible.",
                "Android API requirements are not inferred from ELF class or interpreter.",
                "AArch64 Android candidate is a heuristic classification, not runtime qualification."
            ],
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifact", help="ELF file to inspect; never executed")
    parser.add_argument("--readelf", default=shutil.which("readelf") or "readelf",
                        help="readelf executable (default: PATH lookup)")
    parser.add_argument("--output", help="write JSON to a new file; existing files are never overwritten")
    args = parser.parse_args()
    try:
        result = inspect(args.artifact, args.readelf)
        rendered = json.dumps(result, indent=2) + "\n"
        if args.output:
            out = pathlib.Path(args.output).expanduser()
            if out.exists():
                raise FileExistsError(f"refusing to overwrite existing output: {out}")
            out.parent.mkdir(parents=True, exist_ok=True)
            with out.open("x", encoding="utf-8") as stream:
                stream.write(rendered)
        else:
            sys.stdout.write(rendered)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
