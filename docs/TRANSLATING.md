# Internationalization / Traducciones

This is an **unreleased experimental change** on `feat/i18n`. The original Pegasus Box is by Gonzalo Abbate (ZagonAb); keep attribution and the upstream CC BY-NC-SA 4.0 licensing terms.

## Contribute a language

Open `i18n/translations.js`, copy the English `en` section, choose a new language code (for example `nl`) and translate **only the values**. Add the code and display name to the selector in `CollectionsPanel.qml`. Open a pull request with a screenshot from Pegasus Frontend and mention whether a native speaker reviewed it.

The UI currently ships with `en`, `es`, `pt`, `fr`, `de`, `it`. **All non-English translations were initially generated with AI and are pending review by native speakers.** No translation completeness percentage is tracked. English is the fallback.

## Safety / architecture

* Keep logical filter tokens (`All Games`, `Favorites`, `Last Played`, `Top Rating`, `Year`) unchanged inside models, signals and equality checks. Translate only labels shown to users.
* `root.uiLanguage` is the reactive state; `root.setUiLanguage(code)` updates it and persists `pegasusBoxLanguage` with `api.memory`.
* Game titles, publisher names and description text come from game metadata and are **not** translated by this theme.
* Test keyboard/controller navigation, filters, favorites, search, screenshots, launch commands and theme restart before merging into `main`.

## Audit (2026-12-01)

The original UI has no built-in translations and hardcodes visible English strings across `GameDetailsPanel.qml`, `CollectionTopSection.qml`, `CollectionsPanel.qml`, `GamesGridView.qml`, `GamesListView.qml`, `NotificationDropdown.qml`, `MusicPlayer.qml`, and `RecentActivityPanel.qml`. Several strings are also program logic in `GamesFilter.qml`. Phase 1 localizes common UI labels and adds a theme selector, leaving remaining dynamic notification descriptions for a later pass.
