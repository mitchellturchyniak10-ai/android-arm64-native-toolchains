# Release Checklist

An artifact must not be described as portable, supported, or runtime-qualified beyond the evidence actually collected.

## Before a release

- [ ] Source URL and immutable source revision recorded.
- [ ] Working-tree state and ordered patch set recorded.
- [ ] Build host, tool versions, sysroot, target ABI/API, CPU baseline, flags, and commands recorded.
- [ ] Source and dependency license review complete; all required notices included.
- [ ] No credentials, private data, proprietary files, model weights, or unrelated artifacts included.
- [ ] Every output file and symlink target inventoried.
- [ ] SHA-256 and byte size recorded for every file.
- [ ] ELF class, machine, type, interpreter, SONAME, `DT_NEEDED`, and RUNPATH/RPATH inspected.
- [ ] Dependency closure resolved and redistribution status documented.
- [ ] Device-specific paths, CPU features, GPU requirements, and API limits disclosed.
- [ ] Runtime tests performed for every claimed runtime path.
- [ ] Clean extraction/staging test passed.
- [ ] Rebuild/reproducibility status recorded separately from runtime status.
- [ ] Manifest validates against the repository schema.
- [ ] Human guide, agent instructions, inventory, status JSON, and release notes updated.

## Release asset layout

Prefer a versioned archive containing:

- `bin/` executable files;
- `lib/` required redistributable shared libraries, if licensing permits;
- `licenses/` and third-party notices;
- `manifest.json` with provenance and checksums;
- `README.txt` with installation, invocation, compatibility, and removal instructions.

Do not bundle Android system libraries that are supplied by the operating system. Do not bundle Termux libraries without license and redistribution review. Preserve symlink relationships or document an equivalent layout.

## After publishing

- [ ] Download the published asset and verify its checksum.
- [ ] Confirm release notes and manifest are accessible.
- [ ] Record the release URL, tag, asset hashes, and publication date.
- [ ] Update `project-status.json` only for claims supported by the release evidence.
- [ ] Keep previous release assets and their manifests immutable; issue a new release for corrections.

## Rollback / withdrawal

If an artifact is found to be unsafe, incorrectly licensed, corrupted, or materially misrepresented, stop recommending it, document the issue, and withdraw or replace it through a new, traceable release action. Preserve the historical record and explain the reason; do not silently rewrite provenance.
