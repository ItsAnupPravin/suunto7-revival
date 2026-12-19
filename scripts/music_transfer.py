"""Plan a small MP3 batch. Only --send writes to one already authorized watch."""
import argparse
import hashlib
import ipaddress
from pathlib import Path
import re
import subprocess

MIB = 1024 ** 2


def run(*args):
    return subprocess.run(args, check=True, capture_output=True, timeout=180,
                          text=True).stdout.strip()


def plan(paths):
    tracks = []
    total = 0
    for source in paths:
        path = Path(source).resolve(strict=True)
        if path.suffix.lower() != ".mp3" or not path.is_file():
            raise ValueError("Expected regular MP3 files")
        size = path.stat().st_size
        total += size
        if not size or total > 25 * MIB:
            raise ValueError("Empty file or batch exceeds 25 MiB trial limit")
        codec = run("ffprobe", "-v", "error", "-select_streams", "a:0",
                    "-show_entries", "stream=codec_name", "-of", "csv=p=0", str(path))
        if codec != "mp3":
            raise ValueError("Audio must be MP3")
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if any(track[1] == digest for track in tracks):
            raise ValueError("Duplicate MP3 in batch")
        tracks.append((path, digest, size))
    if not tracks:
        raise ValueError("Empty batch")
    return tracks


def target(endpoint):
    host, _, port = endpoint.partition(":")
    if not re.fullmatch(r"[0-9]{1,5}", port) or not 1 <= int(port) <= 65535:
        raise ValueError("Use the current private IPv4:port from the watch")
    address = ipaddress.IPv4Address(host)
    if not any(address in ipaddress.ip_network(cidr) for cidr in
               ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16")):
        raise ValueError("Private LAN addresses only")
    rows = run("adb", "devices", "-l").splitlines()[1:]
    if len(rows) != 1 or rows[0].split()[:2] != [endpoint, "device"]:
        raise ValueError("Require one authorized target matching the current endpoint")
    transport = re.search(r"\btransport_id:(\d+)\b", rows[0])
    if not transport:
        raise ValueError("Cannot pin ADB transport")
    adb = ("adb", "-t", transport[1])
    for key, expected in (("ro.product.model", "Suunto 7"),
                          ("ro.product.device", "salmon"), ("ro.build.version.sdk", "28")):
        if run(*adb, "shell", "getprop", key) != expected:
            raise ValueError("Unexpected device or SDK")
    return adb


def send(tracks, endpoint):
    adb = target(endpoint)
    base = "/sdcard/Music"
    run(*adb, "shell", "test", "-d", base)
    available = int(run(*adb, "shell", "df", "-k", base).splitlines()[-1].split()[3])
    if available * 1024 < 1024 * MIB + sum(t[2] for t in tracks):
        raise ValueError("Insufficient reserve")
    # Each destination is derived solely from verified hex, never user shell text.
    for path, digest, size in tracks:
        if path.stat().st_size != size or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError("Source changed since preflight")
        folder = base + "/Revival-" + digest[:20]
        dest = folder + "/track.mp3"
        print("Destination:", dest, flush=True)
        # Exclusive mkdir fails closed on retries, collisions or partial copies.
        run(*adb, "shell", "mkdir", folder)
        run(*adb, "push", str(path), dest)
        result = run(*adb, "shell", "sha256sum", dest).split()
        if not result or result[0] != digest:
            raise ValueError("Checksum mismatch. Stop and inspect the new folder")
        print("Verified", size, "bytes")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+")
    parser.add_argument("--send", metavar="CURRENT_PRIVATE_IP:PORT")
    args = parser.parse_args()
    tracks = plan(args.files)
    print(len(tracks), "tracks,", sum(t[2] for t in tracks), "bytes")
    if args.send:
        send(tracks, args.send)
    else:
        print("Dry run only. No ADB access.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, IndexError, subprocess.SubprocessError) as exc:
        raise SystemExit(f"Stopped: {exc}") from None
