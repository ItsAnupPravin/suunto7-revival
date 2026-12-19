# Validation protocol

## Host and baseline

Run the README tests and check relative Markdown links and staged diff. Use only synthetic fixtures in CI. Phase 1 covered platform, packages, resources, power, sensors, services, radios, media and crash logs on one authorized target. [Baseline](BASELINE.md) captures findings. Phase 2 reused local evidence. No watch connection or runtime tests in this phase.

## After action-specific approval

| ID | Procedure | Acceptance and stop conditions |
| --- | --- | --- |
| T1 daily | Check existing sharing and settings first. Compare Today before and after 200 manually counted steps. Inspect current HR and 24 h chart over an hour. Review sleep, minimum HR and resources after two properly worn nights | Expect steps close to count (flag >10% discrepancy after settling), calories advancing and populated applicable graphs. Separate unavailable features from disabled tracking. No clinical conclusions |
| T2 sport | Phone absent, no audio, open sky. Wait for fix. Record 15–20 min known walk, pause/resume once, save. Check duration, HR coverage, route, altitude, applicable zones and recovery. Check map separately with familiar cached route and backup directions | Diary persists after reopening. No unexplained recording gaps, restart or loss. Note weather and indoor signal limits. Repeat a 45 min control before endurance comparison |
| T3 player | Apply [APK checks](COMPATIBILITY.md), verify round launcher and reachable buttons. Confirm local bytes. Start offline with phone out of range and no network, let screen sleep for 20 min, test headset play/pause/skip, shuffle, repeat, playlist persistence and reconnect at safe volume | No authentication, paywall, streaming or continuous screen required. Two tracks decode and advance. Pause on headphone loss, no unexpected speaker output. Record missing optional features. Stop for unexpected access or heat |
| T4 combined | Same course and duration as T2 extended control. Start music first then Suunto. Repeat with reverse order. Include one pause, track change and media-control return. Keep final trial uninterrupted | Three successful saves, no unsolicited playback interruption or forced app exit. Compare HR/time and GPS gaps with control, investigate route distance differences over 5%. Reject if recording suffers |
| T5 sync | Check visibility before authorizing any link. Start with one event absent at destination. Observe background arrival, foreground refresh, then next day. Compare time zone, duration, distance, route and HR when consented. Check one daily total and one sleep interval separately. Test one route to watch if approved | Exactly one copy per intended destination and no extra writer. Record latency, missing fields, rounding and redactions. No backfill until duplicate handling is established |
| T6 endurance | Run [battery protocol](BATTERY_PLAN.md). Review paired runs including standby and navigation | Apply stated margins. Inconclusive trials do not justify changes |

Save private observations under local/ only. In Git record test ID, broad conditions, version, pass/fail/blocked, evidence category and rollback outcome. Never include specific workout dates, coordinates, screenshots, account details or health values. Recheck native recording after reversing a failed change.
