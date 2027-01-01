"""Load only verified projections into a private Queria destination."""

import json
import os
import shutil
import tempfile
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

from destination import NoRedirect, check_destination
from prepare import stage


def download(cache):
    client = urllib.request.build_opener(NoRedirect)
    for row in json.loads(Path("inventory.json").read_text()):
        code = row["county_code"]
        url = os.environ.pop(f"PTO_{code}", "")
        parsed = urlsplit(url)
        if parsed.scheme != "https" or not (parsed.hostname or "").endswith(
            ".r2.cloudflarestorage.com"
        ):
            raise RuntimeError(f"Missing or invalid input for county {code}")
        path = cache / f"florida-{code}.parquet"
        try:
            with client.open(url, timeout=120) as source, path.open("xb") as dest:
                shutil.copyfileobj(source, dest)
        except Exception:
            raise RuntimeError(f"Cannot read input for county {code}") from None


if __name__ == "__main__":
    from dbt.cli.main import dbtRunner

    check_destination()
    with tempfile.TemporaryDirectory(dir=".") as tmp:
        download(Path(tmp))
        stage(Path(tmp))
    for command in (["deps"], ["build"], ["docs", "generate"]):
        if not dbtRunner().invoke(command).success:
            raise SystemExit(1)
