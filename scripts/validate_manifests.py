#!/usr/bin/env python3
"""Dependency-free structural and local-file checks for repository manifests.

This is intentionally not a full JSON Schema implementation. It checks the
required fields used by the repository's current artifact manifest contract.
"""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
ALLOWED_RUNTIME = {"PASS", "FAIL", "NOT_RUN", "NOT_YET_COMPLETE", "UNKNOWN", "NOT_APPLICABLE"}

def fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)

def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"cannot parse {path.relative_to(ROOT)}: {exc}")

def main():
    schema = load(ROOT / "schemas/artifact-manifest.schema.json")
    required = schema["required"]
    manifests = sorted((ROOT / "manifests").glob("*.json"))
    if not manifests:
        fail("no artifact manifests found")
    for path in manifests:
        m = load(path)
        for key in required:
            if key not in m:
                fail(f"{path.name}: missing {key}")
        if not isinstance(m["artifact_size_bytes"], int) or m["artifact_size_bytes"] <= 0:
            fail(f"{path.name}: artifact_size_bytes must be a positive integer")
        digest = m["sha256"]
        if not isinstance(digest, str) or len(digest) != 64 or any(c not in "0123456789abcdefABCDEF" for c in digest):
            fail(f"{path.name}: invalid SHA-256")
        runtime = m["verification"].get("runtime_qualification")
        if runtime not in ALLOWED_RUNTIME:
            fail(f"{path.name}: invalid runtime_qualification {runtime!r}")
        artifact = (ROOT / m["artifact_path"]).resolve()
        if ROOT not in artifact.parents or not artifact.is_file():
            fail(f"{path.name}: artifact_path missing or escapes repository")
        if artifact.stat().st_size != m["artifact_size_bytes"]:
            fail(f"{path.name}: recorded size does not match file")
        actual = hashlib.sha256(artifact.read_bytes()).hexdigest()
        if actual.lower() != digest.lower():
            fail(f"{path.name}: SHA-256 does not match artifact")
        for section in ("source", "build_environment", "binary", "verification"):
            if not isinstance(m[section], dict):
                fail(f"{path.name}: {section} must be an object")
        for key in ("repository", "commit", "license", "license_file"):
            if not m["source"].get(key):
                fail(f"{path.name}: source.{key} is required")
        print(f"PASS {path.relative_to(ROOT)} -> {m['artifact_path']} sha256={actual}")
    print(f"PASS: {len(manifests)} artifact manifest(s); structural and local integrity checks complete")

if __name__ == "__main__":
    main()
