# Release checklist — Pegasus Box Multilingual

**Target:** `v1.0.0` (GitHub Release pending)  
**Source version:** `1.0.0`  
**Date prepared:** 2026-12-02

## Before merging to `main`

- [x] Acceptance reported by the maintainer for the working theme (see [TESTING.md](TESTING.md)); not a multi-platform automated qualification.
- [x] Previously reported critical focus/navigation bugs resolved in the tested environment; limitations documented.
- [x] English, Spanish and Portuguese reported human-tested.
- [x] French, German and Italian explicitly described as pending human review until validated.
- [x] Translation key and placeholder equivalence verified; Python script available for local recheck.
- [x] Theme behavior reported working by the maintainer, including navigation, selection and notifications.
- [x] License attribution, developer credits, README and multilingual screenshots reviewed.
- [x] Update `theme.cfg` to `1.0.0`.
- [x] Update `CHANGELOG.md` with version-close date and fixes.

## Publication

- [ ] Merge tested branch into fork's `main`.
- [ ] Confirm exact `main` SHA and create signed/annotated or lightweight Git tag `v1.0.0` as appropriate.
- [ ] Publish GitHub Release `v1.0.0` with release notes, install instructions and language review statuses.
- [ ] Open PR(s) to `ZagonAb/pegasus-box` **after** fork release, using the requested contribution strategy (infrastructure then translations, if upstream prefers).
- [ ] Clearly acknowledge Gonzalo Abbate as original theme author and Sergio Silvestri (neocronos666) for multilingual development.

**Version-close authorization:** maintainers approved closing the tested version on 2026-12-02. Git tag, GitHub Release and upstream PR remain tracked separately until actually completed.
