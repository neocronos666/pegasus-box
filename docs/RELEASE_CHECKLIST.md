# Release checklist — Pegasus Box Multilingual

**Target:** `v1.0.0` (**NOT PUBLISHED**)  
**Candidate:** `1.0.0-rc.1` on `feat/i18n`  
**Date prepared:** 2026-12-02

## Before merging to `main`

- [ ] Full acceptance checklist in [TESTING.md](TESTING.md) completed.
- [ ] All critical bugs resolved; nonblocking issues documented.
- [ ] English, Spanish and Portuguese acceptance results recorded.
- [ ] French, German and Italian explicitly described as pending native-speaker review until validated.
- [ ] `python3 tools/validate_translations.py` passes.
- [ ] UI navigation, favorites, search, game launch, settings and focus recovery confirmed.
- [ ] License, credits, links, README and screenshots reviewed.
- [ ] Update `theme.cfg` from `1.0.0-rc.1` to `1.0.0`.
- [ ] Update `CHANGELOG.md` with actual release date and final fixes.

## Publication (requires separate approval after testing)

- [ ] Merge tested branch into fork's `main`.
- [ ] Confirm exact `main` SHA and create signed/annotated or lightweight Git tag `v1.0.0` as appropriate.
- [ ] Publish GitHub Release `v1.0.0` with release notes, install instructions and language review statuses.
- [ ] Open PR(s) to `ZagonAb/pegasus-box` **after** fork release, using the requested contribution strategy (infrastructure then translations, if upstream prefers).
- [ ] Clearly acknowledge Gonzalo Abbate as original theme author and Sergio Silvestri (neocronos666) for multilingual development.

**No merge, tag, GitHub Release or upstream PR should occur automatically as part of documentation preparation.**
