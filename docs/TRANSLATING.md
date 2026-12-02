# Internationalization / Traducciones

Community translation guide for **[Pegasus Box Multilingual](../README.md)**, an unofficial derivative of [ZagonAb/pegasus-box](https://github.com/ZagonAb/pegasus-box). Preserve attribution to original author **Gonzalo Abbate** and upstream CC BY-NC-SA 4.0 terms.

## Language status — 2026-12-02

| Language | Code | Status |
| --- | --- | --- |
| English | `en` | Human-tested / probado por personas |
| Español | `es` | Human-tested / probado por personas |
| Português | `pt` | Human-tested / probado por personas |
| Français | `fr` | AI-assisted draft; pending human review |
| Deutsch | `de` | AI-assisted draft; pending human review |
| Italiano | `it` | AI-assisted draft; pending human review |

**Human-tested is not identical to native-speaker linguistic review.** The first three languages have been exercised in the running interface by people. Do not describe a translation as native-speaker verified without explicit confirmation.

## Adding or correcting a language

1. Open [`i18n/translations.js`](../i18n/translations.js), copy the English `en` dictionary, and add a code such as `nl`. Translate **values**, not keys.
2. Add the code and display name to the language list in `CollectionsPanel.qml`.
3. Preserve template placeholders `{0}`, `{1}`, etc. and keep the English fallback.
4. Run `python3 tools/validate_translations.py`. It requires only Python 3.
5. Test the language in Pegasus using [TESTING.md](TESTING.md), particularly menus, game details, notification templates and game launch.
6. Submit a PR explaining whether the contribution was AI-generated, human-tested or native-speaker reviewed.

Maintainers may create an **AI-assisted draft** when a new language is requested; mark it pending human review until a speaker checks it. A completion-percentage system is intentionally not used.

## Technical constraints

- `root.uiLanguage` tracks current language.
- `root.setUiLanguage(code)` persists `pegasusBoxLanguage` in `api.memory`.
- `root.uiText(key)` resolves localized strings, with English fallback.
- Preserve logical filter identifiers (`All Games`, `Favorites`, `Last Played`, `Top Rating`, `Year`) in conditions, models and signals; **only translate user-facing labels**.
- Game names, publishers, developers and descriptions originate in external metadata; this theme does not translate those fields.
- Avoid modal QML `Popup`/`Dialog` for the language and quit controls without dedicated focus testing: earlier versions could trap input when dismissed.
- The native Pegasus settings menu opens through Esc/Back; a direct QML method to open it is not part of this fork.

## Development audit

The original theme included hard-coded English interface labels in `GameDetailsPanel.qml`, `CollectionTopSection.qml`, `CollectionsPanel.qml`, `GamesGridView.qml`, `GamesListView.qml`, `MusicPlayer.qml`, `NotificationDropdown.qml` and `RecentActivityPanel.qml`. The multilingual fork translates common labels and generated notification titles/messages, while retaining internal filter logic.

Please report remaining untranslated UI strings with the selected locale, screenshot, Pegasus version and reproduction steps. Do not claim complete linguistic validation solely because dictionary keys match.
