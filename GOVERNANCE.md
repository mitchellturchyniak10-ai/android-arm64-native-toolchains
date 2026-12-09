# Project Governance

## Project direction

The project prioritizes open-source, source-first, reproducible native ARM64 Android/Bionic build infrastructure. Provenance, licensing, security, and accurate qualification take precedence over the number of supported tools or published binaries.

## Maintainers

The GitHub repository owner currently acts as the initial project maintainer and release approver. Additional maintainers and delegated permissions should be named explicitly in this file before they are relied upon.

## Decision process

- Routine documentation and test improvements may be reviewed as ordinary pull requests.
- New toolchain adapters require source references, license review, tests, and documented platform constraints.
- New binary artifacts and releases require provenance, dependency closure, license review, checksums, and runtime qualification appropriate to the claims made.
- Changes to project scope, licensing, release policy, or security policy require explicit maintainer approval and a recorded rationale.
- Unresolved objections or missing evidence must be recorded; silence is not approval.

## Release authority

Only the project maintainer may approve official release assets. Automated agents may prepare changes and evidence but must not independently broaden release claims, bypass license review, or publish unqualified artifacts.

## Licensing changes

The root MIT license applies to original repository-authored material unless otherwise stated. Third-party materials retain their own license and notices. Any change to the repository's licensing model must be explicitly documented and reviewed before adoption.
