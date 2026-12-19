# Compatibility and security review · 2026-12-19

[Watch evidence](BASELINE.md) · [Player matrix](MUSIC_OPTIONS.md) · [Health matrix](HEALTH_CAPABILITIES.md) · [Sync matrix](SYNC_OPTIONS.md) · [Approval order](RESTORATION_PLAN.md)

**Device** means Phase 1 inventory only. **Inspected** means a host-side artifact or source check. **Documented** describes vendor support. **Reported** is anecdotal. **Plausible** needs testing. **Excluded** fails a requirement or lacks a supported path. No Phase 2 device tests. Dates in research pages are publisher dates where visible, otherwise the review date applies. Store listings can differ by region, account, device and cached revision.

## Artifact evidence

[F-Droid listing](https://f-droid.org/packages/ch.blinkenlights.android.vanilla/) added 1.3.2 on Jan 30 2024. [APK](https://f-droid.org/repo/ch.blinkenlights.android.vanilla_13200.apk), [repository index](https://f-droid.org/repo/index-v2.json), [reproducibility report](https://verification.f-droid.org/packages/ch.blinkenlights.android.vanilla/) and [upstream](https://github.com/vanilla-music/vanilla).

| Host check | Result |
| --- | --- |
| File | 3,712,830 bytes, ch.blinkenlights.android.vanilla, code 13200 |
| SHA-256 | `0150f08387032ed3d5a5952dbe13646bff2878f01c2c9267e6dc32ecb8747003` |
| Signer certificate SHA-256 | `f74b1254bcd5f9744e24c8ae9717dd7ae2917a557a8f77cb1f7ad12912940587` |
| Verification | Both match F-Droid index over HTTPS. Google apksig 8.7.3 ApkVerifier restricted to API 28 verified v3 with no errors or warnings. Java keytool separately warned about legacy SHA1withRSA certificate signature. Preserve warning for review. No independent signed-index trust bootstrap or upstream key equivalence claimed |
| Platform | Index min 26, target 34. ZIP has no lib/ entries. Framework media and AndroidX present. No Wear UI evidence |
| Manifest string review | External read/write, audio settings, wake lock, foreground service, newer media and notification names. No INTERNET found. Check actual SDK guards and runtime prompts before granting anything |
| Vulnerability review | Upstream public GitHub security advisories query returned no entries. No full dependency audit, CVE clearance or assurance for third-party builds |

During Phase 2 only this open-source sample was downloaded for static inspection. The [music-first follow-up](MUSIC_TRIAL.md) separately inspected and rejected Myusiq Wear. No APK executed. Other Play watch splits and NetEase signer, digest, transitive dependencies, vulnerabilities and exact installed size remain unverified. No approval to sideload follows from this report.

## Acceptance checklist for each future binary

1. Prefer device-targeted Play distribution from the verified publisher. Confirm package ID, version, device eligibility, price, offline terms and watch variant. For external APKs require first-party release or trusted signed distribution, HTTPS, release tag, published checksum and a trusted certificate reference. Reject mirrors, debug builds, patched clients, unsigned files, incomplete splits or unexplained key changes.
2. Keep artifacts outside Git. Compare SHA-256 using sha256sum or Get-FileHash. Run [apksigner verify --verbose --print-certs](https://developer.android.com/tools/apksigner) for the applicable SDK, including 28. Confirm signer continuity across splits and updates. File integrity alone cannot establish identity.
3. Inspect merged manifest with Android SDK tools. Require minimum ≤28, usable features, complete splits, no required 64-bit-only native library, compatible runtime APIs, valid launcher and round controls. Review SDK dependencies, advisories, embedded trackers, exported components, remote endpoints, account tokens, cleartext traffic and background work. Reject unexplained location, contacts, sensors, accessibility, device admin or broad storage. Stop if checks cannot be completed.
4. The July 2021 patch predates [September 2021 Android fixes](https://source.android.com/docs/security/bulletin/2021-09-01), including CVE-2021-0689 affecting Android 9 media framework. Specific vendor backports unknown. Use trusted audio, avoid remote streams, keep debugging off, minimize installed code and cloud scopes. No rooting, service removal, firmware changes or SELinux changes.
5. After separate approval test offline launch, permissions, playback, load and rollback. Never silently substitute another release. Recheck store and advisory status at execution.

## Verification limits

The source review combined publisher pages, tagged build files, Play descriptions and the local package dump. Of 51 external links checked by a separate HTTP client, 15 returned access or rate-limit responses (403/429). Those pages were cross-checked through browser research or indexed excerpts. Automatic link checking alone cannot validate content or installation eligibility. XDA searches did not yield an attributable S7 test, and Reddit reports are secondary evidence. No dates were inferred from crawl ages. Phase 3 must resolve exact Play build IDs, split metadata, current terms and watch UI behavior when the user approves eligibility checks.
