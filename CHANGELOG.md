# Changelog

Changes in this repository refer to the **unofficial multilingual fork** of [Pegasus Box](https://github.com/ZagonAb/pegasus-box). The original theme and author remain credited. Multilingual adaptation and maintenance: Sergio Silvestri (neocronos666).

This project uses version labels explained in [docs/VERSIONING.md](docs/VERSIONING.md).

## [1.0.0] — 2026-12-02 (stable source; GitHub Release pending)

### Added
- Multilingual interface dictionaries with English fallback.
- Six selectable languages: English, Spanish, Portuguese, French, German, Italian.
- Persistent per-theme language preference using Pegasus `api.memory`.
- Localization of library, searches, filters, game details, notifications, and selected music controls.
- Inline language chooser and inline exit confirmation.
- Contributor documentation and acceptance-testing instructions.

### Changed
- Translated dynamic notification titles, messages and milestone messages.
- Retained internal English filter identifiers to prevent changes in filter behavior.
- Allowed native Pegasus Esc/Back menu handling from the collections screen.
- Updated theme identification to distinguish the multilingual fork.

### Fixed
- Language selector overlap with the collection title.
- Input/focus loss observed when dismissing QML modal popup/dialog controls.

### Known limitations
- Game title/description languages are controlled by external metadata, not the theme.
- French, German and Italian contain AI-assisted translations still pending human review.
- Further platform-specific testing and community feedback are welcome.

### Testing status
- **Human-tested:** English, Spanish, Portuguese (maintainer confirmation, 2026-12-02).
- **Pending human review:** French, German, Italian.
- The stable source version is prepared. The GitHub Release is a separate pending step.
