# Weavelet S7

An API 28 compatibility port of [Weavelet](https://github.com/celestialtaha/Weavelet)
for evaluation on the Suunto 7. It is not yet a verified watch build.

## Port status

- Pinned upstream: v1.3.5, commit `6f7dbc70c342c1bac3f89496acabb1da59567a16`
- License: Apache-2.0; see [LICENSE](LICENSE) and [UPSTREAM.md](UPSTREAM.md).
- Device baseline: Wear OS on Android 9, API 28, ARM32.
- Source changes: distinct application id, API 28 minimum, and legacy
  MediaStore URI fallback for API 28.
- Build, installation, background control, and workout coexistence: pending.

The app declares no internet permission and is marked standalone. Source
implements a Media3 `MediaSessionService`, so platform media controls are an
intended route; this has not yet been verified on the Suunto 7. A tile is also
declared, but needs to be added to the watch's tile carousel by the user. The
watch-face complication is a status/launch affordance, not a promise of direct
play/pause controls on every watch face.

## Build

Build prerequisites and commands will be documented after a reproducible
debug build. Do not install an APK until its manifest, minimum SDK, signing
identity, and checksum have been reviewed and the watch installation gate is
approved.
