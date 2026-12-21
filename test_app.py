import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import app


class TestCases(unittest.TestCase):
    @patch.dict(os.environ, {"LOCAL_MODEL": ""})
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as root:
            folder = Path(root)
            for command in ["join t1 2026-03-01","visit t1 2026-02-14","visit t1 2026-02-14","visits t1"]:
                result = app.run(folder, command)
            self.assertEqual(result, 1)
            original = app.run(folder, "show")
            self.assertTrue(original)
            app.run(folder, "backup")
            (folder / app.STATE).write_text("{")
            with self.assertRaises(ValueError):
                app.run(folder, "show")
            self.assertEqual(app.run(folder, "restore"), original)
            self.assertEqual(app.run(folder, "show"), original)
            with self.assertRaises((ValueError, TypeError, KeyError)):
                app.run(folder, "unknown-command")
            self.assertEqual(app.run(folder, "show"), original)

