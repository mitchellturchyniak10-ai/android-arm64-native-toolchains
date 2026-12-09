# Android / Termux Sysroot Inspector

## Status

The initial read-only sysroot inventory is implemented and tested on the reference Galaxy S26 Ultra / Termux environment. Adapter state: `IMPLEMENTED_UNQUALIFIED`; its inventory operation passed the declared tests. The tool does not install packages, change configuration, or claim a complete NDK.

## Usage

```sh
python3 scripts/inspect_android_sysroot.py
```

Choose a prefix explicitly:

```sh
python3 scripts/inspect_android_sysroot.py --prefix "$PREFIX"
```

Write a report to a new path (existing output is never overwritten):

```sh
python3 scripts/inspect_android_sysroot.py --output evidence/sysroot/my-device.json
```

## Captured information

- Termux prefix, Termux version, Android release/API and device ABI where available.
- Installed package versions for `ndk-sysroot`, `clang`, and `libc++`.
- Clang path/version, default target triple, resource directory and search paths.
- File counts under include/lib/share/opt (bounded to 200,000 files per tree).
- Presence of selected headers and libraries in Termux, system and vendor locations.
- Presence of common NDK directory-layout candidates.

## Reference evidence

`evidence/sysroot/termux-s26.json` records the observed reference environment:

- Android 17, API 37, ABI `arm64-v8a`.
- Termux `ndk-sysroot` package 29-2, Clang 21.1.8-2, libc++ 29.
- Clang default target `aarch64-unknown-linux-android30`.
- No standard NDK `toolchains/llvm/prebuilt/` layout was found in the inspected Termux prefix.

This confirms a useful native Bionic development environment, but not a full Android NDK distribution.

## Limits

- Device API level is not proof of sysroot API coverage.
- Directory counts and selected-file presence do not prove completeness.
- This first version does not hash all headers/libraries, resolve symlinks, or validate symbol/API availability.
- It does not compare against Google's official NDK contents or prove that all third-party build systems can use the prefix.
- `api_coverage` and `sysroot_completeness` intentionally remain `UNKNOWN` / `NOT_ESTABLISHED`.
