import subprocess
import unittest


class RepositoryTests(unittest.TestCase):
    def test_private_paths_ignored(self):
        for path in ("local/report.md", "diagnostics/raw.md", "song.mp3",
                     "watch.apk", ".env", "activity.fit", "adbkey", "capture.log"):
            with self.subTest(path=path):
                subprocess.run(["git", "check-ignore", "--no-index", "-q", path], check=True)

    def test_no_tracked_ignored_files(self):
        files = subprocess.check_output(["git", "ls-files", "-ci", "--exclude-standard"])
        self.assertEqual(files, b"")
