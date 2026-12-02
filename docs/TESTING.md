# Human acceptance test / Pruebas de aceptación

**Source version:** `1.0.0` (stable source; GitHub Release handled separately).  
**Validation environment:** Linux desktop running Pegasus Frontend 0.15 Alpha 15 (Flatpak) with an emulator backend. Tests should also be repeated on other Pegasus-supported configurations where possible.  
**Status:** English, Spanish, and Portuguese have been **human-tested**, and the maintainer reported the final version working correctly. The checklist below remains a reproducible regression suite; it is not a claim of independent automated certification.

## Acceptance checks

For **English (`en`), Spanish (`es`) and Portuguese (`pt`)**:

- [ ] Theme loads normally and keeps launching games.
- [ ] Language selector opens/closes without freezing or trapping input.
- [ ] Visible labels, detail cards, filter labels, and notification titles/messages match chosen language.
- [ ] Native Pegasus settings menu opens with Esc/Back from collections.
- [ ] Search, Favorites, sorting/filter controls, controller/keyboard navigation work.
- [ ] Exit confirmation works for both Yes and No; No restores full responsiveness.
- [ ] Language selection persists after restarting Pegasus.
- [ ] Images/videos (when present) display; broken or missing external assets are documented separately.
- [ ] No critical new QML errors, crashes, or deadlocks in `lastrun.log`.

For **French (`fr`), German (`de`) and Italian (`it`)**:

- [ ] At least one human reviews the naturalness of each language; note reviewer or issue.
- [ ] Fix errors found and repeat a smoke test of selector, filters, detail cards and notifications.

**Release criterion:** reported blockers resolved and remaining translation review status disclosed. French, German and Italian may be distributed as clearly labelled AI-assisted drafts; do not claim they were human-verified.

## Tester report template

```text
Version/commit:
Pegasus version / OS:
Language:
Tester (optional):
Checks performed:
Passed:
Failed:
Screenshots / log:
Reproduction steps:
```

**Example log command for Pegasus Frontend Flatpak on Linux** (run it on the machine where Pegasus is installed):

```bash
LOG="$HOME/.var/app/org.pegasus_frontend.Pegasus/config/pegasus-frontend/lastrun.log"
grep -Ei 'error|warning|qml|binding|loop|focus' "$LOG" | tail -80
```

## Previously observed and addressed

- QtQuick Controls popup/dialog could leave input blocked after cancel/dismiss; replaced with inline controls.
- Language selector overlapped header; moved beneath title.
- Esc/Back from collections was consumed by the theme; now passed through to Pegasus.
- Basic information labels and dynamic notifications were originally in English.
- Some game-system icon assets may be missing independently of localization.

These issues were reported fixed during manual application testing. The full regression checklist remains available for subsequent platforms and releases.
