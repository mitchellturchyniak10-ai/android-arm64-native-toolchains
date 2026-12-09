#!/usr/bin/env python3
"""Read-only inventory of Termux/Android sysroot components and Clang defaults.

This reports observed paths and package metadata. It does not claim that a
Termux sysroot is a complete NDK or infer full Android API coverage.
"""
import argparse
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys

KEY_HEADERS = ["stdio.h", "stdlib.h", "jni.h", "android/api-level.h", "sys/system_properties.h", "vulkan/vulkan.h"]
KEY_LIBS = ["libc.so", "libm.so", "libdl.so", "liblog.so", "libandroid.so", "libvulkan.so", "libc++_shared.so"]


def command(args):
    try:
        p = subprocess.run(args, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
        return {"exit_code": p.returncode, "stdout": p.stdout.strip(), "stderr": p.stderr.strip()}
    except FileNotFoundError:
        return {"exit_code": None, "stdout": "", "stderr": f"not found: {args[0]}"}


def package_version(name):
    q = command(["dpkg-query", "-W", "-f=${Package}\t${Version}", name])
    return q["stdout"] if q["exit_code"] == 0 else None


def count_files(path, limit=200000):
    count = 0
    truncated = False
    if not path.is_dir():
        return count, truncated
    for _, _, files in os.walk(path):
        count += len(files)
        if count >= limit:
            count = limit
            truncated = True
            break
    return count, truncated


def hash_file(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def inspect(prefix):
    prefix = pathlib.Path(prefix).expanduser().resolve(strict=True)
    include = prefix / "include"
    lib = prefix / "lib"
    share = prefix / "share"
    opt = prefix / "opt"
    clang = shutil.which("clang")
    clang_info = {
        "path": clang,
        "version": command([clang, "--version"]) ["stdout"].splitlines()[0] if clang else None,
        "target_triple": command([clang, "-print-target-triple"])["stdout"] if clang else None,
        "resource_dir": command([clang, "-print-resource-dir"])["stdout"] if clang else None,
        "search_dirs": command([clang, "-print-search-dirs"])["stdout"].splitlines() if clang else [],
    }
    headers = {}
    for item in KEY_HEADERS:
        candidates = [include / item]
        headers[item] = [str(p) for p in candidates if p.is_file()]
    libraries = {}
    for item in KEY_LIBS:
        candidates = [lib / item, pathlib.Path("/system/lib64") / item, pathlib.Path("/vendor/lib64") / item]
        libraries[item] = [str(p) for p in candidates if p.exists()]
    counts = {}
    for name, path in (("include", include), ("lib", lib), ("share", share), ("opt", opt)):
        n, truncated = count_files(path)
        counts[name] = {"path": str(path), "exists": path.is_dir(), "file_count": n, "count_truncated": truncated}
    ndk_candidates = [prefix / "ndk", prefix / "share" / "ndk", prefix / "toolchains" / "llvm" / "prebuilt"]
    ndk_layout = [str(p) for p in ndk_candidates if p.exists()]
    pkg_versions = {name: package_version(name) for name in ("ndk-sysroot", "clang", "libc++")}
    android_api = command(["getprop", "ro.build.version.sdk"])["stdout"]
    android_release = command(["getprop", "ro.build.version.release"])["stdout"]
    abi = command(["getprop", "ro.product.cpu.abi"])["stdout"]
    return {
        "schema_version": "1.0.0",
        "inspection": {"method": "read-only path, package metadata and compiler-default inspection", "does_not_modify_system": True},
        "environment": {"prefix": str(prefix), "termux_version": os.environ.get("TERMUX_VERSION"), "android_release": android_release or None, "android_api_device": android_api or None, "device_abi": abi or None},
        "packages": pkg_versions,
        "clang": clang_info,
        "directories": counts,
        "key_headers": headers,
        "key_libraries": libraries,
        "ndk_layout_candidates_found": ndk_layout,
        "classification": {
            "termux_prefix_inventory": "PASS",
            "ndk_sysroot_package_installed": pkg_versions["ndk-sysroot"] is not None,
            "complete_ndk_layout_detected": bool(ndk_layout),
            "api_coverage": "UNKNOWN",
            "sysroot_completeness": "NOT_ESTABLISHED",
            "notes": [
                "Device API level is not proof that every header/library API level is available in the Termux sysroot.",
                "Presence of the ndk-sysroot package does not make this a complete Android NDK distribution.",
                "Library paths are presence checks; symlink targets and ABI/API compatibility are not fully validated.",
                "The report does not hash the entire include/lib trees or resolve every header and library dependency."
            ]
        }
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prefix", default=os.environ.get("PREFIX", "/data/data/com.termux/files/usr"))
    ap.add_argument("--output", help="new JSON output path; existing files are never overwritten")
    args = ap.parse_args()
    try:
        report = inspect(args.prefix)
        data = json.dumps(report, indent=2) + "\n"
        if args.output:
            out = pathlib.Path(args.output).expanduser()
            if out.exists():
                raise FileExistsError(f"refusing to overwrite: {out}")
            out.parent.mkdir(parents=True, exist_ok=True)
            with out.open("x", encoding="utf-8") as f:
                f.write(data)
        else:
            sys.stdout.write(data)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
