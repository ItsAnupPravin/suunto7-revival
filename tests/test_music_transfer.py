import hashlib
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from scripts import music_transfer as music


class MusicTransferTests(unittest.TestCase):
    endpoint = "10.10.10.20:5555"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file = Path(tmp.name) / "a song & demo.mp3"
        self.file.write_bytes(b"synthetic test data")
        self.digest = hashlib.sha256(self.file.read_bytes()).hexdigest()
        self.rows = f"List of devices attached\n{self.endpoint} device transport_id:5"
        runner = patch.object(music, "run", side_effect=self.fake)
        self.run_cmd = runner.start()
        self.addCleanup(runner.stop)

    def fake(self, *args):
        if args[0] == "ffprobe":
            return "mp3"
        if args[1] == "devices":
            return self.rows
        self.assertEqual(args[:3], ("adb", "-t", "5"))
        if args[3] == "push":
            self.assertTrue(self.file.samefile(args[4]))
            self.assertNotIn("&", args[5])
            return ""
        if args[4] == "getprop":
            return {"ro.product.model": "Suunto 7", "ro.product.device": "salmon",
                    "ro.build.version.sdk": "28"}[args[5]]
        return {"test": "", "df": "disk 5000000 1000 3000000 1% /data",
                "mkdir": "", "sha256sum": self.digest + "  track.mp3"}[args[4]]

    def test_plan_never_calls_adb(self):
        music.plan([self.file])
        self.assertEqual([c.args[0] for c in self.run_cmd.call_args_list], ["ffprobe"])

    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError):
            music.plan([self.file, self.file])

    def test_private_endpoint(self):
        for addr in ("203.0.113.1:5555", "127.0.0.1:5555", "10.0.0.1:0"):
            with self.assertRaises(ValueError):
                music.target(addr)
        self.run_cmd.assert_not_called()

    def test_multiple_or_unauthorized(self):
        self.rows += "\nextra device transport_id:8"
        with self.assertRaises(ValueError):
            music.target(self.endpoint)
        self.rows = self.rows.split("\nextra")[0].replace(" device ", " unauthorized ")
        with self.assertRaises(ValueError):
            music.target(self.endpoint)

    def test_transfer(self):
        music.send(music.plan([self.file]), self.endpoint)
        self.assertEqual(self.run_cmd.call_args.args[4], "sha256sum")

    def test_corruption_stops_transfer(self):
        tracks = music.plan([self.file])
        self.digest = "0" * 64
        with self.assertRaisesRegex(ValueError, "Checksum"):
            music.send(tracks, self.endpoint)

    def test_existing_folder_never_overwritten(self):
        def collision(*args):
            if "mkdir" in args:
                raise subprocess.CalledProcessError(1, args)
            return self.fake(*args)
        self.run_cmd.side_effect = collision
        with self.assertRaises(subprocess.CalledProcessError):
            music.send(music.plan([self.file]), self.endpoint)
        self.assertFalse(any("push" in c.args for c in self.run_cmd.call_args_list))
