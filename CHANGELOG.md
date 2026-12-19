# Changelog

## 2026-12-19

Initialized private project, phase milestones, privacy rules, test plan and CI. Device checks await local authorization.

- [Read-only watch baseline](docs/BASELINE.md) captured. Functional tests pending.

### Phase 2

- Matched stock component versions against firmware history and documented supported metrics, exclusions and verification tasks.
- Ranked watch audio options, checked one F-Droid artifact on Fedora and excluded incompatible Wear builds.
- Compared Pixel and Tab data paths, documented privacy and duplicate controls, and specified battery benchmarks and staged rollback.
- No watch access, installations, new cloud connections or functional validation in this phase.

### Music first

- Promoted #7 to P0 and deferred #6, #8 and #9. Preserved all tasks.
- Selected the pinned Vanilla Music 1.3.2 build for an approval-gated trial. Inspected binary permissions and additional native watch alternatives.
- Added local MP3 synthesis, guarded transfer and mocked safety checks. Fedora decoded three original tracks and passed the dry run. No watch connection or installation.
- Watch Play Store excluded both requested builds. A separate queued Quky download completed. Verified package metadata only, then disconnected ADB.
- Assessed TeenyTune, Myusiq and WearMusicPlayer sources for a round watch player with selective Pixel transfers. Recorded the API 28 port proposal under #7.
- Verified Quky single-track discovery from its own Music directory and brief play/pause state transitions. Headphone and offline operation pending.
- Recorded the Quky wait prompt and Vanilla Music 1.3.2 startup failure on the stock watch. Stopped the failed trial before copying audio.
- Uninstalled Vanilla Music with approval. Verified Quky and six files remain. Recorded 14 on-watch Play eligibility checks. No replacement installed.
- Pinned Weavelet v1.3.5 and adapted it for API 28/ARMv7 with a legacy MediaStore path. Removed unused online/phone dependencies and confirmed no internet permission in the APK. Installed the unique debug package after approval; storage permission granted. Existing public Music-folder tracks were detected and played. MediaSession background/screen-off playback, system media-key pause, and shuffle/repeat mode changes were observed; shuffle and repeat were returned to Off. User confirmed headphone output during a native GPS workout and confirmed the workout saved in Suunto App. Direct notification touch controls and longer battery tests remain pending.
