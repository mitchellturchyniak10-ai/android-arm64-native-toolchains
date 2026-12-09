# Known native builds

Snapshot date: 2026-12-08
Build host: Samsung Galaxy S26 Ultra, ARM64 Android, Termux (Google Play build).

## Published artifact

| Artifact | Source | Target | Size | SHA-256 | Status |
|---|---|---|---:|---|---|
| artifacts/llama.cpp/vulkan-shaders-gen | ggml-org/llama.cpp commit 4cf5cab65d5257be31e7623eb552b1861e969c75 | AArch64 Android API 30 / Bionic | 428,928 bytes | 42e137cd7ea444384fab8190c1207a19b591953015e0fe64d1a1ddfaf46eb8fe | ELF inspected; runtime invocation not yet qualified |

## Other local build outputs (not yet published)

- llama.cpp/build/bin — native ARM64 Android shared libraries and command-line executables; CPU build.
- llama.cpp/build-vulkan/bin — native ARM64 Android shared libraries and command-line executables; Vulkan-enabled build. The Vulkan backend shared library is approximately 49 MB.
- llama.cpp/build-vulkan/Release/vulkan-shaders-gen — same SHA-256 as the published artifact; duplicate copy not separately published.
- llama.cpp-openmind-phase6ed-optional-v1-build-vulkan/Release/vulkan-shaders-gen — same SHA-256; duplicate copy not separately published.

These build directories are retained locally. They are not currently packaged for distribution. A separate release bundle will require a full dependency, license, and runtime audit.

## Excluded

- Cursor distribution bundles and binaries: proprietary product artifacts; not eligible for this open-source repository.
- Model weights, private data, credentials, local caches, and unrelated build workspaces.
- Termux-installed compiler/tool binaries: not independently built by this project and not redistributed here.
- Unverified or incomplete toolchain experiments.
