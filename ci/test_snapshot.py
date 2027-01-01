import contextlib
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from uuid import UUID

from prepare import stage


class Snapshot(unittest.TestCase):
    def test_inventory(self):
        rows = json.loads(Path("inventory.json").read_text())
        self.assertEqual(len(rows), 14)
        self.assertEqual(len({r["county_code"] for r in rows}), 14)
        self.assertEqual(sum(r["expected_rows"] for r in rows), 1_575_188)
        for row in rows:
            self.assertRegex(row["county_code"], r"^12[0-9]{3}$")
            self.assertEqual(row["revision"], "2026Ppar")
            self.assertTrue(row["source_url"].startswith("https://floridarevenue.com/"))
            for key in ("source_sha256", "projection_sha256"):
                self.assertRegex(row[key], r"^[0-9a-f]{64}$")

    def test_review_settings(self):
        package = json.loads(Path("datapackage.json").read_text())
        self.assertEqual(UUID(package["fdl:id"]).version, 7)
        self.assertTrue(package["licenses"])
        for terms in package["licenses"]:
            self.assertIs(terms["commercial_use"], False)
            self.assertIs(terms["attribution_required"], True)
            self.assertIs(terms["share_alike"], False)

    def test_staging(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.chdir(tmp):
            cache = Path("cache")
            cache.mkdir()
            sample = cache / "florida-12005.parquet"
            inventory = [{"county_code": "12005",
                          "projection_sha256": hashlib.sha256(b"ok").hexdigest()}]
            Path("inventory.json").write_text(json.dumps(inventory))
            sample.write_bytes(b"bad")
            with self.assertRaises(ValueError):
                stage(cache)
            self.assertFalse(Path("data").exists())
            sample.write_bytes(b"ok")
            stage(cache)
            self.assertEqual((Path("data") / sample.name).read_bytes(), b"ok")
            with self.assertRaises(ValueError):
                stage(cache)
