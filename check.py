#!/usr/bin/env python3
"""Check the local catalogue and search behavior without running project code."""
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import unittest

import find
import verify


class Catalogue(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = find.load()

    def test_questions_and_links(self):
        for row in self.rows:
            with self.subTest(entry=row["id"]):
                for query in (row["id"], row["question"]):
                    self.assertEqual(find.search(self.rows, query)[0]["id"], row["id"])
                self.assertTrue(row["source"].endswith("/tree/" + row["commit"]))
                self.assertTrue(row["citation"].endswith("/" + row["commit"] + "/CITATION.cff"))
                for item in row["evidence"]:
                    self.assertTrue(item["url"].endswith("/" + row["commit"] + "/" + item["path"]))

    def test_terms(self):
        self.assertEqual(find.search(self.rows, "and the?"), [])
        self.assertEqual(find.search(self.rows, "zzzznonexistentterm"), [])
        self.assertEqual(set(find.words("sample queries boxes")), set(find.words("samples query box")))
        self.assertIn("winding", set(find.words("first_winding")))
        self.assertIn("linear", set(find.words("QLinearMatMul")))
        row = dict(self.rows[0], id="the")
        self.assertEqual(find.search([row], "THE")[0]["id"], "the")

    def test_download_example(self):
        text = (find.BASE / "README.md").read_text(encoding="utf-8")
        prefix = "https://codeload.github.com/btw-research/subset-lists/tar.gz/"
        self.assertIn(prefix, text)
        self.assertRaises(ValueError, verify.check_index, self.rows, text.replace(prefix, prefix + "old"))

    def test_examples(self):
        for query, repo in [("requantization scale", "roundaudit"),
                            ("phase retrieval", "spectrum-peaks"),
                            ("shortest path rings", "cellrings"),
                            ("noisy subset sums", "subset-lists"),
                            ("greedy solver", "subset-lists"),
                            ("instruction trace", "roundaudit")]:
            with self.subTest(query=query):
                self.assertEqual(find.search(self.rows, query)[0]["repo"], repo)

    def test_reject_bad_data(self):
        rows = find.read("entries.json")
        releases = find.read("releases.json")
        slug = rows[0]["repo"]
        for key in ("commit", "archive_sha256"):
            bad = {**releases, slug: {**releases[slug], key: "bad"}}
            self.assertRaises(ValueError, find.validate, rows, bad)
        self.assertRaises(ValueError, find.validate, rows + [rows[0]], releases)
        self.assertRaises(ValueError, find.validate, [{**rows[0], "claim": ""}, *rows[1:]], releases)
        for path in ("/tmp.txt", "../notes", "a/../b", "..#section", "file?query"):
            item = {"detail": "check", "path": path}
            bad = [{**rows[0], "evidence": [item]}, *rows[1:]]
            self.assertRaises(ValueError, find.validate, bad, releases)
        self.assertRaises(ValueError, find.unique, [("name", "one"), ("name", "two")])
        del releases[slug]
        self.assertRaises(ValueError, find.validate, rows, releases)

    def test_cli(self):
        def cli(*args, status=0):
            result = subprocess.run([sys.executable, "-BS", str(find.BASE / "find.py"), *args],
                                    cwd=directory, capture_output=True, encoding="utf-8")
            self.assertEqual(result.returncode, status, result.stderr)
            return result.stdout

        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(json.loads(cli("--json")), self.rows)
            self.assertEqual(cli("--markdown"), find.question_index(self.rows) + "\n")
            self.assertEqual(json.loads(cli("--json", "zzzznohit", status=1)), [])
            self.assertEqual(json.loads(cli("--json", "--id", "unknown", status=1)), [])
            self.assertEqual(cli("--id", "unknown", "--list", status=2), "")
            self.assertIn("noisy-counter-rows", cli("noisy subset sums").splitlines()[2])
            self.assertIn("157", cli("--id", "noisy-counter-rows"))

    def test_archive(self):
        revision = "1" * 40
        row = {"repo": "demo", "commit": revision, "notice": "NOTICE",
               "evidence": [{"path": "README.md#one-heading"}]}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "demo.tar.gz"
            with tarfile.open(path, "w:gz") as archive:
                for name in ("NOTICE", "CITATION.cff", "LICENSE", "README.md"):
                    item = tarfile.TarInfo(f"demo-{revision}/{name}")
                    content = b"## One heading\n"
                    item.size = len(content)
                    archive.addfile(item, io.BytesIO(content))
            row["archive_sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
            self.assertEqual(verify.check_archive([row], "demo", path), 5)
            for change in ({"commit": "2" * 40}, {"archive_sha256": "0" * 64},
                           {"evidence": [{"path": "absent"}]},
                           {"evidence": [{"path": "README.md#wrong"}]}):
                self.assertRaises(ValueError, verify.check_archive, [{**row, **change}], "demo", path)


if __name__ == "__main__":
    unittest.main()
