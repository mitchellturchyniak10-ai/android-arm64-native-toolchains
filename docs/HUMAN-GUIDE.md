# Human Guide

## Purpose

This project documents and shares reproducible, open-source native ARM64 Android/Bionic build outputs and the adapters needed to make upstream build systems work on Android-hosted environments such as Termux.

It is not currently a complete Android NDK distribution, a general-purpose cross-compilation SDK, or a promise that every artifact runs on every ARM64 Android device.

## Current status at a glance

| Capability | Evidence-backed status |
|---|---|
| Clang C++20 compile, link and execute on Bionic | PASS (probe in `evidence/probes/`) |
| GN generation + Ninja build + execute on Bionic | PASS (probe in `evidence/probes/`) |
| Rust `aarch64-linux-android` compile and execute | PASS (probe in `evidence/probes/`) |
| Published `vulkan-shaders-gen` ELF metadata and checksum | Inspected; runtime qualification incomplete |
| llama.cpp CPU build output | Present locally; package/runtime/license audit incomplete |
| llama.cpp Vulkan build output | Present locally; package/runtime/license audit incomplete |
| Native V8 build | Not proven |
| Codex 0.174.0 build | Not started |
| Complete NDK-style host toolchain | Not available / not claimed |

The detailed status is maintained in `inventory/KNOWN-BUILDS.md`, manifests, and evidence files. A missing test is UNKNOWN, not PASS.

## Who this is for

- Android/Termux users who want to compile native ARM64 software directly on an Android device.
- Maintainers adapting GN, Ninja, CMake, Clang/LLVM, Rust/Cargo, or other build systems to Bionic.
- Developers evaluating whether an Android device can act as a native build host.
- Researchers and automated agents that need auditable provenance rather than opaque binaries.

## Environment model

The initial reference environment is ARM64 Android with Termux. Its compiler, sysroot, linker, libraries, filesystem paths, and runtime are not interchangeable with a desktop Linux host. In particular:

- Android uses Bionic, not glibc.
- Native Android executables normally use `/system/bin/linker64` as the ELF interpreter.
- A Linux AArch64 executable built for glibc is not a native Android/Bionic executable merely because its CPU architecture is AArch64.
- Termux's `ndk-sysroot` package is a sysroot package, not a complete Google NDK host-tool distribution.
- Absolute Termux RUNPATH entries are device-specific and must be removed or deliberately relocated before claiming a portable bundle.
- Android API-level requirements and imported system symbols must be checked, not guessed.

## Inspect the repository

```sh
git clone https://github.com/mitchellturchyniak10-ai/android-arm64-native-toolchains
cd android-arm64-native-toolchains
```

Read these files first:

1. `README.md` — project scope and current claims.
2. `inventory/INSTALLED-TOOLS.md` — observed installed tool versions (not redistributed).
3. `inventory/KNOWN-BUILDS.md` — build and qualification ledger.
4. `manifests/` — artifact-specific machine-readable provenance.
5. `evidence/` — captured test output and inspection evidence.
6. `THIRD-PARTY-NOTICES` and `licenses/` — licensing and attribution.

## Published artifact: `vulkan-shaders-gen`

The repository currently publishes one executable at `artifacts/llama.cpp/vulkan-shaders-gen`. Its SHA-256, source commit, MIT license, ELF type, interpreter, API level, and dynamic dependencies are recorded in `manifests/vulkan-shaders-gen.json`.

**Important:** its runtime qualification is explicitly `NOT_YET_COMPLETE`. ELF inspection and a matching checksum do not prove that it executes correctly on another device. Treat it as an inspected artifact, not as a supported drop-in tool, until a runtime test and compatibility envelope are published.

Verify its integrity after download:

```sh
sha256sum artifacts/llama.cpp/vulkan-shaders-gen
```

Compare the result with the manifest. A matching checksum proves byte identity with the recorded artifact; it does not prove source reproducibility, safety, or runtime compatibility.

## Understanding qualification states

- `PASS`: the named test was executed and its evidence is available.
- `FAIL`: the named test was executed and did not meet its acceptance condition.
- `NOT_RUN`: the test has not been executed.
- `NOT_YET_COMPLETE`: qualification has started or metadata exists, but required runtime or integration checks remain.
- `UNKNOWN`: evidence is missing or insufficient to decide.
- `NOT_APPLICABLE`: the test does not apply, with a reason recorded.

Never convert a build, hash, ELF inspection, or static dependency listing into a runtime PASS.

## Artifact trust checklist

Before relying on a binary, verify all of the following:

1. Source repository and immutable source revision.
2. Applicable license for the source and every redistributed dependency.
3. Compiler, linker, sysroot, API level, build flags, and generator versions.
4. SHA-256 checksum and artifact size.
5. ELF machine, class, type, interpreter, SONAME, RUNPATH/RPATH, and `DT_NEEDED` entries.
6. Availability and license of every non-system dependency.
7. Runtime test on the stated Android/Termux compatibility range.
8. Reproducibility or a clearly stated reason why it has not been demonstrated.

## Contributing

Read [CONTRIBUTING.md](../CONTRIBUTING.md) before submitting changes. For vulnerability reports, use [SECURITY.md](../SECURITY.md); for usage questions, see [SUPPORT.md](../SUPPORT.md).

Contributions should be source-first, open-source, license-compatible, reviewable, and reproducible. Submit source changes, adapter patches, manifests, test programs, and evidence. Do not submit credentials, private data, model weights, proprietary application files, or unrelated binaries.

For a new binary, open a change containing its provenance manifest and license review before proposing a release asset. Keep the raw build output separate from the source tree and preserve the original upstream revision.

## Manifest integrity check

From the repository root, run:

```sh
python3 scripts/validate_manifests.py
```

This dependency-free checker verifies required fields, local artifact path, recorded size, and SHA-256. It is not a full JSON Schema validator and does not test runtime behavior.

## Inspecting the Android sysroot

Run `python3 scripts/inspect_android_sysroot.py` to inventory the Termux prefix, installed sysroot package, selected headers/libraries and Clang defaults. See [ANDROID-SYSROOT-INSPECTOR.md](ANDROID-SYSROOT-INSPECTOR.md). It does not install or change anything and does not claim a complete NDK.

## Inspecting ELF artifacts

Use `python3 scripts/inspect_elf.py path/to/program` for a read-only JSON report of ELF metadata and SHA-256. The tool never executes the binary. See [ELF-INSPECTOR.md](ELF-INSPECTOR.md) for fields and limitations. Static inspection does not prove dependencies resolve or that the program runs.

## Build adapters

The repository defines a common adapter lifecycle in [ADAPTER-CONTRACT.md](ADAPTER-CONTRACT.md). The catalog under `adapters/` currently contains specifications only. These are interface plans, not installed tools or completed adapter implementations. Run `python3 scripts/validate_adapters.py` to check catalog consistency and mandatory safety properties.

## Support boundaries

This project does not promise that an artifact works on every Android version, SoC, GPU, vendor driver, Termux installation, or API level. Device-specific build flags and RUNPATHs must be disclosed. Hardware acceleration is not proven by the presence of a Vulkan library or by successful compilation alone.
