# Changelog

The app's version and the kit's version (`KIT_VERSION`) are released
together under one tag.

## 0.1.8 — 2026-12-22

- **`install.sh` replaces the program folder in one step.** It deleted the old
  one before it copied the new one; a full disk in between left no program.
  Apps made from the template should take this over.
- `tests/install.sh` installs, updates, fails and uninstalls in a throwaway
  home.
- Releases are checked against the key list of the main branch. The kit is
  unchanged (still 0.1.6).

## 0.1.7 — 2026-12-18

- The README names the latest release again (it said v0.1.3), and
  `tools/check-version.sh` now compares a README's "Latest release" line, where
  there is one, with `kiwi.manifest`. Apps made from the template get the same
  check. The kit is unchanged (still 0.1.6).

## 0.1.6 — 2026-12-18

- **Kit 0.1.6: About names the developer and credits kiwi-icons.** `AppInfo.developer`
  (optional) is the developer line. Every app's About credits kiwi-icons for its
  icon, since the kit draws every icon with kiwi-icons' `kiwi_icon.py`. On
  libadwaita before 1.5 the About opens as the older About window. kiwi-server's
  app moves onto the kit's About with this (it had its own, with the credit).

## 0.1.5 — 2026-12-09

- **Kit 0.1.5: the hotspot glyph.** `kit/kiwi_icon.py` is kiwi-icons' current
  copy, which adds the `hotspot` glyph and its hue. Kiwi Hotspot needs it for
  its own icon; nothing else in the kit changed.
- **UI rule 1: a setting for light or dark is allowed as the exception.** An app
  may offer one in its Preferences (*Follow the system*, *Light*, *Dark*) and
  starts with *Follow the system*. kiwi-server's app has had it; the rule said
  no app does (the owner, 1 December 2026: it stays).

## 0.1.4 — 2026-11-22

- **Kit 0.1.4: the notice bar** (`kit.notice.Notice`), under the header: a line
  of news the user may act on, one button, and ✕. ✕ hides it until the news
  changes. The first use: Kiwi Proxy, Kiwi Fox and Kiwi Custodia say when the
  snapshot folder holds newer copies, with **Import**. Adw.Banner has one
  button and no ✕, so the kit has its own; it looks like one and works on
  libadwaita 1.5.
- UI rules (9): a notice is for news, a banner for a problem that blocks.
- The example app: **Show the Demo Notice** in the menu.

## 0.1.3 — 2026-11-20

- **Kit 0.1.3: the job strip without the kit's settings.** `JobArea()` takes
  no store: an app that keeps its settings itself (kiwi-server's, until it
  moves onto the kit whole) can show the filling kiwi and the output pane. The
  output then opens only when a job fails, or by its button.

## 0.1.2 — 2026-11-19

- **Kit 0.1.2: no toast for every icon change.** Choosing colours and
  styles one after the other to compare them stacked up toasts. The hint
  that the app grid may show the icon only after logging in again is now a
  line under "Appearance"; a toast appears only when the icon could not be
  changed.
- UI rules: buttons that act on the ticked rows of a list sit in the list's
  header, not in the main menu.

## 0.1.1 — 2026-11-19

- **Kit 0.1.1: the stock icon keeps its colour in Flat and Night.** With
  "the app's own" icon chosen, Flat and Night were drawn in the glyph's hue
  (blue for the template) while Classic showed the stock file (green).
  `AppInfo.stock_colorway` names the stock icon's colourway.

## 0.1.0 — 2026-11-19

- **The kit, 0.1.0**: `AppInfo`, the settings file, the remembered window
  size, the worker, the header bar with menu (Help, About), About,
  Preferences with Appearance (app icon chooser from kiwi-icons) and Window,
  and the job strip with the filling kiwi and the output pane.
- **The example app**: notes, with a command and a window.
- **Tools**: `new-app.sh` renames a copy into your app; `kit-update.sh` and
  `kit-check.sh` keep an app's copy of the kit unmodified; `check-version.sh`.
- **UI rules**, accepted on 2026-11-19.
