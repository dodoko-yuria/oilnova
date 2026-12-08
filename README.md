# Oilnova

Independent source patchset for [Kilonova](https://github.com/bezeza/Kilonova), based on Supernova. AGPL-3.0; upstream attribution and license remain in the corresponding source.

## Patches

- **001 Identity:** Oilnova application ID and launcher labels.
- **002 Disable animations:** use the original Kilonova disabled-animation paths by default and after restoring preferences; hide transition settings and remove the onboarding question and process animator-scale override. No custom animation engine, wallpaper, inset, icon-rendering or drag-picture patches. Android system animations and native widget behavior remain system-controlled.

- **003 Remove drawer edge fade:** remove the top and bottom gradient from the app drawer and its search results, including adjacent tab previews. Leave layout and scrolling unchanged and skip offscreen rendering when both fades are zero.

## Build

The initial baseline is pinned to Kilonova `v0.3.2-fork.1` (commit `afa80f8267b83a5da9bdc1ae1f314e198fb466ae`). Changes are validated against exact source anchors. GitHub Actions runs unit tests and the release build on pushes to main, signs and verifies the APK, and publishes it alongside corresponding source via Releases. Version code is 10000 + run number to avoid downgrading earlier Oilnova builds.

After recreating the repository, configure these Actions secrets with the **original** signing key to keep update compatibility:
- OILNOVA_KEYSTORE_BASE64
- OILNOVA_STORE_PASSWORD
- OILNOVA_KEY_ALIAS
- OILNOVA_KEY_PASSWORD

No unsigned release is published. Do not commit the signing key.
