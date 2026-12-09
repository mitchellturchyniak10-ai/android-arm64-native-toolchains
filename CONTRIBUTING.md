# Contributing

Thank you for helping make native ARM64 Android/Bionic builds reproducible and useful to the wider open-source community.

## Before opening a change

1. Read `README.md`, `AGENTS.md`, `docs/HUMAN-GUIDE.md`, and the relevant qualification ledger.
2. Search existing issues and pull requests to avoid duplicating work.
3. Keep the change narrow and describe the user-visible or engineering problem it solves.
4. Confirm that every source, patch, test fixture, and binary has a compatible license.
5. Do not include secrets, personal data, proprietary application files, model weights, caches, or unrelated build outputs.

## Preferred contributions

- Reproducible source build recipes and small build-system adapters.
- Bionic/Android compatibility fixes with upstream references.
- Minimal test programs and raw test evidence.
- Artifact manifests, dependency closure reports, and license inventories.
- Documentation that distinguishes tested behavior from assumptions.
- Compatibility reports for additional Android devices and API levels.

## Change requirements

For code or adapter changes:

- Identify the upstream source revision and explain why the patch is needed.
- Keep patches minimal and separately named; do not edit vendored upstream source without a patch record.
- Include exact commands, relevant environment, tool versions, and expected output.
- Add a regression test where practical.
- Record both positive and negative test results.

For binary or release-asset proposals:

- Do not add large build outputs to Git history by default.
- Provide a complete artifact manifest and dependency closure.
- Provide source and dependency license review.
- Provide SHA-256, ELF metadata, runtime evidence, and a compatibility statement.
- Explain any device-specific paths or CPU/GPU requirements.
- Wait for maintainer review before publishing or replacing release assets.

## Pull request checklist

- [ ] Scope and intended behavior are explained.
- [ ] Source revision and licenses are identified.
- [ ] No secrets, private data, proprietary binaries, or unrelated artifacts are included.
- [ ] Tests and exact results are recorded; unrun tests are marked `NOT_RUN`.
- [ ] Documentation and machine-readable manifests are updated.
- [ ] `python3 scripts/validate_manifests.py` passes when manifests/artifacts are affected.
- [ ] `git diff --check` passes.
- [ ] Compatibility limitations and remaining unknowns are stated.

## Licensing

By submitting a contribution, you agree that your contribution is offered under the repository's MIT license unless the contribution is clearly identified as third-party material under its own license. Preserve all third-party notices. Do not submit material you do not have the right to contribute.

## Review and merge

Maintainers may request changes, additional evidence, license clarification, or narrower scope. A passing build alone does not guarantee acceptance. Security, provenance, portability, and truthful qualification take precedence over adding more artifacts.
