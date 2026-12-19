# Weavelet S7 adaptation

## Source and build

- Upstream: [celestialtaha/Weavelet](https://github.com/celestialtaha/Weavelet), Apache-2.0.
- Pinned source: v1.3.5, commit `6f7dbc70c342c1bac3f89496acabb1da59567a16`.
- Adapted package: `com.itsanuppravin.suunto7revival.weavelet`.
- Build version: `1.3.5-s7.1` (version code 12).
- Device target: Android API 28, ARMv7 (`armeabi-v7a`); project compiles against API 36.
- Local artifact: `toolkit/suunto7-player/app/build/outputs/apk/debug/app-debug.apk` (76 MiB; debug-signed; do not commit).
- APK SHA-256: `c4059908bb3815b1bcd145d3c98f3e6e190fae033082f35279ed7d97f0bd1ace`.
- Debug certificate SHA-256: `5efc6b4000c747ba0fcfde624df6be91394251fb722d90a3e41ba1fa121f0779`.

## Adaptations

1. Lowered the application and library minimum SDK levels from API 29 to API 28.
2. Replaced API 29 `MediaStore.VOLUME_EXTERNAL` access with
   `MediaStore.Audio.Media.EXTERNAL_CONTENT_URI` on API 28.
3. Changed the package id to prevent replacing upstream or other watch players.
4. Restricted native packaging to ARMv7 and removed unused media, network and
   phone data-layer libraries.
5. Removed internet and network-state permissions from the merged manifest.

The APK manifest check shows `READ_EXTERNAL_STORAGE` (runtime permission on
this watch), foreground service and media playback foreground service, wake
lock, vibration, and an AndroidX dynamic receiver permission. No internet
permission is present. The watch uses its system Bluetooth A2DP stack; no app
permission grant for Bluetooth is declared in this APK.

## Functional controls

The upstream code uses Media3 `MediaSessionService`, intended to publish
standard system media controls while playback is active. The app also declares
a Wear OS tile with a play/pause edge action. The tile must be added to the
carousel to test its action. The complication is a status/launch control; its
tap opens the app. The Media3 notification and session have been observed on
the Suunto 7. Phone-to-watch music transfer is not implemented in the pinned
app source; transfer for this trial uses ADB into the public `Music` directory.

## Status and rollback

Build and static APK inspection succeeded. The target was verified as
`salmon`, Android 9/API 28. Installation was approved and completed. The app's
storage-read permission is granted. Its library displayed the MP3 files
already in the public Music directory, and a local track was played.

## Device test evidence

- **Install/launch:** passed. The app is separately installed; other music
  packages remain installed.
- **Local MP3 discovery:** passed. Existing Music-directory files appeared in
  the app library after granting `READ_EXTERNAL_STORAGE`.
- **In-app controls:** the round player screen opened for a local track and its
  playback position advanced.
- **Media session:** passed. Android reported an active Media3 session and
  `PLAYING` state with advancing position.
- **Background and screen off:** passed for a short observation. The session
  remained `PLAYING` after Home and while the display entered Dozing; position
  advanced.
- **System control route:** Android posted a MediaStyle notification with
  previous, pause, and next actions. A system media play/pause key paused the
  session while Weavelet was outside the player screen. The notification UI
  itself was not opened/tapped, so direct touch control in the shade remains
  unverified.
- **Shuffle/repeat:** passed at the app-state level. Shuffle toggled on and
  off; repeat advanced Off → All → One → Off. Settings were left Off.
- **Headphones:** user reports local playback works through headphones. The
  A2DP route was not independently inspected over ADB.
- **Native workout coexistence:** user confirms music played during a native
  Suunto GPS workout. This is user-reported rather than independently observed
  over ADB.
- **Workout save/sync:** user confirms the test workout saved and appeared in
  Suunto App.
- **Not yet verified:** playback with internet disabled, physical notification
  interaction, and sustained battery use.

Phone-to-watch transfer is not implemented in this app version; Fedora ADB is
the available transfer path.

See [ROLLBACK.md](ROLLBACK.md) for the verified-serial uninstall command.
