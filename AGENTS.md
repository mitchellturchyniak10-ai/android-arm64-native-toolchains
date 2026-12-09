# Instructions for AI Agents and Automated Contributors

This file is normative for automated work in this repository. If a task conflicts with these rules, stop and request clarification rather than weakening the rules.

## Mission

Maintain an open-source, source-first, auditable collection of native ARM64 Android/Bionic toolchain adapters, build evidence, artifact manifests, and carefully qualified artifacts. Help humans and agents reproduce builds without confusing Android/Bionic with Linux/glibc.

## Non-negotiable rules

1. Preserve truth: distinguish observed facts, measured results, assumptions, and unknowns.
2. Never claim PASS without a captured test result and a defined acceptance condition.
3. A successful compile/link, ELF inspection, checksum, or dependency listing is not runtime qualification.
4. Do not silently substitute compilers, sysroots, libraries, binaries, source revisions, or build flags.
5. Prefer open-source tools and dependencies. Reject proprietary toolchains, opaque prebuilt dependencies, and undocumented binary downloads.
6. Do not publish credentials, tokens, private keys, personal data, model weights, private source, proprietary application binaries, or unrelated artifacts.
7. Preserve upstream license notices and include a license assessment for every redistributed component and bundled dependency.
8. Keep source, patches, build directories, staged artifacts, evidence, and release archives separate.
9. Do not overwrite user binaries or canonical upstream source. Use isolated worktrees/build directories and reversible changes.
10. Never run destructive cleanup, package upgrades/removals, broad setup scripts, or package installation without explicit authorization.
11. Do not start large builds until storage, available memory, swap, thermal state (if available), and expected output size have been checked. Prefer one job initially on constrained devices.
12. Do not assume that AArch64 Linux/glibc binaries are compatible with Android/Bionic.

## Required workflow

### 1. Inspect before changing

- Check `git status`, current branch, remotes, and recent commit.
- Inspect the relevant source revision and working-tree state.
- Record available storage and memory before builds.
- Inspect existing manifests, evidence, license files, and third-party notices.
- Do not overwrite or clean pre-existing user data.

### 2. Plan and scope

- State the exact goal, inputs, expected outputs, risks, and acceptance tests.
- Identify whether the task is source work, adapter work, build work, runtime qualification, packaging, or release work.
- Keep unrelated tasks out of the change.

### 3. Build reproducibly

- Pin source to an immutable commit or content hash.
- Record tool versions, target triple, Android API, sysroot, compiler/linker, generator, environment variables, and complete relevant build flags.
- Preserve build logs and commands in evidence.
- Do not fetch opaque binaries to bypass a failed native build.
- For Android host tools, verify Bionic linkage and `/system/bin/linker64` where applicable.

### 4. Inspect artifacts

For every ELF, record at least:

- SHA-256 and byte size.
- ELF class, machine, type, and interpreter.
- SONAME, `DT_NEEDED`, RPATH/RUNPATH.
- Android API/build metadata where available.
- Whether each dependency is system-provided, Termux-provided, bundled, or unresolved.
- Whether absolute paths make the artifact non-portable.

Inspect symlinks and their targets; do not count aliases as independent artifacts. Identify duplicate content by hash.

### 5. License review

- Identify the license for the source project and every redistributed library or runtime dependency.
- Preserve copyright and license files.
- Record unresolved or incompatible licensing as a release blocker.
- Do not assume that a project's top-level license covers third-party components.

### 6. Test and classify

Use explicit states: `PASS`, `FAIL`, `NOT_RUN`, `NOT_YET_COMPLETE`, `UNKNOWN`, or `NOT_APPLICABLE`.

Separate static inspection, build success, unit tests, runtime tests, integration tests, device coverage, and reproducibility. Include command, environment, date, exit code, and output excerpt for each test.

### 7. Package and release

