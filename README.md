# Android ARM64 Native Toolchains

Open-source native build toolchains, Bionic-compatible build adapters, verified ARM64 Android artifacts, and reproducible build evidence.

The project starts from a real Android ARM64 device running Termux. It aims to make native builds on Android useful to the wider open-source community—not only one application.

## Documentation

- [Human guide](docs/HUMAN-GUIDE.md) — environment model, current status, artifact verification, contribution and support boundaries.
- [AI/agent instructions](AGENTS.md) — normative rules for automated contributors and build agents.
- [Contributing](CONTRIBUTING.md) — contribution, testing, licensing, and review requirements.
- [Security policy](SECURITY.md) — private vulnerability reporting and artifact integrity.
- [Support](SUPPORT.md) — where to ask questions and what diagnostic details to provide.
- [Governance](GOVERNANCE.md) — project decisions and release authority.
- [Android sysroot inspector](docs/ANDROID-SYSROOT-INSPECTOR.md) — read-only Termux/Bionic environment inventory.
- [ELF inspector](docs/ELF-INSPECTOR.md) — read-only ELF metadata and SHA-256 inspection.
- [Build adapter contract](docs/ADAPTER-CONTRACT.md) — common discovery, probe, plan, build, inspect and report interface.
- [Adapter catalog](adapters/catalog.json) — planned adapter specifications and their qualification states.
- [Compatibility matrix](docs/COMPATIBILITY.md) — tested reference environment and explicitly untested portability dimensions.
- [Artifact qualification ledger](docs/ARTIFACT-QUALIFICATION.md) — observed CPU/Vulkan outputs, dependencies, portability issues, and release blockers.
- [Reproducible builds](docs/REPRODUCIBLE-BUILDS.md) — build records, evidence, and Android/Bionic checks.
- [Release checklist](docs/RELEASE-CHECKLIST.md) — requirements before publishing artifacts.
- [Machine-readable project status](project-status.json) — current capability states; schema in `schemas/project-status.schema.json`; artifact manifests use `schemas/artifact-manifest.schema.json`.

## What this repository contains

- Verified native ARM64/Bionic build artifacts produced from open-source source trees.
- Toolchain and build-environment inventories with exact versions.
- Source revision, build configuration, ELF metadata, and SHA-256 provenance.
- Small qualification probes for Clang, GN/Ninja, and Rust on Bionic.
- Future reusable adapters for GN, Ninja, Clang, Rust, and Android sysroot layouts.

## First published artifact

Path: artifacts/llama.cpp/vulkan-shaders-gen

- Source: https://github.com/ggml-org/llama.cpp
- Source commit: 4cf5cab65d5257be31e7623eb552b1861e969c75
- License: MIT; see licenses/llama.cpp-MIT.txt
- Format: ELF64, AArch64, PIE
- Interpreter: /system/bin/linker64
- Android API target: 30
- SHA-256: 42e137cd7ea444384fab8190c1207a19b591953015e0fe64d1a1ddfaf46eb8fe

This is a native Android/Bionic shader-generation host tool. It is not a compiler or a complete NDK.

## Installed build environment (not redistributed here)

The following open-source tools were present in the Termux environment. They are recorded as installed packages/tools, not represented as binaries built by this repository:

| Tool | Version |
|---|---:|
| Clang / LLVM / LLD | 21.1.8 |
| Rust / Cargo | 1.96.0 |
| GN | 2405 |
| Ninja | 1.13.2 |
| CMake | 4.3.4 |
| Python | 3.13.13 |
| Git | 2.54.0 |
| Android sysroot package | ndk-sysroot 29-2 |

The complete NDK host-tool distribution was not installed. Termux's ndk-sysroot package provides Android headers and libraries under the Termux prefix; it is not a full Google NDK layout.

## Qualification evidence

- Direct Clang C++20 compile/link/run against Bionic: PASS.
- GN generation and Ninja build of a custom Bionic host executable: PASS.
- Rust aarch64-linux-android compile/run: PASS.
- Native V8 build: NOT YET PROVEN.
- Codex 0.174.0 build: NOT STARTED.

See evidence/probes/ and inventory/.

## Continuous validation

GitHub Actions runs the artifact manifest/hash validator, adapter catalog/safety validator, parses JSON metadata, and checks patch whitespace on pushes and pull requests. This CI validates repository integrity only; it does not build Android binaries or qualify runtime compatibility.

## Reproducibility and trust

Every published binary must have:
1. An identified open-source source repository and immutable source revision.
2. An applicable upstream license and attribution.
3. Compiler, linker, sysroot, API level, and build configuration records.
4. SHA-256 checksums.
5. ELF architecture, interpreter, and dependency inspection.
6. A stated runtime-test status. Compile success is not presented as runtime success.

No proprietary toolchains, opaque prebuilt dependencies, credentials, model weights, user data, or unrelated application distributions are accepted.

## Scope and status

This is an active engineering project. The first artifact is published as a provenance-qualified native Android build output. The repository does not yet claim to provide a complete drop-in NDK or a general-purpose Android host toolchain.

Contributions should be source-first, license-compatible, reproducible, and explicit about what is measured versus unknown.
