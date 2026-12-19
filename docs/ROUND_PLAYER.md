# Round player proposal · issue #7

**Candidate for an adaptation, not an installable Suunto 7 release.** [TeenyTune](https://github.com/AweSanjam/TeenyTune/tree/46261a062d2e23366749043723f7d9f10e09d0ac) is MIT licensed. Preserve the copyright and license in any adaptation. Reviewed at commit 46261a06. The [watch screens](https://github.com/AweSanjam/TeenyTune/tree/46261a062d2e23366749043723f7d9f10e09d0ac/docs/screens) illustrate the upstream UI only.

## Why this base

| Source reviewed | Strength | Gap |
| --- | --- | --- |
| TeenyTune | Round menu fits rows to the display arc. Touch scrolling, volume, queue, shuffle, repeat, Bluetooth route detection, standalone Media3 playback and a matching selective sender are already connected | Both modules require API 33. Phone currently selects and sends files without playing them |
| [Myusiq](https://github.com/sreejith19931/Myusiq/tree/4d54b0c5990c554a460ebfa749eb58b9988c2125) | Full Pixel library player | Companion control alone cannot play saved tracks on an unpaired run |
| [Windkracht8](https://github.com/Windkracht8/WearMusicPlayer/tree/1c8f7cf4207f215c0dad402096ae8df09af38a7a) | Native offline player and playlist sync | Watch minimum 30, additional Wear libraries and network transfer logic. Upstream moved to Codeberg |

## Proposed workflow

1. On Pixel choose local albums or folders through Android's document picker. Preserve only selected URI grants. Browse and play the full chosen library on the Pixel, with background controls. Checking tracks for transfer must be separate from playing or adding a folder.
2. Select a subset, name the playlist and show count, size and free space. Explicit Send copies only those files to the paired Suunto 7. Require an unambiguous nearby watch and matching app identity and signer on both devices per [Data Layer rules](https://developer.android.com/training/wearables/data/overview). Test pairing and Play services before relying on this path. Keep originals on the phone and never auto-delete songs during sync.
3. On the watch use the independent local library with phone and internet absent. Use A2DP, media buttons and touch gestures without requiring a crown. Keep backlight off. Limit album art and animation work. Keep Suunto and LifeQ independent.
4. Fedora remains an optional import source. Upstream scans an app-specific external import folder on launch and moves files into private storage. The existing generic Music transfer script does not target that folder. Avoid upstream's overwrite behavior. Require unique filenames, partial-file cleanup, checksum validation and the project storage reserve.

## Engineering checks before a trial

- A source port requires more than a manifest change. MainActivity constructs Feedback at startup. Its [predefined vibration](https://developer.android.com/reference/kotlin/android/os/VibrationEffect.html) needs API 29. Use a short API 26 one-shot fallback on API 28. Audit audio routes, dependencies, notification behavior, UI and foreground playback on Android 9. Avoid suppressed SDK checks.
- Pixel module uses Android 13 typed intent extras. Verify Pixel Android version before install or add appropriate fallbacks. Use a distinct shared application ID, one local signing key, no upstream signing identity, no debug-key distribution. No new server.
- Test MP3 first, then AAC/M4A, FLAC, WAV, Ogg Vorbis and Opus. [Media3 format support](https://developer.android.com/media/media3/exoplayer/supported-formats) depends on codec, container and device. Treat unsupported files individually. Retain the original and offer separate compatible copies only with approval. No subscription downloads or protected media extraction.
- Build both artifacts, lint for unsupported APIs and inspect merged permissions, package, minimum SDK, ARM libraries, hashes and signer. Test round API 28 launch, partial transfer recovery, duplicate names, playlist persistence and file selection. Check three transferred tracks from a larger library, verify unselected files stay on phone, then run [offline and GPS tests](TEST_PLAN.md).
- No health permissions or service changes. Preserve existing players. Stop on failure. Before uninstall preserve playlists and originals since uninstall removes private copies. Remove only the trial pair with approval and verify existing apps remain intact.

Design approval, installation on each device and actual transfer are separate decisions. Quky passed a brief local play/pause check. See [trial evidence](MUSIC_OPTIONS.md).
