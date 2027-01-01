"""Exercise the command used by the shared sync workflow without publishing."""

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


class Entrypoint(unittest.TestCase):
    def test_build_delegates_to_shared_script(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "scripts").mkdir()
            shutil.copy2("scripts/build.sh", root / "scripts/build.sh")
            shared = root / "shared/scripts/build-fdl.sh"
            shared.parent.mkdir(parents=True)
            shared.write_text('#!/bin/sh\n[ "$#" = 0 ] || exit 1\necho delegated\nexit 23\n')
            shared.chmod(0o755)
            result = subprocess.run(
                ["scripts/build.sh"], cwd=root, capture_output=True, text=True
            )
            self.assertEqual(result.stdout, "delegated\n")
            self.assertEqual(result.returncode, 23)
