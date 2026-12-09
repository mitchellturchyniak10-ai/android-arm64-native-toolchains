# ELF Inspector

## Status

The initial read-only ELF inspector is implemented and unit-tested on the project's ARM64 Android/Termux reference environment. Its adapter lifecycle is `IMPLEMENTED_UNQUALIFIED`; the static inspection operation passed its declared tests. It is not a dependency resolver, Android API-level detector, security scanner, or runtime compatibility test.

## Usage

From the repository root:

```sh
python3 scripts/inspect_elf.py path/to/program
```

The command prints JSON to standard output. To save a report, supply a path that does not already exist:

```sh
python3 scripts/inspect_elf.py path/to/program --output evidence/elf/my-program.json
```

The script refuses to overwrite an existing report. It uses `readelf` and Python's SHA-256 implementation. It does not execute, load, or modify the inspected binary. Symlinks are resolved and both the input and resolved paths are recorded.

## Captured fields

- Input and resolved paths, symlink status, byte size, SHA-256.
- ELF class, byte order, OS/ABI, ABI version, type, machine and entry point.
- Requested program interpreter.
- `DT_NEEDED`, SONAME, RPATH and RUNPATH.
- Android-related note lines where present.
- A heuristic AArch64 Android candidate flag.

## Evidence example

`evidence/elf/vulkan-shaders-gen.json` is a static inspection report for the currently published artifact. It records ELF64/AArch64, `/system/bin/linker64`, dependencies `libc.so`, `libc++_shared.so`, `libdl.so`, and `libm.so`, and the published SHA-256.

## Important limits

- `DT_NEEDED` names are not proof that libraries exist or can be loaded.
- The report does not resolve library search paths or transitive dependencies.
- It does not infer the minimum Android API level reliably.
- AArch64 + `/system/bin/linker64` is a classification heuristic, not a compatibility guarantee.
- Static inspection PASS does not imply runtime PASS, source reproducibility, safety, or portability.
- Do not use `ldd` as a substitute on untrusted binaries; this inspector deliberately uses static `readelf` output.

## Tests

Run:

```sh
python3 -m unittest discover -s tests -v
```

The tests cover header, interpreter, NEEDED, SONAME, RPATH and RUNPATH parsing. Additional integration tests should be added for malformed, stripped, non-ELF and symlink inputs before broad qualification.
