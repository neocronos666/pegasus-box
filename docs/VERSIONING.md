# Version policy / Política de versiones

This document governs **neocronos666/pegasus-box** only. The fork is versioned independently from ZagonAb's original theme.

## Stable source and future versions

- **`1.0.0`** — first stable **source** version in `theme.cfg`, approved after manual feedback for English, Spanish and Portuguese.
- **`v1.0.0`** — target Git tag and GitHub Release, to be published separately. Unreviewed locales remain explicitly marked as drafts.
- Subsequent fixes: `v1.0.1`, `v1.0.2`; compatible improvements: `v1.1.0`; potentially incompatible changes: `v2.0.0`.

Version strings in `theme.cfg` omit the `v` prefix; Git tags and releases use `v` (e.g. `version: 1.0.0` and `v1.0.0`).

## Branches / Ramas

- `main` — stable source branch. The accepted multilingual changes are integrated here when closing version 1.0.0.
- `feat/i18n` — historical development branch for the multilingual implementation.
- The upstream repository and any upstream pull request are **separate** from the fork's own release.

## Release workflow

1. Review and test the implementation in the development branch.
2. Promote the accepted candidate to version `1.0.0` and merge to the fork's `main`.
3. Create Git tag `v1.0.0` pointing to the accepted stable commit, then publish its GitHub Release.
4. Offer the functionality upstream using a PR with `ZagonAb/pegasus-box:main` as base.

A GitHub Release and an upstream PR are independent actions. French, German and Italian remain AI-assisted drafts pending human review, including after the initial stable source publication.

