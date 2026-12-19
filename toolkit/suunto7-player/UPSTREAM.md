# Upstream and local adaptation

This directory adapts **Weavelet** by Taha (celestialtaha), licensed under
Apache License 2.0. Upstream source: <https://github.com/celestialtaha/Weavelet>.

- Upstream version: `v1.3.5`
- Upstream commit: `6f7dbc70c342c1bac3f89496acabb1da59567a16`
- Local application id: `com.itsanuppravin.suunto7revival.weavelet`
- Local version name: `1.3.5-s7.1`
- Adaptations: minSdk lowered from 29 to 28 and MediaStore audio collection
  lookup falls back to the API 28 external audio collection.
- Device build and partial functional status: API 28 debug build installed on
  a Suunto 7; see the verified and pending test list in
  `docs/WEAVELET_S7.md`.

The upstream license is retained in `LICENSE`. Changes to upstream source are
marked near the corresponding code/configuration edits.

The upstream tag-triggered APK release workflow is intentionally omitted from
this adaptation. The project will not publish release APKs without a separate
review and approval.
