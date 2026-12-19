# System and trust boundaries

| Boundary | Role | Data leaving it |
| --- | --- | --- |
| Suunto 7 | Stock Suunto Wear, WASS, LifeQ, GNSS and maps own recording. One optional local player uses Android media and Bluetooth A2DP | Approved companion sync, audio to headphones. Keep sensor processing native |
| Pixel | Wear OS by Google handles pairing. Suunto App hosts diary, routes and approved partner links. Optional Health Connect for one verified gap | Account sync and explicitly chosen exports. No generic relay or duplicate workout recorder |
| Galaxy Tab S10+ | View a private transfer or approved account dashboard in browser. GitHub web for project management | No second watch pairing. No expectation of replicated Health Connect records |
| Fedora today, Windows later | Inspect candidate files, maintain sanitized reports, transfer owned media only after approval | Raw files stay owner-only in local/. GitHub gets reviewable technical conclusions only |

## Flows

1. Stock watch → Bluetooth → Pixel Suunto App → approved account. Planned route travels back. Headphone playback must survive complete phone absence during recording.
2. Pixel companion → selected test track → watch local player → headset. Alternative Fedora private ADB transfer is time-limited. Never run both during benchmarks.
3. Optional Pixel export → tablet, or Suunto account → one authorized partner → browser. A separate Health Sync → Pixel Health Connect path requires evidence of a missing metric and explicit consent. No return link.

## Future toolkit

Select one authorized target explicitly. Use Python argument arrays, timeouts and read-only command lists. Restrict files locally, capture errors separately, allowlist summary fields and review manually. Never forward raw output to CI. Separate diagnostics from approved writes. Track only reversible, tested operations and stop on ambiguity. No new backend, cloud database or custom watch app planned.
