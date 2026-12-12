import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class RisExportTests(unittest.TestCase):
    def test_full_catalog_and_ordered_subset(self):
        catalog = json.loads((ROOT / "bibliography.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "papers.ris"
            command = [sys.executable, str(ROOT / "export_ris.py"), "--output", str(target)]
            subprocess.run(command, check=True, cwd=temp)
            output = target.read_text(encoding="utf-8")
            self.assertEqual(output.splitlines().count("TY  - GEN"), len(catalog))
            self.assertEqual(output.splitlines().count("ER  -"), len(catalog))
            a, b = catalog[:2]
            subprocess.run([*command, b["paper_id"].lower(), a["paper_id"], b["paper_id"]], check=True)
            selection = target.read_text(encoding="utf-8")
            entries = selection.strip().split("\n\n")
            self.assertEqual(len(entries), 2)
            for entry, paper in zip(entries, (b, a)):
                fields = entry.splitlines()
                self.assertIn("ID  - " + paper["paper_id"], fields)
                self.assertIn("TI  - " + " ".join(paper["title"].splitlines()), fields)
                self.assertIn("UR  - " + paper["source_url"], fields)
                self.assertEqual(fields.count("KW  - " + paper["primary_domain"]), 1)
                self.assertFalse(any(line.startswith("PY  -") for line in fields))
            failed = subprocess.run([*command, "unknown-id"], capture_output=True)
            self.assertNotEqual(failed.returncode, 0)
            self.assertEqual(target.read_text(encoding="utf-8"), selection)

    def test_combined_filters_preserve_order_and_destination_on_empty_match(self):
        catalog = json.loads((ROOT / "bibliography.json").read_text(encoding="utf-8"))
        paper, domain = next(
            (p, tag) for p in catalog for tag in p["related_domains"]
            if tag != p["primary_domain"] and p["evidence_level"] == "fulltext"
        )
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "subset.ris"
            command = [sys.executable, str(ROOT / "export_ris.py"), "--output", str(target)]
            filters = ["--domain", domain, "--min-evidence", "abstract",
                       "--index-year", "1900", "--index-year", str(paper["index_year"])]
            ids = [p["paper_id"] for p in reversed(catalog)]
            subprocess.run([*command, *filters, *ids], check=True)
            expected = [
                p["paper_id"] for p in reversed(catalog)
                if p["index_year"] == paper["index_year"] and p["evidence_level"] != "title"
                and (domain == p["primary_domain"] or domain in p["related_domains"])
            ]
            before = target.read_bytes()
            self.assertIn(paper["paper_id"], expected)
            self.assertEqual([line[6:] for line in before.decode().splitlines()
                              if line.startswith("ID  - ")], expected)
            for options in (["--index-year", "1900"], ["--domain", "  "],
                            ["--min-evidence", "unknown"], [*filters, "unknown-id"]):
                failed = subprocess.run([*command, *options], capture_output=True)
                self.assertEqual(failed.returncode, 2)
                self.assertEqual(target.read_bytes(), before)

    def test_bibtex_selection_and_identifiers(self):
        catalog = json.loads((ROOT / "bibliography.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "papers.BIB"
            ids = [p["paper_id"] for p in reversed(catalog)]
            command = [sys.executable, str(ROOT / "export_ris.py"), "--output", str(target)]
            subprocess.run([*command, "--min-evidence", "fulltext", *ids, *ids[:1]],
                           check=True, cwd=temp)
            result = target.read_text(encoding="utf-8")
            keys = [line[6:-1] for line in result.splitlines() if line.startswith("@misc{")]
            self.assertEqual(keys, [p["paper_id"] for p in reversed(catalog)
                                    if p["evidence_level"] == "fulltext"])
            self.assertNotIn("  year = ", result)
            self.assertIn("  note = {Catalog index year:", result)

    def test_tex_literals_and_metadata(self):
        import runpy
        formatter = runpy.run_path(str(ROOT / "export_ris.py"))["format_bibtex"]
        paper = dict(paper_id="P001", title="AI & R_{2}\n100% #", index_year=2026,
                     evidence_level="title", primary_domain="X", related_domains=["X", "Y"],
                     source_url="https://arxiv.org/abs/2401.00001v2")
        result = formatter(paper)
        self.assertIn(r"title = {{AI \& R\_\{2\} 100\% \#}}", result)
        self.assertIn("keywords = {X, Y}", result)
        self.assertIn("eprint = {2401.00001v2}", result)
        self.assertIn("archivePrefix = {arXiv}", result)
        paper["source_url"] = "https://doi.org/10.1000/foo_bar"
        self.assertIn("doi = {10.1000/foo_bar}", formatter(paper))
        self.assertNotIn("eprint =", formatter(paper))

    def test_missing_output_directory_is_a_cli_error(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "missing" / "subset.ris"
            result = subprocess.run([sys.executable, str(ROOT / "export_ris.py"), "--output",
                                     str(target)], capture_output=True)
            self.assertEqual(result.returncode, 2)
            self.assertNotIn(b"Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
