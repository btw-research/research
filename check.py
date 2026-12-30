#!/usr/bin/env python3
"""Check the local catalogue and search behavior without running project code."""
import hashlib
import io
import json
import os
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
        self.assertNotIn("c", set(find.words("C++ proof")))
        self.assertIn("cpp", set(find.words("C++")))
        self.assertEqual(find.search(self.rows, "nearest-even interpolation")[0]["repo"],
                         "first-miss")
        row = dict(self.rows[0], id="the")
        self.assertEqual(find.search([row], "THE")[0]["id"], "the")

    def test_measurement_spelling(self):
        for query in ("2.85 Å", "2.85Å", "2.85 A\u030a", "2.85 ångström", "2.85 angstroms"):
            with self.subTest(query=query):
                self.assertEqual(set(find.words(query)), {"2.85", "angstrom"})
                self.assertEqual(find.search(self.rows, query)[0]["id"], "false-periodic-rings")

    def test_measurements_and_commands(self):
        for mark in (" ", "-", "‑", "–", "_", ""):
            with self.subTest(separator=mark):
                self.assertEqual(find.search(self.rows, f"64{mark}bit accumulator"), [])
                self.assertEqual(find.search(self.rows, f"2.85{mark}nm bond cutoff"), [])
                self.assertEqual(find.search(self.rows, f"16{mark}bit accumulator")[0]["id"],
                                 "signed-lane-bound")
        for query, name in [("python read_trace", "count-buffer-lookups"),
                            ("python flags", "configurable-sample-bit")]:
            self.assertIn(name, [r["id"] for r in find.search(self.rows, query)])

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

    def test_component_search_and_confidence(self):
        for query, repo in [("SpectrumPeaks Packets", "spectrum-peaks"),
                            ("python recover", "subset-lists"),
                            ("qlinearmatmul", "roundaudit"),
                            ("without replacement", "capslice"),
                            ("16-bit accumulator", "roundaudit"),
                            ("Go bucketbracket", "bucketbracket"),
                            ("pairwise clearance", "dotrow")]:
            with self.subTest(query=query):
                self.assertEqual(find.search(self.rows, query)[0]["repo"], repo)
        for query in ("wedding photo rings", "wedding ring size", "audio clipping", "silicon",
                      "QLinearMatMul GPU latency cost", "QLinearMatMul-GPU-latency-cost",
                      "QLinearMatMul 延迟", "64-bit accumulator", "2.85 nm bond cutoff",
                      "keyboard navigation and color contrast", "footbridge load certification"):
            with self.subTest(query=query):
                self.assertEqual(find.search(self.rows, query), [])

    def test_application_links(self):
        table = find.question_index(self.rows)
        for row in self.rows:
            for item in row["evidence"]:
                if item["path"].startswith("APPLICATIONS.md#"):
                    self.assertIn(item["url"], table)
        self.assertNotIn("[APPLICATIONS.md]", table)
        for query, example in [("double rounding", "q31-rounding"),
                               ("finite graph counter", "finite-ring-counter"),
                               ("model scan", "screen-int8-layers")]:
            with self.subTest(query=query):
                self.assertIn(example, [r["id"] for r in find.search(self.rows, query)])

    def test_distinct_questions_may_share_a_repo(self):
        rows = find.read("entries.json")
        releases = find.read("releases.json")
        first = rows[0]
        second = {**first, "id": "second-question", "question": "A separate catalogue question?"}
        find.validate([*rows, second], releases)
        self.assertEqual(find.search([*rows, second], second["question"])[0]["id"],
                         "second-question")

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

    def test_export_encoding(self):
        env = dict(os.environ, PYTHONIOENCODING="cp1252")
        cmd = [sys.executable, "-BS", str(find.BASE / "find.py")]
        data = subprocess.check_output([*cmd, "--json"], env=env).decode("utf-8")
        self.assertEqual(json.loads(data), self.rows)
        text = subprocess.check_output([*cmd, "--id", "noisy-counter-rows"], env=env)
        self.assertIn("→", text.decode("utf-8"))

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
            detail = cli("--id", "noisy-counter-rows")
            self.assertIn("157", detail)
            self.assertIn("separate checkout of subset-lists", detail)

    def test_heading_anchors_skip_examples(self):
        for text in ("```md\n## Example\n```", "~~~~\n## Example\n~~~~",
                     "<!--\n## Example\n-->", "    ## Example",
                     "- ```md\n  ## Example\n  ```", "1. ~~~\n   ## Example\n   ~~~"):
            with self.subTest(text=text):
                self.assertRaises(ValueError, verify.check_anchor, "README.md",
                                  "example", text.encode())
                verify.check_anchor("README.md", "example", (text + "\n## Example").encode())

    def test_search_by_units_keywords_and_decisions(self):
        queries = {
            "2.85 Å": "false-periodic-rings", "first_winding": "false-periodic-rings",
            "run count bytes": "mask-audit-storage", "RLE storage": "mask-audit-storage",
            "alternating stripes": "mask-audit-storage",
        }
        for query, result in queries.items():
            with self.subTest(query=query):
                self.assertEqual(find.search(self.rows, query)[0]["id"], result)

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
            other = {**row, "evidence": [{"path": "README.md#missing"}]}
            self.assertRaises(ValueError, verify.check_archive, [row, other], "demo", path)
            for change in ({"commit": "2" * 40}, {"archive_sha256": "0" * 64},
                           {"evidence": [{"path": "absent"}]},
                           {"evidence": [{"path": "README.md#wrong"}]}):
                self.assertRaises(ValueError, verify.check_archive, [{**row, **change}], "demo", path)


if __name__ == "__main__":
    unittest.main()
