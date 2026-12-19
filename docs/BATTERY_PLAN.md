# Endurance and responsiveness protocol

No endurance estimate yet. The [baseline](BASELINE.md) was externally powered. The level is state of charge. The battery service estimate is not a measured full-charge capacity. System uptime, charging history, one low free-RAM reading or an old error line cannot isolate aging or a bad service.

## Measurement contract

Use the [Suunto 7 guide](https://us.suunto.com/pages/suunto-7-user-guide) sections on display, exercise settings and battery. Record conditions privately. Start cooled, unplugged, in a repeatable range such as 80–90%, below the charge plateau. Finish above a planned 25% reserve. Never force a deep discharge. Avoid updates, map downloads and debugging during runs. Keep face, brightness, ambient temperature, volume, headphones, workload, route, phone distance, signal conditions, sampling mode and alert count comparable. Record deviations and repeat interrupted samples.

Time with an independent clock. Log start/end level and elapsed minutes, not health values in Git. Drain = 60 × (start % − end %) / minutes, in percentage points per hour. Report median and min–max of at least three valid runs per condition on different days. Alternate A/B order. Extend short tests if only 1–2 points change. Compare equal starting bands. Estimate a mission budget from matched worst observed rates × planned hours plus reserve, never from marketing maxima.

| Workload | Repeatable run | Comparison and validity check |
| --- | --- | --- |
| Standby | 6 h stationary off wrist, connected Pixel nearby, no interactions | Same radios and notification load. Off-body behavior differs from wear |
| Normal day | 10 h worn, no workout, fixed hourly time checks | Log notification count and walking duration. Compare like days only |
| Daily HR | 3 h seated/walking schedule with daily HR | Match same worn schedule with prior state if available. Do not turn tracking off to manufacture a control. If already on, report inclusive drain only and confirm graph |
| Sleep | Two screening nights then three comparable 7–9 h windows for rate | Same bedtime display mode, fit and alarms. Require saved report. Compare previous matched nights if available |
| GPS only | 45 min same outdoor loop, same mode, start after fix, Pixel absent | Best accuracy, HR on, no music. Check route gaps, saved duration and HR |
| MP3 only | 45 min screen off, local playlist loop, fixed volume, headphones, phone absent | Match worn idle with same connectivity. Count stalls, disconnects, wakeups and skipped tracks |
| GPS plus MP3 | Repeat GPS loop with identical playlist and headset | Compare GPS only and audio only. Watch for audio loss, exercise process restart or missing samples |
| Offline navigation | Repeat loop with cached route, open map for 10 s every 5 min | Compare GPS only at same accuracy, confirm tiles and guidance without network. Count redraw delays |

Record time to usable sports screen and play/pause response for five repeated trials with consistent warm/cold state. Compare median and slowest. Only if separately approved, take targeted read-only pre/post battery, process memory (PSS), service and crash summaries outside timed windows. Compare app growth, wake locks, restarts and missed sync across matched windows. Never reset statistics or kill services. Keep captures local.

## Reversible experiments after baseline

1. If different from defaults, test a Suunto optimized face, Power saver tilt, full Tilt-to-wake off and always-on display off, one variable at a time. Check readability, accessibility and alerts.
2. Keep phone Bluetooth stable for daily tracking. Cache maps while charging on trusted Wi-Fi. Test avoiding Wi-Fi searches only when disconnected and no map download is pending. Preserve headphone Bluetooth. Avoid airplane mode during audio or required sync.
3. Compare local playback with artwork/EQ disabled if available. Avoid background transfers. Investigate excess load from new apps before changing system settings.
4. Only for approved noncritical loops, compare Best (~1 s fix) with Good (~10 s, FusedTrack in selected modes). Check distance, corners, elevation and pace against Best. Keep Best if fidelity suffers.

Adopt only if paired improvement is consistent beyond measurement noise, median drain improves by at least 10% relative, no missing workout/sleep/HR, no audio failure and no material latency regression (proposed 20% limit). Otherwise restore exact prior setting. Treat small or overlapping differences as inconclusive. The thresholds are project criteria, not vendor guarantees. For unexpected shutdowns, abnormal heat or swelling stop tests and seek qualified service. Repeated poor runtime across all controls warrants battery evaluation before tuning software.
