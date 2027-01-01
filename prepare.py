"""Stage existing, checksum-verified county projections without contacting FDOR."""

import hashlib
import json
import shutil
import sys
import tempfile
from pathlib import Path


def stage(cache):
    inventory = json.loads(Path("inventory.json").read_text())
    if Path("data").exists():
        raise ValueError("Use a fresh worktree")
    with tempfile.TemporaryDirectory(dir=".") as tmp:
        for row in inventory:
            name = f"florida-{row['county_code']}.parquet"
            copy = Path(tmp) / name
            shutil.copyfile(cache / name, copy)
            with copy.open("rb") as stream:
                if (
                    hashlib.file_digest(stream, "sha256").hexdigest()
                    != row["projection_sha256"]
                ):
                    raise ValueError("Unexpected county projection: " + name)
        Path(tmp).rename("data")


if __name__ == "__main__":
    stage(Path(sys.argv[1]))
