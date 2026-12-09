# Build Adapter Contract

## Purpose and scope

An adapter is a small, auditable integration layer that lets an upstream build system use an Android/Bionic tool or environment without pretending that Android is desktop Linux. Adapters must prefer installed open-source tools and native source builds. They must not download opaque executables or silently replace user-selected tools.

This document defines the interface contract. The initial catalog is a roadmap/specification, not a claim that every listed adapter has been implemented.

## Adapter lifecycle

1. **Discover** — locate candidate tools and sysroot components without changing the device.
2. **Identify** — capture resolved paths, versions, target triples, hashes where practical, and package/source provenance.
3. **Validate** — run small capability probes in a temporary workspace.
4. **Plan** — emit the exact command/environment changes required; do not mutate global configuration.
5. **Execute** — run only after explicit caller authorization, in an isolated build directory.
6. **Inspect** — record outputs, ELF metadata, dependencies, logs, and test results.
7. **Report** — emit a machine-readable result and human-readable summary.

Discovery and validation should be read-only except for temporary probe files. Execution must be explicit and scoped.

## Required adapter metadata

Each adapter specification must declare:

- Stable `id`, human name, version, status, purpose, upstream project, and license.
- Supported host OS/libc/ABI and target triples; distinguish host tools from target artifacts.
- Required and optional tools, with version constraints and discovery methods.
- Inputs, outputs, environment variables, and path assumptions.
- Discovery, validation, planning, execution, and inspection behavior.
- Network behavior; default is no network access during build execution unless separately authorized.
- Side effects and cleanup boundaries.
- Capability tests and acceptance criteria.
- Failure codes and whether each failure is retryable/actionable.
- Evidence paths and current qualification state.

## Common invocation model

An implementation should expose equivalent operations (CLI, library, or agent tool):

| Operation | Required behavior | Mutation allowed? |
|---|---|---|
| `discover` | Locate tools and report versions/paths | No |
| `probe` | Run bounded capability checks in a temporary directory | Temporary files only |
| `plan` | Produce exact commands, environment, outputs, and risk summary | No |
| `build` | Execute the approved plan in an isolated directory | Yes, scoped to declared paths |
| `inspect` | Inspect build outputs and dependency closure | No |
| `report` | Emit result/evidence in documented schema | Write only declared report paths |

A command-line implementation may use subcommands such as `adapter discover --json`. The exact CLI is implementation-defined; do not claim a common executable exists until one is implemented.

## Result contract

Every operation should return a structured result with:

- `adapter_id`, `adapter_version`, `operation`, `status`.
- `host` and `target` identity, including ABI, libc, Android API where relevant.
- `inputs`, `outputs`, `commands`, and relevant environment (redact secrets).
- `started_at`, `finished_at`, exit code, and bounded stdout/stderr references.
- `evidence` paths and SHA-256 values for generated evidence/artifacts.
- `warnings`, `unknowns`, and stable `failure_code` when not successful.

Statuses are `PASS`, `FAIL`, `NOT_RUN`, `NOT_YET_COMPLETE`, `UNKNOWN`, and `NOT_APPLICABLE`. A result status applies only to the named operation and environment. No implicit PASS propagation between discover, probe, build, runtime, or portability.

## Safety and reproducibility requirements

- Never modify PATH, shell startup files, package databases, global symlinks, or existing tool binaries as a side effect of discovery/probe.
- Never overwrite an existing output. Require a fresh or explicitly approved output directory.
- Never remove build directories automatically. Report their paths and let the caller decide.
- Pin upstream source to immutable commits or content hashes.
- Record compiler, linker, generator, sysroot, API, target triple, flags, and environment.
- Keep source, patches, build tree, staged output, and evidence separate.
- Do not fetch prebuilt toolchains as a fallback for a failed native build.
- Redact credentials and tokens from logs and result objects.
- Treat Termux paths as environment-specific until relocation is tested.
- Distinguish Bionic from glibc and native host tools from cross-compiled target binaries.

## Adapter-specific notes

- **Clang/LLVM:** identify compiler, linker, archiver, resource directory, target defaults, sysroot, API and runtime libraries. Do not assume the default target is suitable for every build.
- **GN:** capture `gn --version`, args, toolchain definitions, generated build files, and the selected Ninja executable. Preserve target CPU/OS and Android-specific toolchain semantics.
- **Ninja:** report version, build directory, generated graph and exact target. Ninja is an executor, not a compiler or sysroot.
- **CMake:** capture generator, toolchain file, cache variables, compiler identity and sysroot. Never silently rewrite upstream CMake files.
- **Rust/Cargo:** capture `rustc -Vv`, target list, installed target std, linker, `CC_*`/`CARGO_TARGET_*` configuration, build-script behavior and native dependencies.
- **Android sysroot:** report headers, libraries, API coverage, provenance and layout. A sysroot package must not be labeled a full NDK.
- **ELF/dependency inspection:** identify interpreter, SONAME, `DT_NEEDED`, RPATH/RUNPATH, symbol/API requirements and dependency origin. Static inspection is not runtime qualification.
- **Vulkan:** separately validate loader visibility, device enumeration, required extensions/features, driver behavior and actual workload execution. A linkable loader is not proof of a working GPU backend.

## Implementation acceptance gate

An adapter moves from `SPEC_ONLY` to `IMPLEMENTED_UNQUALIFIED` only when source code, tests, license, and usage documentation exist. It moves to `QUALIFIED` only after its declared tests pass with captured evidence on a named environment. Portability claims require separate tests on each additional environment.
