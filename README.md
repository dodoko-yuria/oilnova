# Oilnova

Independent source patchset for [Kilonova](https://github.com/bezeza/Kilonova), based on Supernova. AGPL-3.0; upstream attribution and license remain in the corresponding source.

## Patches

- **001 Identity:** Oilnova application ID and launcher labels.
- **002 Animation settings:** stock Kilonova animation switch and related settings are available; animations default to disabled. The first-run animation question has been removed upstream. No custom animation engine.

- **003 Drawer edge fade:** optional toggle in drawer settings, off by default. Applies to the app list, in-drawer search results and adjacent tab previews. No layout changes; zero fades skip offscreen rendering.

- **004 Minimal animations:** only stock icon press/release scale is allowed when both switches are enabled. Disabling animations also removes drawer/category transitions, drag pickup enlargement, flight/drop and fade, extra drag shadow, and folder grid item transitions. A static drop picture bridges the asynchronous workspace/dock model update with a bounded fallback. Full animation mode retains upstream behavior; press feedback respects the Android animator duration scale, as in the new upstream.

- **005 Adaptive content scale:** 50–120%, default 100%. Keep the mask size and transform split-layer art together on flat plates. Gradient backings remain fixed. Standard unthemed adaptive icons only; icon packs, glass and Original remain unchanged.

- **006 Instant widget panel:** use upstream instant sheet settling and snap workspace transforms directly when animations are disabled. Keep gesture-driven interaction and the original full-animation mode.
- **007 Hide settings tabs:** Labs toggle, off by default. Hide the Settings/Style bottom bar and retain the Style entry and Back navigation, with corrected navigation insets.

- **008 Instant transient messages:** remove Material Snackbar slide and fade durations when launcher animations are disabled, including in minimal mode. Keep Undo, anchors, callbacks, accessibility timeout and full-animation mode.

- **009 Stable navigation insets:** keep the navigation bar's reserved geometry during unlock and temporary hiding so desktop icons and dock do not jump. Preserve status-bar visibility, wallpaper, keyboard inset dispatch and the original window styling.

- **012–013 Search links:** recognize HTTP(S) links and query installed activities for direct handlers.
- **014 Style back button:** return from Style to the Settings list using the toolbar arrow.
- **015–022 Link results and compatibility:** show the default or best matching app on the left and up to three other URL handlers on the right. The URL stays on one line and can be swiped horizontally. Icons retain their original appearance. Only activities matching the URL are offered; the full installed-app list, overflow count and clipboard fallback are removed. A tap sends the URL directly to the selected activity. Package-scoped queries also check declared handlers that Android may omit from the global web-link query. Link icons use equal visual sizes. Android may limit which apps support a given link.

- **023 Fast link results:** show the system's link handlers immediately in the background search tier, then check other installed packages after 120 ms of inactivity. Cancel obsolete searches and cache complete results for up to 15 seconds while the app list is unchanged.

## Build

The baseline is pinned to the latest stable Kilonova release, `v0.3.6-fork.1.11` (commit `873191476f9c690ccc65f9764ae3c98c2910c36c`). Changes are validated against exact source anchors before they are applied. GitHub Actions runs unit, static-analysis, lint, build and emulator tests on pushes and pull requests. The release workflow repeats the build checks, signs and verifies the APK, and publishes it alongside the corresponding source via Releases. Version code is 10000 + run number to avoid downgrading earlier Oilnova builds.

After recreating the repository, configure these Actions secrets with the **original** signing key to keep update compatibility:
- OILNOVA_KEYSTORE_BASE64
- OILNOVA_STORE_PASSWORD
- OILNOVA_KEY_ALIAS
- OILNOVA_KEY_PASSWORD

No unsigned release is published. Do not commit the signing key.
