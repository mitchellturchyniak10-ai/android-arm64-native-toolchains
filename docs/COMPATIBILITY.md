# Compatibility Matrix

This matrix reports only environments and features for which this repository has evidence. It is not a promise of support for all devices sharing an ABI.

## Reference environment

| Dimension | Observed value | Evidence / interpretation |
|---|---|---|
| Device class | Samsung Galaxy S26 Ultra (SM-S948W) | Project reference device; exact regional firmware may differ |
| Android release | 17 | Captured with `getprop ro.build.version.release` on 2026-12-08 |
| Android API level | 37 | Captured with `getprop ro.build.version.sdk` on 2026-12-08 |
| ABI | `arm64-v8a` | Captured with `getprop ro.product.cpu.abi` |
| Userspace | Termux / Android Bionic | Native Android runtime; not glibc Linux |
| Clang | 21.1.8 | Installed environment inventory |
| Rust | 1.96.0 | Installed environment inventory; target `aarch64-linux-android` probe passes |
| GN | 2405 (`e44942b445d9`) | Installed environment inventory; GN/Ninja probe passes |
| Ninja | 1.13.2 | Installed environment inventory; GN/Ninja probe passes |
| CMake | 4.3.4 | Installed environment inventory; not a general compatibility claim |
| Android sysroot | Termux `ndk-sysroot` 29-2 | Sysroot package only; not a complete NDK distribution |

## Capability matrix

| Capability | Reference environment | Other Android ARM64 devices | Status |
|---|---|---|---|
| Clang C++20 compile/link/execute against Bionic | Tested | Not tested | PASS on reference only |
| GN generation + Ninja build/execute | Tested | Not tested | PASS on reference only |
| Rust `aarch64-linux-android` compile/execute | Tested | Not tested | PASS on reference only |
| `vulkan-shaders-gen` ELF architecture/hash | Inspected | Byte identity can be checked | Runtime not qualified |
| `vulkan-shaders-gen` runtime | Not yet qualified | Not tested | NOT_YET_COMPLETE |
| llama.cpp CPU bundle | Local build observed | Not tested | Dependency/license/package/runtime audit incomplete |
| llama.cpp Vulkan bundle | Local build observed | Not tested | Vulkan driver/runtime and dependency audit incomplete |
| Native V8 build | Not run | Not tested | NOT_RUN |
| Complete NDK host toolchain | Not provided | Not provided | NOT_AVAILABLE |

## Portability dimensions that must be recorded

For each new artifact or adapter, record:

- Android API minimum and the API level used to build/test.
- ABI and ELF machine/class/type/interpreter.
- CPU baseline and every optional instruction-set feature enabled.
- Bionic/system-library imports and non-system shared-library dependencies.
- Termux prefix assumptions, RUNPATH/RPATH, and relocation strategy.
- GPU API, Vulkan loader/driver requirements, extensions/features, and tested device/driver where relevant.
- Android release, device/SoC, Termux package versions, and test result.

Do not infer compatibility from `arm64-v8a` alone. A binary built with optional ARM instructions may fail on an older or different ARM64 CPU. A successful Vulkan link does not prove that a device driver exposes the required functionality.

## Status vocabulary

Use `PASS` only for a test executed in the named environment. Use `NOT_RUN`, `NOT_YET_COMPLETE`, or `UNKNOWN` when evidence is absent or incomplete. A result on the reference device must not be generalized to all Android devices.
