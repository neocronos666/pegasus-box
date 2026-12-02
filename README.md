# Pegasus Box Multilingual

**Community-maintained multilingual adaptation of [Pegasus Box](https://github.com/ZagonAb/pegasus-box) for [Pegasus Frontend](https://pegasus-frontend.org/).**

> **Release candidate / versión candidata:** `1.0.0-rc.1` on `feat/i18n`. No GitHub Release, stable tag, or upstream pull request has been published.

## Screenshots / Capturas

Actual screenshots from the multilingual fork / Capturas reales del tema multilenguaje.

### Español — Biblioteca y selección de idioma

![Biblioteca de juegos en español](docs/screenshots/pegasus-es-library.jpg)

![Selector de idiomas](docs/screenshots/pegasus-es-language-menu.jpg)

### Español — Filtros y notificaciones

![Filtros de juegos en español](docs/screenshots/pegasus-es-filters.jpg)

![Notificaciones traducidas al español](docs/screenshots/pegasus-es-notifications.jpg)

### Português — Notificações

![Notificações traduzidas para português](docs/screenshots/pegasus-pt-notifications.jpg)

## Features / Características

- Language picker with saved preference (Pegasus `api.memory`).
- Translated library, filters, search, game details, statistics, music controls and notifications.
- Six included languages; fallback to English for missing UI strings.
- Non-modal language and exit controls to avoid popup focus deadlocks.
- No changes to games, assets, ROMs, or launch commands.
- Use **Esc/Back** from the collections screen to open the **native Pegasus settings menu**.

## Language status / Estado de idiomas

| Language | Code | Status |
| --- | --- | --- |
| English | `en` | Human-tested |
| Español | `es` | Probado por personas |
| Português | `pt` | Human-tested |
| Français | `fr` | AI-assisted draft; awaiting human review |
| Deutsch | `de` | AI-assisted draft; awaiting human review |
| Italiano | `it` | AI-assisted draft; awaiting human review |

Human-tested means the language was used by people in the application. This does **not** mean a full native-speaker linguistic audit has been completed. Initial translations were AI-assisted.

**Nota:** las descripciones y los títulos de cada juego provienen de sus metadatos, por lo que el tema no los traduce automáticamente.

## Installation / Instalación de la versión de pruebas

For Pegasus Frontend installed as a Flatpak:

```bash
THEMES="$HOME/.var/app/org.pegasus_frontend.Pegasus/config/pegasus-frontend/themes"
mkdir -p "$THEMES"
git clone --depth 1 --branch feat/i18n \
  https://github.com/neocronos666/pegasus-box.git \
  "$THEMES/pegasus-box-multilingual"
```

In Pegasus, select **Pegasus Box Multilingual** in the theme settings. Keep the original theme installed separately.

To update the development copy, **close Pegasus first**:

```bash
git -C "$THEMES/pegasus-box-multilingual" pull --ff-only
```

## Documentation / Documentación

- [Changelog](CHANGELOG.md)
- [Versioning policy / Versionado](docs/VERSIONING.md)
- [Test plan / Pruebas humanas](docs/TESTING.md)
- [Release checklist / Publicación](docs/RELEASE_CHECKLIST.md)
- [Contribute translations / Traducir](docs/TRANSLATING.md)

To validate the dictionary:

```bash
python3 tools/validate_translations.py
```

## Credits / Créditos

**Original theme and design:** **Gonzalo Abbate (ZagonAb)** — [ZagonAb/pegasus-box](https://github.com/ZagonAb/pegasus-box).  
**Multilingual adaptation and development:** **Sergio Silvestri (neocronos666)** — [neocronos666/pegasus-box](https://github.com/neocronos666/pegasus-box).  
**Translations:** Initial AI-assisted translations, with human testing as described above; future contributors are credited through GitHub commits and PRs.

This is an **unofficial community derivative**, not an official Pegasus Box release.

The upstream README identifies the theme license as **CC BY-NC-SA 4.0**; the derivative retains attribution and share-alike/noncommercial terms. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Third-party asset licensing can differ.

### Original third-party asset credits

Upstream credits include [RetroArch Assets](https://github.com/libretro/retroarch-assets) (icon resources under CC-BY-4.0) and [Iconify](https://icon-sets.iconify.design/) (individual icon licenses may vary). All original artwork attribution and rights remain with their respective owners.

### Supporting the original author / Apoyar al autor original

[PayPal](https://paypal.me/ZagonAb) · [Liberapay](https://liberapay.com/Gonzalo) · [Ko-fi](https://ko-fi.com/zagonab)

---

## Resumen en español

**Pegasus Box Multilingual** agrega seis idiomas a Pegasus Box, un tema creado originalmente por Gonzalo Abbate. Inglés, español y portugués ya fueron probados por personas; francés, alemán e italiano todavía requieren revisión humana. La publicación estable y la propuesta de integración al original se harán **después de completar las pruebas finales**.
