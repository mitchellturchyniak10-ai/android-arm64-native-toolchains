#!/usr/bin/env python3
"""Dependency-free checks for adapter catalog and specification contracts."""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
STATUSES = {"SPEC_ONLY", "IMPLEMENTED_UNQUALIFIED", "QUALIFIED", "DEPRECATED"}
OPS = {"discover", "probe", "plan", "build", "inspect", "report"}

def fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)

def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"invalid JSON in {path.relative_to(ROOT)}: {exc}")

def main():
    catalog = load(ROOT / "adapters/catalog.json")
    if catalog.get("contract") != "docs/ADAPTER-CONTRACT.md":
        fail("catalog contract path is unexpected")
    if catalog.get("schema") != "schemas/build-adapter.schema.json":
        fail("catalog schema path is unexpected")
    entries = catalog.get("adapters")
    if not isinstance(entries, list) or not entries:
        fail("catalog adapters must be a non-empty array")
    seen = set()
    for entry in entries:
        ident = entry.get("id")
        if not isinstance(ident, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", ident):
            fail(f"invalid catalog adapter id: {ident!r}")
        if ident in seen:
            fail(f"duplicate adapter id: {ident}")
        seen.add(ident)
        if entry.get("status") not in STATUSES:
            fail(f"{ident}: invalid catalog status")
        rel = entry.get("specification", "")
        path = (ROOT / rel).resolve()
        if ROOT not in path.parents or not path.is_file():
            fail(f"{ident}: missing or unsafe specification path {rel!r}")
        spec = load(path)
        if spec.get("id") != ident:
            fail(f"{ident}: specification id mismatch")
        if spec.get("status") != entry["status"]:
            fail(f"{ident}: catalog/specification status mismatch")
        for key in ("name", "version", "purpose", "license"):
            if not isinstance(spec.get(key), str) or not spec[key].strip():
                fail(f"{ident}: missing or empty {key}")
        if spec.get("status") not in STATUSES:
            fail(f"{ident}: invalid specification status")
        if not isinstance(spec.get("platforms"), dict) or not isinstance(spec.get("tools"), list):
            fail(f"{ident}: platforms/tools have invalid types")
        if not isinstance(spec.get("operations"), list) or not set(spec["operations"]) <= OPS or not spec["operations"]:
            fail(f"{ident}: invalid operations")
        safety = spec.get("safety", {})
        required_safety = ("discovery_read_only", "probe_temporary_only", "no_overwrite", "no_automatic_cleanup", "secret_redaction")
        if any(safety.get(k) is not True for k in required_safety):
            fail(f"{ident}: safety contract weakened or incomplete")
        if spec.get("network") not in {"NONE_BY_DEFAULT", "EXPLICITLY_AUTHORIZED", "REQUIRED"}:
            fail(f"{ident}: invalid network policy")
        if spec.get("qualification", {}).get("status") not in {"PASS", "FAIL", "NOT_RUN", "NOT_YET_COMPLETE", "UNKNOWN", "NOT_APPLICABLE"}:
            fail(f"{ident}: invalid qualification state")
        print(f"PASS adapters/specs/{path.name} status={spec['status']} qualification={spec['qualification']['status']}")
    print(f"PASS: {len(entries)} adapter specification(s); catalog, paths, status and safety checks complete")

if __name__ == "__main__":
    main()
