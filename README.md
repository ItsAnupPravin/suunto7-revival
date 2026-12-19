# Suunto 7 Revival

**Offline music first · #7 is active.** The [Vanilla Music 1.3.2 trial](docs/MUSIC_TRIAL.md) failed at playback service startup. [Fedora transfer tools](scripts/README.md) are ready for a dry run. Preserve native Suunto workouts and LifeQ. Health restoration, synchronization and tablet work are deferred.

[Private board](https://github.com/users/ItsAnupPravin/projects/1/views/2) · [Roadmap](ROADMAP.md) · [Security](SECURITY.md) · [Baseline](docs/BASELINE.md) · [Approval plan](docs/RESTORATION_PLAN.md)

## Decisions

- The installed Suunto versions match the documented firmware. [Check daily metrics and a control workout](docs/HEALTH_CAPABILITIES.md) before touching settings. HRV and native VO₂ max are outside the supported plan.
- [Player results](docs/MUSIC_OPTIONS.md) exclude stock Vanilla Music 1.3.2 and flag a free-tier interruption in Quky. Play rejected the current WearMedia build. Quky detected one local MP3 and passed a brief play/pause check. One open-source artifact passed [static checks](docs/COMPATIBILITY.md). No player has passed the workout test.
- Keep the [Pixel as sole companion](docs/SYNC_OPTIONS.md). Use local export or an approved browser dashboard on the Tab. Follow [data boundaries](docs/ARCHITECTURE.md).
- [Measure endurance](docs/BATTERY_PLAN.md) under matched loads. [Test plan](docs/TEST_PLAN.md) and [rollback](docs/ROLLBACK.md) apply to each proposed change.

## Host checks

Run `python3 -m unittest discover -s tests -v` from the repository root with Git and Python. Keep local/ private and ignored. Inspect staged content before every push. CI uses Ubuntu and Windows. No watch is needed.

## Connection reference for approved sessions only

Keep debugging off otherwise. Use a trusted private network shared by watch and computer. Older Wear OS builds expose Developer options after tapping Settings → System → About → Build number seven times. Enable ADB debugging and Debug over Wi-Fi only with approval. Use the displayed address with `adb connect IP:PORT` and authorize only your own computer. Verify one target locally with `adb devices`. If pairing is required consult [Android guidance](https://developer.android.com/training/wearables/get-started/debug-wifi). Follow [disconnect instructions](docs/ROLLBACK.md).