- Do not put large build outputs in Git history unless there is a deliberate repository policy decision.
- Prefer versioned GitHub Release assets with checksums and provenance manifests.
- A release bundle must include all required non-system runtime dependencies or explicitly document how to obtain them from an approved source.
- Remove or rewrite device-specific RUNPATHs only as a separately tested change; never patch binaries silently.
- Never label a bundle portable until tested outside the original build directory/device.

### 8. Commit and report

- Review the complete diff and run relevant validation.
- Ensure no secrets or excluded binaries entered the change.
- Commit with the repository's configured author identity; do not invent another identity.
- Push only when the user has authorized publication.
- Report commit, changed files, test outcomes, known gaps, and next gate.

## Platform facts and cautions

- Android uses Bionic; desktop Linux commonly uses glibc.
- `aarch64-linux-android` and `aarch64-unknown-linux-gnu` are different target environments.
- A Termux sysroot package is not necessarily a complete NDK distribution.
- The existence of `libvulkan.so` or successful Vulkan compilation does not prove that the runtime driver works.
- Android vendor libraries, GPU drivers, and API-level availability vary by device.
- A binary with absolute `/data/data/com.termux/...` RUNPATH is tied to that path layout unless deliberately repackaged and requalified.

## Repository map

- `README.md`: short public overview.
- `AGENTS.md`: agent operating contract.
- `CONTRIBUTING.md`: human contribution workflow.
- `SECURITY.md`: vulnerability reporting policy.
- `SUPPORT.md`: user support and diagnostic requirements.
- `GOVERNANCE.md`: decision and release authority.
- `docs/HUMAN-GUIDE.md`: human onboarding and usage guidance.
- `docs/ARTIFACT-QUALIFICATION.md`: current audit findings and release blockers.
- `inventory/`: observed tools and known builds.
- `manifests/`: per-artifact machine-readable provenance.
- `docs/ADAPTER-CONTRACT.md`: normative adapter lifecycle and result contract.
- `adapters/catalog.json` and `adapters/specs/`: adapter roadmap/specifications; `SPEC_ONLY` is not an implementation claim.
- `scripts/validate_adapters.py`: dependency-free catalog, path, status, and safety-contract checks.
- `scripts/inspect_elf.py`: read-only ELF metadata and SHA-256 inspection; never executes inspected binaries.
- `scripts/inspect_android_sysroot.py`: read-only Termux prefix, sysroot package, header/library presence and Clang-default inventory.
- `tests/`: unit tests for inspection/parser behavior.
- `evidence/elf/`: captured static ELF inspection reports.
- `schemas/`: machine-readable contract schemas.
- `scripts/validate_manifests.py`: dependency-free structural and local artifact integrity checks; not a full JSON Schema validator.
- `evidence/`: raw or summarized qualification evidence.
- `artifacts/`: only explicitly approved, provenance-documented artifacts.
- `licenses/` and `THIRD-PARTY-NOTICES`: licensing records.

## Validation commands

Run `python3 scripts/validate_manifests.py`, `python3 scripts/validate_adapters.py`, and `python3 -m unittest discover -s tests -v` from the repository root. This checks required manifest fields, allowed runtime status, artifact path containment, recorded size, and SHA-256 against the local artifact. It is not a complete JSON Schema implementation. Also run `git diff --check` and any relevant build/test commands.

## Response format for agents

When reporting work, use these headings:

1. `Observed`
2. `Changed`
3. `Tests and evidence`
4. `Unknown / blocked`
5. `Next gate`

Do not claim an action was completed unless its result was observed. Do not hide failures or omit unresolved dependencies.

## Compatibility and CI rules

- Read `docs/COMPATIBILITY.md` before adding or promoting an artifact.
- Record the exact device, Android release/API, ABI, CPU baseline/features, sysroot, and runtime dependencies for each qualification result.
- Never generalize a reference-device PASS to all ARM64 Android devices.
- Keep CI claims narrow: the current workflow validates manifests, local hashes, JSON syntax, and whitespace; it does not build artifacts or prove runtime compatibility.
- Do not add release automation or publish release assets until dependency closure, licensing, reproducibility, and runtime gates are satisfied.
