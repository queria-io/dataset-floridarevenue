import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from destination import check_metadata
from main import download


class Apply(unittest.TestCase):
    def test_visibility(self):
        approved = dict(handle="queria", name="floridarevenue", visibility="private")
        check_metadata(approved)
        for change in (dict(handle="other"), dict(name="other"),
                       dict(visibility="public"), dict(visibility=None)):
            with self.assertRaises(RuntimeError):
                check_metadata({**approved, **change})

    def test_no_untrusted_downloads(self):
        for url in ("", "https://example.org/", "http://a.r2.cloudflarestorage.com/"):
            with patch.dict(os.environ, {"PTO_12005": url}, clear=True), \
                    patch("urllib.request.build_opener") as opener, \
                    tempfile.TemporaryDirectory() as folder:
                with self.assertRaises(RuntimeError):
                    download(Path(folder))
                opener.return_value.open.assert_not_called()

    def test_errors_omit_urls(self):
        url = "https://example.r2.cloudflarestorage.com/sample"
        with patch.dict(os.environ, {"PTO_12005": url}, clear=True), \
                patch("urllib.request.build_opener") as opener, \
                tempfile.TemporaryDirectory() as folder:
            opener.return_value.open.side_effect = OSError(url)
            with self.assertRaises(RuntimeError) as error:
                download(Path(folder))
            self.assertNotIn(url, str(error.exception))
