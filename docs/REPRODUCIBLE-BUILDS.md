# Reproducible Builds and Evidence

## Goal

A build is reproducible when another person can identify the exact source and inputs, execute a documented process in a sufficiently equivalent environment, and compare the resulting outputs. A build log or matching architecture alone is not enough.

## Minimum build record

Record these fields for every build:

| Field | Required detail |
|---|---|
| Source | Upstream URL, immutable commit/tag, submodule revisions, dirty state |
| Patches | Ordered patch list, patch hashes, rationale, upstream status |
| Host | Device/SoC, Android release/API, Termux distribution/build |
| Toolchain | Compiler, linker, assembler, sysroot, SDK/NDK packages and versions |
| Build system | CMake/GN/Meson/etc. version, Ninja/Make version, generator |
| Target | ABI, Android API, CPU baseline, libc/runtime |
| Configuration | Exact configure command, flags, environment variables, feature toggles |
| Inputs | Dependency versions and hashes; network-fetched inputs and their origin |
| Outputs | Relative paths, file sizes, SHA-256, ELF metadata, symlink targets |
| Tests | Commands, exit codes, output, device/API context, test classification |
| License | Source and dependency licenses, notices, redistribution assessment |

## Build procedure

This repository does not yet publish a complete end-to-end recipe for rebuilding every artifact. Do not infer one from the manifest alone. For each new build recipe:

1. Start from a clean, pinned source checkout or a clearly documented worktree.
2. Verify the source revision and patch hashes before configuring.
3. Capture host resources and tool versions before starting.
4. Configure in a separate build directory; do not overwrite canonical source or existing user binaries.
5. Capture the complete configure and build commands and logs.
6. Build with a conservative job count on constrained devices; document any resource-related changes.
7. Run unit/smoke tests and runtime tests separately.
8. Inspect every output and dependency before packaging.
9. Repeat in a clean staging directory and compare hashes where deterministic output is expected.
10. Record any nondeterminism and explain whether it affects security or reproducibility.

## Android/Bionic checks

At minimum, verify:

```sh
file path/to/output
readelf -h path/to/output
readelf -l path/to/output
readelf -d path/to/output
sha256sum path/to/output
```

Check that the ELF machine and interpreter match the intended Android target. Review `DT_NEEDED`, SONAME, RPATH/RUNPATH, imported symbols, API-level requirements, and the availability and licensing of each dependency.

A Linux/glibc AArch64 executable is not interchangeable with an Android/Bionic executable. A Termux absolute RUNPATH is a portability constraint and must be disclosed.

## Evidence record

Each evidence file should state:

- Test name and date (UTC).
- Source file hash and executable hash, where relevant.
- Exact tool versions and target triple.
- Exact command or a link to the versioned build recipe.
- Exit code and captured output.
- What the test proves and what it does not prove.

Do not store only a `PASS` label. Preserve enough information for independent review. Avoid storing sensitive environment values; redact secrets without hiding technically relevant configuration.

## Reproducibility classifications

- `REPRODUCED`: independent rebuild matched the defined comparison criteria.
- `BUILD_ONLY`: build completed, but runtime behavior was not qualified.
- `RUNTIME_TESTED`: runtime test passed in the stated environment; independent reproducibility may still be unproven.
- `NOT_REPRODUCED`: a rebuild was attempted and did not match or failed.
- `NOT_RUN`: no independent rebuild was attempted.
- `UNKNOWN`: available evidence cannot establish the state.

These classifications are separate from capability test states in `project-status.json`.
