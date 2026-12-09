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


if __name__ == "__main__":
    unittest.main()
