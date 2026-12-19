# Offline audio decision · 2026-12-19

Choose by evidence of an actual watch workflow first, then provenance, API and ABI, privacy, cost and transfer effort. **No exact release has passed the complete Suunto 7 test.** Ranking gives the order of investigation, not authorization to install. If Play filters a package out, skip it. Prefer free local files and no account after provisioning.

## Latest trial outcomes

Quky indexed five additional checksum-verified tracks. The owner reported a 60-second wait or Premium prompt, which conflicts with uninterrupted free playback. [Vanilla Music 1.3.2 failed at runtime](MUSIC_TRIAL.md) due to a missing Android appwidget service despite passing static checks. Earlier rankings are historical.

## Watch Play Store check · 2026-12-19

On this Suunto 7, Google Play marked the current versions of Fyn Music Player (com.kk.fynmusicplayer), MP3 Player Local Music WearOS (com.pixelwatch.audioplayer), WearMedia and hk.asc.wearmusicplayer incompatible. The first two remained absent. NavMusic returned a connection error, so eligibility is unresolved.

[Wear Music Player by Quky](https://play.google.com/store/apps/details?id=com.softlink.wearmusicplayer) showed a pending download when opened. No Install button was pressed by the operator. Play completed that queue during inspection. Initiator unknown. Package manager verified version 1.0.0 (28), minimum API 28, target 35, armeabi-v7a, Play installer and unlaunched state. No runtime grants were issued by the operator. Internet and boot permissions are present, shared storage read permission was not listed.

## Quky 1.0.0 · single-track trial

The owner authorized one original MP3. The nested Music/playlists/RevivalTest folder produced no library entry after restart. Moving the same verified file directly to `/sdcard/Android/data/com.softlink.wearmusicplayer/files/Music/SalmonStudy1.mp3` and reopening the idle app displayed its title. The empty test folder was removed. Sync metadata was untouched. The generic transfer script targets a different directory and is not validated for Quky.

The 24-second, 385071-byte sample matched its source SHA-256. Play advanced the progress ring and Android reported Quky MediaPlayer started. A media pause command changed the session to paused. The recognized test copy remains for follow-up. No phone companion was needed for this copy. No changes to permissions, pairing or volume.

Pending: audible Bluetooth output, screen-off endurance, phone and network absence, playlist management, free-tier limits, workout coexistence and saving. Before removing the sample obtain approval and verify its path and checksum. Preserve all other files.

## Phase 2 research ranking

D = publisher claim, C = community, I = inspected, P = plausible only, ? = unresolved. P/S/R means playlists, shuffle, repeat. For every row screen-off, concurrent Suunto GPS/HR and battery/RAM cost are unknown until [tests](TEST_PLAN.md). Background support alone cannot establish screen-off endurance. Unknown includes absence of credible evidence, not a negative result.

| Rank and source | Version, minimum API, native code | Watch UI, local files, transfer | Bluetooth / background / P-S-R | Cost, dependencies and risk |
| --- | --- | --- | --- | --- |
| 1 [WearMedia, Qubin](https://play.google.com/store/apps/details?id=qubin.de.wearmedia) | Play description v4, updated Dec 2 2026. Exact watch split, minimum and ABI ? | D Wear UI, offline MP3 without phone. Pixel companion sends songs and playlists. Fedora folder import ? | D Bluetooth controls, background ?, D/?/? | Proprietary listing with ads and PremiumPlus. Unlimited lists and keep-on-watch premium. Confirm free single transfer and offline cold start without login. Skip radio, EQ and transcoding |
| 2 [Vanilla Music](https://f-droid.org/packages/ch.blinkenlights.android.vanilla/) | I 1.3.2 (13200), API 26, target 34, no packaged native libraries | Phone UI, round layout and launcher ?. D folders and queue. System [MP3 decoder](https://developer.android.com/media/platform/supported-formats), Fedora direct copy. No Internet permission found | P A2DP, I playback service, [playlists](https://github.com/vanilla-music/vanilla) D, shuffle/repeat code hints only | GPL-3.0-only, free. Best inspectable option. Storage writes and tiny controls are material risks |
| 3 [Wear Music Player, hk.asc](https://play.google.com/store/apps/details?id=hk.asc.wearmusicplayer) | Nov 20 2026 listing, exact build/API/ABI ? | D Wear UI, local MP3, offline without subscription. Test Fedora folder import | D earbuds and background sessions, ?/D/? | License, purchase price and first-run account ? Modern Compose UI and claimed DSP savings need verification |
| 4 [Wear Music Player, Softlink](https://play.google.com/store/apps/details?id=com.softlink.wearmusicplayer) | Dec 9 2026 listing, exact build/API/ABI ? | D Wear UI, local phone-free playback, Pixel companion transfers folders/lists. MP3 codec and offline auth ? | P A2DP, background ?, D/?/? | Price/license ?, needs matching phone and watch packages |
| 5 [FastMediaSorter Wear](https://github.com/SerZhyAle/FastMediaSorter_mob_v2/blob/v2.61.2161.649/wear/build.gradle.kts) | Dec 16 2026 tag, source minimum 28, watch ABI ? | [Wear module](https://github.com/SerZhyAle/FastMediaSorter_mob_v2/blob/v2.61.2161.649/docs/FAQ.md) for local media and phone transfers. MP3, standalone login and actual watch delivery ? | Media3 dependency, P A2DP, ?/?/? | Apache-2.0 repository. Release asset labeled standard, no verified watch APK. Network/location permissions and higher API dependency in build warrant review. Avoid scope creep |
| 6 [NavMusic, TurnDaPage](https://turndapage.com/navmusic/) | [Directory](https://www.appbrain.com/app/navmusic-wear-os-offline-mus/com.turndapage.navmusic) reports 2.9.3 Jan 22 2021, Android 5+ and 7.12 MB for listing, **not established for watch** | C Suunto 7 offline local playback, phone/PC via companion or NavExplorer. Wear UI historical | P A2DP, background ?, ?/?/? | Reported removed Apr 8 2024. Legacy paid features and licensing uncertain. Only reconsider a legitimate existing entitlement with verifiable watch package. No mirror |
| 7 Stock Mobvoi NetEase Music | I com.mobvoi.wear.neteasemusic.aw 1.6.4-429.820, min 23 target 25, armeabi-v7a | Firmware only, disabled. Wear package. Local MP3 import, standalone, authentication and regional eligibility ? | P A2DP, background ?, ?/?/? | Proprietary. Internet, network-state changes, wake lock and settings access in dump. Leave disabled. No benefit established |
| Exclude [Spotify](https://support.spotify.com/tz-en/article/spotify-on-wear-os/) and [YouTube Music](https://support.google.com/wearos/answer/11167087?hl=en) | Historical Wear OS 2 support varies. Exact binaries, SDK, ABI ? | Wear UI and account downloads do not establish direct management of personal MP3 folders | Headphone playback intended. Service lists differ from local P/S/R | Account, licensing, catalogue and possible premium dependencies conflict with offline autonomy |

The [Suunto guide](https://us.suunto.com/pages/suunto-7-user-guide) documents offline apps with headphones, exercise media controls and extra drain. It does not certify any current player. [Suunto forum](https://forum.suunto.com/topic/6125/other-uses-for-s7) describes NavMusic transfer. A [Jan 22 2021 Reddit thread](https://www.reddit.com/r/Suunto/comments/l2la2h) suggests WearMedia (indexed excerpt only). A 2020 Play review reports headphone pause issues. Treat all as test leads. XDA searches yielded no verifiable version-specific Suunto 7 evidence. No APK provenance inferred from forums.

## Rejected builds

| Watch source | Inspected API floor | Consequence |
| --- | --- | --- |
| [Windkracht8 WearMusicPlayer](https://github.com/Windkracht8/WearMusicPlayer/blob/w2.9/wear/build.gradle.kts), GPL-3.0 | 30 for w2.5, w2.7, w2.8 and w2.9 (Jan 17 2026 for w2.9) | Exclude even though w2.9 has a 3,756,162-byte watch release and Media3. Mobile APK is separate |
| [Weavelet 1.3.5](https://github.com/celestialtaha/Weavelet/blob/v1.3.5/app/build.gradle.kts), Apache-2.0 | 29, Jun 25 2026 | Signed release asset 68,832,711 bytes, fails API before ABI |
| [Cassette 1.3 main](https://github.com/AdamNiederer/cassette/blob/main/app/build.gradle.kts), AGPL-3.0 | 34 at review | Source snapshot, no GitHub release found |

No ABI, playback or security clearance for excluded releases. No manifest edits or re-signing. See [APK review](COMPATIBILITY.md).

## Transfer and resources

- Fedora, only after approval. Use platform tools on a trusted isolated LAN, verify exactly one authorized Suunto 7 and target explicitly. Copy one owned, well-formed file to a new unique name under /sdcard/Music/ with [adb push](https://developer.android.com/tools/adb). Check path absent first, compare size and SHA-256 via local readback, verify folder/library visibility, disconnect and turn debugging off. No overwrites, forced rescans or public listeners. An app-private library may require the companion instead.
- Pixel. For WearMedia or Softlink confirm Play offers both halves, grant only necessary audio access, send one unchanged file via companion, verify it is stored on the watch. Disable automatic playlists for testing. Do not assume a generic Bluetooth file receiver exists. Fedora to Pixel via local USB file transfer is an alternative first hop.
- Start with two tracks under 25 MB combined after the single-file check. At 128/192/320 kbps allow about 58/86/144 decimal MB per hour plus artwork. Keep at least 1 GiB free as a project margin for maps, logs and updates. Recheck actual capacity. Installed size, index, artwork cache and peak RAM require measurement per candidate. Decode, radio, artwork and EQ may compete with recording on 933 MiB RAM. Avoid bulk indexing during exercise.

## Last resort, design only

After documented failures and separate approval, propose API 28, standalone round UI, platform MediaPlayer and MediaSession in a user-started foreground service with notification. Use system MP3 decoding, MediaStore or read-only Music folder, persisted queue, playlists, shuffle/repeat, big controls and headphone buttons. Handle focus loss, pause on disconnect, release resources on stop, no continuous polling, network, analytics, sensor access, account or phone app. Use existing file transfer. Compare against the same battery and workout controls. [Android background playback](https://developer.android.com/media/media3/session/background-playback) explains the service pattern. No development authorized.

## Round watch and Pixel alternative

See the [TeenyTune source assessment](ROUND_PLAYER.md) for a proposed API 28 port with independent phone playback and selective watch transfer. Upstream APKs are incompatible with this watch.

## Follow-up · 14 Play listings checked directly on Suunto 7

Vanilla Music was uninstalled at the owner's request. Package absence verified, Quky and all six MP3s retained. No replacement installed. Install buttons indicate store eligibility only. No new runtime or power tests.

| Watch result | Candidates |
| --- | --- |
| Install offered | Fast Media Sorter & Organizer, MicroPlayer, AnExplorer, Spotify, YouTube Music |
| Incompatible | Wear Casts, Aloud, WristTales, Windkracht8 Wear Music Player, Poweramp, Xloont Opus Music |
| Inconclusive | TimberX and Allstarsoft Wear Music showed connection errors. Musicolet had no visible install action |

1. [Fast Media Sorter & Organizer](https://play.google.com/store/apps/details?id=com.sza.fastmediasorter) is the first open-source Play trial. [Upstream status](https://github.com/SerZhyAle/FastMediaSorter_mob_v2/blob/6bebe935d5969d8bdccb3acef7a8171f66fbafb9/docs/WEAR_OS_STATUS.md) describes local playback, background service and phone transfer in the standard build. [Setup guide](https://github.com/SerZhyAle/FastMediaSorter_mob_v2/blob/6bebe935d5969d8bdccb3acef7a8171f66fbafb9/docs/content/recipes/wear-installation-and-pairing.md) describes a limited Play release. Check actual feature availability first. Upstream reports about 70% of one core during a playback test, not a Suunto measurement. Decline unrelated microphone, location and network features. Stop for unexpected privileges.
2. [MicroPlayer](https://play.google.com/store/apps/details?id=org.microplayer) offers free local browsing and playback. Watch listing warns of a required mobile app. Playlists and settings are premium. Verify phone absence and automatic advance before relying on it. Do not start FTP.
3. [AnExplorer](https://anexplorer.io/features/music-player/watch-wear) is a file manager option. Playback and transfer claims vary across editions. Check background audio and free controls. Avoid broad file permissions without consent.
4. [YouTube Music](https://support.google.com/youtubemusic/answer/9716522?hl=en) allows offline listening for personal uploads without Premium generally. [Watch downloads](https://support.google.com/wearos/answer/11167087?hl=en) are documented separately. Verify combination before relying on it. No cloud upload without consent. [Spotify](https://support.spotify.com/us/article/spotify-on-wear-os/) requires Premium for music downloads. Free podcast downloads do not cover the music requirement.

[yzkn 1.0](https://github.com/yzkn/WearMusicPlayer/tree/c30290e435b530539e4d4b8666ee81f4a7174e1b) is a legacy fallback only. 2015 APK, API 20 minimum, target 21, API 28 signature verification accepted v1, no independent signer confirmation. Watch feature, MP3 folder, repeat and shuffle present. Activity releases player on destruction, no declared playback service. [TimberX 1.8](https://github.com/naman14/TimberX/releases/tag/v1.8) passed API 28 v2 signature verification but no dedicated standalone watch build established. Neither installed.

Next with approval: install one official watch variant, inspect features and permission prompts, then test two local tracks in shared Music storage, offline transition past 60 seconds, screen-off, Bluetooth and a separately approved GPS control. Preserve Quky. Remove only trial files and package after rollback approval.
