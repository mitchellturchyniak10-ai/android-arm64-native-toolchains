# Security Policy

## Scope

This repository contains build instructions, adapter code, evidence, manifests, and a limited number of native executable artifacts. Security reports may concern source code, build scripts, release assets, dependency provenance, supply-chain integrity, or accidental exposure of sensitive information.

## Reporting a vulnerability

Please do not publish an exploitable vulnerability or sensitive details in a public issue.

Use GitHub's **Private vulnerability reporting** feature for this repository if it is enabled. If it is unavailable, contact the repository owner through the private contact route shown on the GitHub profile and ask for a secure reporting channel. Do not send secrets, private keys, access tokens, or personal data in an ordinary public issue or pull request.

Include, when safe:

- A concise description and affected commit, release, path, or artifact hash.
- Reproduction steps and required device/API/Termux context.
- Expected and observed behavior.
- Impact assessment and a suggested mitigation, if known.
- Whether the issue is publicly known or actively exploited.

Avoid attaching weaponized proof-of-concept code or real user data. A minimal, non-destructive reproducer is preferred.

## Response expectations

This is a community project without a guaranteed staffed security response team or published service-level agreement. The maintainers will assess reports as resources permit, may request clarification, and will coordinate a fix and disclosure when feasible. Do not assume a report has been received until you receive an acknowledgement.

## Artifact integrity

Verify downloaded artifacts against the SHA-256 value in the corresponding manifest. A matching hash establishes byte identity with that manifest only; it does not establish that the artifact is safe, reproducible, or compatible with your device. Report mismatches privately before executing the artifact.

## Supported versions

Only versions and commits explicitly listed in repository manifests or GitHub Releases are in scope for project-maintained artifact qualification. Unreleased local experiments are not supported releases.
