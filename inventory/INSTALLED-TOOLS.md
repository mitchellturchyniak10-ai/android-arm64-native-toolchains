# Installed native build tools

These versions were observed in the Termux environment on 2026-12-08. They are installed open-source packages/tools, not binaries independently built or redistributed by this repository.

| Component | Observed version | Role |
|---|---|---|
| Clang | 21.1.8 | C/C++ compiler |
| LLVM / LLD | 21.1.8 | Object utilities and linker |
| Rust / Cargo | 1.96.0 | Rust compiler and package/build manager |
| GN | 2405 (e44942b445d9) | Build-file generator |
| Ninja | 1.13.2 | Build executor |
| CMake | 4.3.4 | Build-system generator |
| Python | 3.13.13 | Build scripting |
| Git | 2.54.0 | Source/version control |
| ndk-sysroot | 29-2 | Android headers and libraries |

Rust host triple: aarch64-linux-android.
Clang default target observed during qualification: aarch64-unknown-linux-android30.

Termux prefix: /data/data/com.termux/files/usr (device-specific; do not hard-code this path in portable scripts).

The installed ndk-sysroot package is not a complete NDK distribution. It does not provide the conventional toolchains/llvm/prebuilt/<host>/ tree.
