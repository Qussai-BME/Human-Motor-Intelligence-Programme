import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class RegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = json.loads((ROOT / "registry/papers.json").read_text(encoding="utf-8"))
        cls.outputs = json.loads((ROOT / "registry/outputs.json").read_text(encoding="utf-8"))

    def test_exactly_six_papers_in_order(self):
        self.assertEqual([p["id"] for p in self.registry["papers"]], ["P1", "P2", "P3", "P4", "P5", "P6"])
        self.assertEqual([p["order"] for p in self.registry["papers"]], [1, 2, 3, 4, 5, 6])

    def test_three_track_memberships(self):
        tracks = {t["id"]: t["papers"] for t in self.registry["tracks"]}
        self.assertEqual(tracks, {"semg": ["P1", "P2", "P3"], "eeg": ["P4", "P5"], "control": ["P6"]})

    def test_every_paper_has_repository_and_reproduction_boundary(self):
        for paper in self.registry["papers"]:
            self.assertTrue(paper["repository"].startswith("https://github.com/Qussai-BME/"))
            self.assertGreater(len(paper["reproduction_boundary"]), 20)
            self.assertIsInstance(paper["claims_not_supported"], list)

    def test_all_doi_urls_are_canonical_and_unique(self):
        dois = []
        for record in self.outputs["records"]:
            self.assertRegex(record["doi"], r"^10\.\d{4,9}/\S+$")
            self.assertEqual(record["url"], f"https://doi.org/{record['doi']}")
            dois.append(record["doi"])
        self.assertEqual(len(dois), len(set(dois)))
        self.assertEqual(len(dois), 12)

    def test_p2_current_archive_and_supersession(self):
        p2 = next(p for p in self.registry["papers"] if p["id"] == "P2")
        self.assertEqual(p2["resources"][0]["doi"], "10.5281/zenodo.23136515")
        self.assertEqual(p2["superseded_resources"][0]["doi"], "10.5281/zenodo.21940501")
        self.assertIn("not full-source-pool LOSO", p2["protocol"]["evaluation"])
        self.assertIn("unlabeled calibration", p2["protocol"]["target_data"])

    def test_p6_current_and_historical_lineage(self):
        p6 = next(p for p in self.registry["papers"] if p["id"] == "P6")
        self.assertTrue(p6["protocol"]["R0"].startswith("not executed"))
        self.assertEqual(p6["protocol"]["episodes"]["analytical_total_excluding_X0"], 72350)
        self.assertEqual(p6["current_software_version"], "1.0.1")
        self.assertIn("10.5281/zenodo.24759805", [x["doi"] for x in p6["historical_resources"]])

    def test_historical_hmi_archive_retained_and_inactive(self):
        record = next(r for r in self.outputs["records"] if r["doi"] == "10.5281/zenodo.23406267")
        self.assertFalse(record["active"])

    def test_publication_policy_does_not_infer_paper_publication_from_software(self):
        policy = self.registry["publication_policy"]
        self.assertEqual(policy["peer_reviewed_publications"], [])

    def test_citation_metadata_version_matches_registry(self):
        cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        self.assertRegex(cff, r'(?m)^version: "?2\.0\.0"?$')
        self.assertIn("https://github.com/Qussai-BME/Human-Motor-Intelligence-Programme", cff)



    def test_new_repository_identity_and_legacy_separation(self):
        cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        self.assertIn("https://github.com/Qussai-BME/Human-Motor-Intelligence-Programme", cff)
        migration = (ROOT / "programme/LEGACY_MIGRATION.md").read_text(encoding="utf-8")
        self.assertIn("Qussai-BME/Human-Motor-Intelligence-Programme", migration)
        self.assertIn("Qussai-BME/Human-Motor-Intelligence", migration)
        self.assertIn("read-only GitHub archive", migration)

    def test_windows_migration_helpers_are_present_and_non_destructive(self):
        prepare = ROOT / "scripts/windows/Prepare-HMI-Upload.ps1"
        backup = ROOT / "scripts/windows/Backup-Legacy-HMI.ps1"
        self.assertTrue(prepare.is_file())
        self.assertTrue(backup.is_file())
        prepare_text = prepare.read_text(encoding="utf-8")
        backup_text = backup.read_text(encoding="utf-8")
        self.assertIn("Human-Motor-Intelligence-Programme.git", prepare_text)
        self.assertIn("git push -u origin main", prepare_text)
        self.assertIn("git clone --mirror", backup_text)
        self.assertIn("git bundle verify", backup_text)
        self.assertIn("[version]'3.11'", prepare_text)
        self.assertNotIn("push --force", prepare_text.lower())
        self.assertNotIn("repo delete", prepare_text.lower())

    def test_ci_uses_supported_actions_and_python_matrix(self):
        workflow = (ROOT / ".github/workflows/validate.yml").read_text(encoding="utf-8")
        self.assertIn("actions/checkout@v7", workflow)
        self.assertIn("actions/setup-python@v7", workflow)
        for version in ["3.11", "3.12", "3.13", "3.14", "3.15"]:
            self.assertIn(f'"{version}"', workflow)
        self.assertNotIn('"3.10"', workflow)

    def test_schemas_and_repository_governance_files_exist(self):
        papers_schema = json.loads((ROOT / "registry/schema.json").read_text(encoding="utf-8"))
        outputs_schema = json.loads((ROOT / "registry/outputs.schema.json").read_text(encoding="utf-8"))
        self.assertIn("$defs", papers_schema)
        self.assertIn("records", outputs_schema["properties"])
        for name in ["NOTICE.md", "CONTRIBUTING.md", "RELEASE_CHECKLIST.md", ".github/workflows/validate.yml", "programme/LEGACY_MIGRATION.md"]:
            self.assertTrue((ROOT / name).is_file(), name)

    def test_no_raw_dataset_payloads_are_in_registry_repository(self):
        forbidden = {".edf", ".bdf", ".mat", ".npz", ".pkl", ".pickle"}
        found = [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and p.suffix.lower() in forbidden]
        self.assertEqual(found, [])

    def test_validator(self):
        result = subprocess.run([sys.executable, str(ROOT / "scripts/validate_registry.py")], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_internal_links(self):
        result = subprocess.run([sys.executable, str(ROOT / "scripts/check_internal_links.py")], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

if __name__ == "__main__":
    unittest.main()
