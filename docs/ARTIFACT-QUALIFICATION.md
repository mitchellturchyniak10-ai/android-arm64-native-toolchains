# Native Artifact Qualification Ledger

Audit date: 2026-12-09 (UTC)
Reference host: ARM64 Android / Termux
Audit method: read-only filesystem inventory, SHA-256, `file`, `readelf -l`, and `readelf -d`.

## Current disposition

No new llama.cpp CPU/Vulkan bundle is approved for publication yet. The audit confirms native ARM64 Android ELF outputs exist, but this is not equivalent to a distributable, portable, runtime-qualified package.

## Source identity

- Repository: `https://github.com/ggml-org/llama.cpp`
- Observed source revision: `4cf5cab65d5257be31e7623eb552b1861e969c75`
- Working tree: `master...origin/master`, no status changes reported during audit.
- Existing published `vulkan-shaders-gen` artifact matches this source revision and has its own manifest.

## Build configuration observed

### CPU build

- Directory: `$HOME/llama.cpp/build`
- Build type: `Release`
- `GGML_VULKAN=OFF`
- C++ flags: `-march=armv8.6-a+i8mm+bf16+dotprod+fp16fml -O3 -ftree-vectorize -ffast-math -fno-finite-math-only -funroll-loops`
- Output directory: `build/bin`
- Audit counted 63 regular ELF files in `build/bin` (the count includes helper executables and shared objects, not just user-facing programs).

The CPU flags target newer ARM features and are not a universal ARM64 baseline. A portability claim requires CPU feature compatibility analysis and testing on a lower-feature ARM64 device or a baseline build.

### Vulkan build

- Directory: `$HOME/llama.cpp/build-vulkan`
- Build type: `Release`
- `GGML_VULKAN=ON`
- C++ flags: `-O3 -fno-finite-math-only`
- Output directory: `build-vulkan/bin`
- Audit counted 64 regular ELF files in `build-vulkan/bin`.
- `libggml-vulkan.so.0.19.0`: 51,164,368 bytes; SHA-256 `87edd17fb45478525de7881989f9e4d71f71bb242b1ff77d28bf34fd376fb35a`.
- The Vulkan shared library depends on `libvulkan.so.1` and embeds a Termux-specific RUNPATH.

The Vulkan build is not runtime-qualified by this metadata inspection. Driver discovery, Vulkan instance/device creation, shader execution, and actual llama.cpp inference must be tested separately.

## Confirmed dependency / portability observations

- The CPU executable `llama` imports multiple project shared libraries, `libc++_shared.so`, and Android system libraries.
- The CPU server implementation imports `libssl.so.3` and `libcrypto.so.3` in addition to project libraries.
- The Vulkan shared library imports `libvulkan.so.1` and project libraries.
- Build outputs embed Termux-specific RUNPATH entries under `/data/data/com.termux/files/usr/...` and build-directory paths.
- Shared-library symlinks point to versioned files; symlink targets must be preserved in any archive.
- Duplicate hashes were observed among aliases/helper binaries and the separately retained shader generator. Packaging must deduplicate by content while preserving required names and links.

These dependencies require a full closure audit. Do not assume all dependencies are redistributable, available on every Android device, or licensed under llama.cpp's MIT license.

## Published shader generator

- Path: `artifacts/llama.cpp/vulkan-shaders-gen`
- Size: 428,928 bytes
- SHA-256: `42e137cd7ea444384fab8190c1207a19b591953015e0fe64d1a1ddfaf46eb8fe`
- Source revision: `4cf5cab65d5257be31e7623eb552b1861e969c75`
- ELF: AArch64 PIE, `/system/bin/linker64`, Android API 30.
- Dependencies: `libc.so`, `libc++_shared.so`, `libdl.so`, `libm.so`.
- License: MIT; see `licenses/llama.cpp-MIT.txt`.
- Runtime qualification: `NOT_YET_COMPLETE`.

## Release blockers for CPU/Vulkan bundles

1. Generate a canonical inventory of real files and symlink targets, not just filenames.
2. Determine exact source commit and dirty-state provenance for each build directory (the observed source checkout is clean, but CMake cache provenance still needs reconciliation).
3. Capture complete CMake cache, environment, compiler/linker versions, sysroot, API level, and generated build commands.
4. Resolve every dynamic dependency and classify it as Android system, Termux package, project-built, bundled, or missing.
5. Audit licenses for OpenSSL and every other non-system dependency; preserve all notices.
6. Decide whether to retain Termux RUNPATH, relocate dependencies, or provide a controlled wrapper. Any change must be rebuilt or separately patched and retested.
7. Runtime-test on the originating device and document device/API/Termux version, including CPU and Vulkan paths independently.
8. Test the archive after extraction in a clean staging directory and verify checksums.
9. Publish a compatibility matrix and explicit limitations.

## Evidence boundaries

This ledger records static metadata inspection. It does not establish that all listed files are safe, portable, reproducible, or functional. No new artifacts were copied or changed during this audit.
