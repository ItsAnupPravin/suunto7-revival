# Suunto 7 read-only baseline · 2026-12-19

One authorized Wi-Fi ADB target identified as Suunto 7 (salmon). Disconnected after capture. Raw records remain private. No apps, permissions or settings changed by the collector.

| Area | Observation |
| --- | --- |
| System | Android 9, API 28, build PXDZ.210716.001.A1, patch 2021-07-01, kernel 4.9.112 |
| Platform | Qualcomm APQ8009W, four CPU entries, armeabi-v7a and armeabi |
| Resources | 954,988 KiB total RAM, 473,556 KiB available, 4,868,088 KiB free on /data |
| Power | 100% on external power at 32 °C. Battery statistics captured. No controlled drain or capacity test |
| Software | 92 installed packages. Wear OS app 2.46.0.365651031.u, Google Fit 2.58.13-230 |
| Services | Suunto and Suunto China packages both report 0.6.0 with WassConnectivityService entries. FitRecordingBroker present. Region selection and actual recording remain unverified |
| Sensors | 52 hardware sensor entries including wake-up variants. LifeQ heart rate, RR and sleep, optical PPG, off-body detection, step counter, motion and pressure interfaces present |
| Radios | Wi-Fi connected for ADB, Bluetooth on, A2DP service listed. Headphone playback untested |
| Audio | No media sessions on stack. Local file audio/mpeg VIEW query returned only framework MediaStub. NetEase Music package disabled. Players with internal libraries could escape this query |
| Reliability | Empty crash buffer. Sampled system errors include Wi-Fi log cleanup permission failures and missing netlink parameters. No explicit Suunto or LifeQ error in sample. No causal link to tracking established |

## Decisions

Screen players for API 28 and 32-bit ARM or architecture-independent packages. Verify publisher, signing certificate, dependencies and offline behavior before proposing installation. Preserve both Suunto packages. Compare daily tracking and a saved control workout on stock settings before any intervention. Sensor registration alone cannot establish metric accuracy or sync.
