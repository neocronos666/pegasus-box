# Version policy / Política de versiones

This document governs **neocronos666/pegasus-box** only. The fork is versioned independently from ZagonAb's original theme.

## Planned versions

- **`1.0.0-rc.1`** — current **candidate for human acceptance testing**, identified in `theme.cfg`. This is **not** a Git tag or public Release.
- **`v1.0.0`** — intended first stable tag and GitHub Release, **only after** the full acceptance checklist is completed.
- Subsequent fixes: `v1.0.1`, `v1.0.2`; compatible improvements: `v1.1.0`; potentially incompatible changes: `v2.0.0`.

Version strings in `theme.cfg` omit the `v` prefix; Git tags and releases use `v` (e.g. `version: 1.0.0` and `v1.0.0`).

## Branches / Ramas

- `main` — remains unchanged until acceptance. The stable release will be made from this branch after merging the tested development changes.
- `feat/i18n` — development and release-candidate testing. Do not publish tags or GitHub Releases from here without a separate explicit decision.
- The upstream repository and any upstream pull request are **separate** from the fork's own release.

## Release procedure (not yet executed)

1. Test the candidate with the [acceptance checklist](RELEASE_CHECKLIST.md).
2. Correct any blockers in `feat/i18n`; if changes are substantial, increment candidate number to `1.0.0-rc.2` or later.
3. Review license/credits, translation statuses, change log and instructions.
4. Change `theme.cfg` to `version: 1.0.0` and update the changelog.
5. Merge reviewed code into the fork's `main`.
6. Create tag `v1.0.0` on the intended commit and publish the fork's GitHub Release.
7. Propose changes upstream via one or more **pull requests**, with `ZagonAb/pegasus-box:main` as base, documenting original author attribution and local test evidence.

No PR has been opened upstream as of this document. Creating a fork or publishing a release **does not** change the original project.
