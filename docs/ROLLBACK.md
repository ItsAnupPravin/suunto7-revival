# Rollback and stop conditions

The Phase 2 watch checks were read-only. Phase 3 added the isolated Weavelet S7 test app; its rollback is below. Before any further watch change capture the current value, existing ownership, paired status, package version, file list and accessible backup locally. No full-device restore assumed. Stop when rollback depends on reset, flashing, lost signing keys or deleting original data. Obtain approval before each corrective write.

- **R1 — native and power settings.** Reverse only the latest approved toggle, tile, face or GPS accuracy setting using the same UI. Restore original brightness and connectivity where applicable. Verify daily views, recording and sync. Never remove stock packages.
- **R2 — maps.** Exit guidance. Remove only a newly created test route or custom area through the supported UI after confirming identity and cloud effects. If no selective removal exists, leave cache intact. Never clear Suunto data or replace a needed offline area without a recovery plan.
- **R3 — files and apps.** Stop audio and save any active workout first. Check original file inventory. Remove only new test files after verifying the source copy. Export wanted lists before uninstalling newly added test software. Uninstallation may erase app data. Do not downgrade, clear storage or alter preinstalled NetEase. Forget only test headphone pairings if requested, then restore prior audio routing.
- **R4 — debugging.** End an authorized session with `adb disconnect IP:PORT` on the host. Turn off Wi-Fi debugging and ADB debugging on the watch. Confirm they are off. Restore prior Wi-Fi preferences. Host disconnect alone leaves watch debugging enabled.
- **R5 — data sharing.** Stop new transfers first. Disconnect only new integrations at the destination and provider, revoke new OAuth and Health Connect grants, and sign out of a new tablet session. Review retained server data and local exports separately. Revocation does not erase prior uploads. Never bulk-delete, remove the existing watch account or unpair. Review any duplicate by source ID and keep the original.

For lost tracking, unexpected authentication, overheating, unexpected permissions or pairing/reset prompts stop testing. Preserve evidence privately and record a sanitized blocker before considering another action.
# Weavelet S7 rollback

Weavelet S7 is isolated under package
`com.itsanuppravin.suunto7revival.weavelet`. If it misbehaves, uninstall only
that package from Fedora after confirming the currently connected serial:

```sh
adb devices -l
adb -s <verified-watch-serial> uninstall com.itsanuppravin.suunto7revival.weavelet
```

Uninstalling removes Weavelet and its private settings. It does not remove
public music under `/sdcard/Music`, Quky, FastMediaSorter, Suunto/LifeQ
services, workout history or firmware. The app’s `READ_EXTERNAL_STORAGE`
permission can also be revoked through Settings → Apps → Weavelet S7 →
Permissions if the app remains installed.
