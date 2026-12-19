# Suunto 7 Revival

Preserve stock Suunto tracking while testing offline MP3 playback, Bluetooth audio and modern sync. See the [read-only device baseline](docs/BASELINE.md). Functional tests remain pending.

[Project](https://github.com/users/ItsAnupPravin/projects/1) · [Roadmap](ROADMAP.md) · [Safety](SECURITY.md) · [Test plan](docs/TEST_PLAN.md) · [Compatibility](docs/COMPATIBILITY.md)

Run `python3 -m unittest discover -s tests -v` from the repository root. Tests require Git and Python only. Store private inputs under local/ and review staged files before every push.

## First connection

Use a trusted private network shared by watch and computer. On older Wear OS builds tap Settings → System → About → Build number seven times. Return to Settings → Developer options. Enable ADB debugging and Debug over Wi-Fi only for the session. Use the displayed address with `adb connect IP:PORT` and authorize only your own computer. Check `adb devices` locally. If pairing is required follow [Android's wireless debugging guide](https://developer.android.com/training/wearables/get-started/debug-wifi). See [disconnect instructions](docs/ROLLBACK.md).
