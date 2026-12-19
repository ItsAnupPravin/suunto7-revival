# Fedora music preparation

Run from the repository root with Python 3, FFmpeg including libmp3lame, ffprobe and, only for sending, Android platform tools. No Python packages needed. Generated test music stays in ignored local/test-music/. Never stage it.

```sh
python3 scripts/test_tracks.py
python3 scripts/music_transfer.py local/test-music/*.mp3
```

Generate once. Existing tracks are protected from replacement. Three distinct original 24-second melodies have track numbers, titles and a common album. The second command validates codecs, size, duplicates and hashes locally. It never contacts ADB. Use individual paths for other owned MP3 files after the trial. Names with spaces are supported.

## Only after explicit transfer approval

Follow [the trial](../docs/MUSIC_TRIAL.md) to verify and connect the current private endpoint. Supply that current endpoint in the local shell variable WATCH. Never commit it. The script does not connect, install, pair, change settings, delete, overwrite or send broadcasts.

```sh
python3 scripts/music_transfer.py --send "$WATCH" local/test-music/study-1.mp3
# Only after confirming the first track in the library
python3 scripts/music_transfer.py --send "$WATCH" local/test-music/study-2.mp3 local/test-music/study-3.mp3
```

Require one authorized endpoint and pin its transport. Check model, device, API, existing Music directory and 1 GiB free reserve. Trial batches are capped at 25 MiB. Files use hash-derived folders and neutral filenames. Selection depends on embedded MP3 tags. Each exclusive mkdir prevents overwriting an earlier copy. Verify each remote checksum. If a folder already exists or a copy fails, stop and inspect the printed destination privately. No automatic cleanup or rollback. Retain the output locally for selective removal. Disconnect and disable debugging after transfer. Actual watch commands and media indexing remain untested. Future Windows validation requires the same tools and explicit file paths.
