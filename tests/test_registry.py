"""Run each registry mutation against a private copy of the real vocabulary."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PRODUCT = "library/registry.md"
SUPPORT = "library/support/registry.md"
QUALITY = "library/data-eng/recognized/quality.md"
ACCESS = "library/data-eng/in-force/access-group.md"
METRIC = "library/data-eng/in-force/metric.md"


class RegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.root = Path(tmp.name)
        for folder in ("library", "terms"):
            shutil.copytree(ROOT / folder, cls.root / folder)

    def replace(self, name, old, new):
        path = self.root / name
        original = path.read_text()
        self.assertEqual(original.count(old), 1, f"{name}: {old!r}")
        self.addCleanup(path.write_text, original)
        path.write_text(original.replace(old, new))

    def check(self, *diagnostic):
        result = subprocess.run(
            [sys.executable, "library/check_coverage.py"],
            cwd=self.root, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 1 if diagnostic else 0, result.stdout + result.stderr)
        if diagnostic:
            self.assertTrue(
                any(all(part in line for part in diagnostic) for line in result.stdout.splitlines()),
                f"Expected {diagnostic} on one line:\n{result.stdout}{result.stderr}",
            )

    def test_current_registries(self):
        self.check()
        product = (self.root / PRODUCT).read_text()
        for label in ("Episodic memory", "episodic memory"):
            self.assertIn(f"| {label} | retired | `library/retired-labels.md` |", product)
        for label in ("Schema drift detection", "Schema Drift Detection"):
            self.assertIn(f"| {label} | recognized | `{QUALITY}#Schema drift detection` |", product)

    def test_wrong_existing_file(self):
        self.replace(PRODUCT, f"access group | in-force | `{ACCESS}`", f"access group | in-force | `{METRIC}`")
        self.check("REGISTRY_DESTINATION", "access group", METRIC, ACCESS)

    def test_missing_heading(self):
        self.replace(SUPPORT, "tickets.md#Access request`", "tickets.md#No such heading`")
        self.check("REGISTRY_MISSING_HEADING", "Access request", "tickets.md#No such heading")

    def test_wrong_existing_heading_in_same_file(self):
        self.replace(PRODUCT, "quality.md#Access Control Policies`", "quality.md#Audit Logging`")
        self.check("REGISTRY_DESTINATION", "Access Control Policies", f"{QUALITY}#Audit Logging")

    def test_wrong_status(self):
        self.replace(PRODUCT, "| access group | in-force |", "| access group | recognized |")
        self.check("REGISTRY_STATUS", "access group", "recognized", "in-force", ACCESS)

    def test_unknown_status_is_not_skipped(self):
        self.replace(PRODUCT, "| access group | in-force |", "| access group | obsolete |")
        self.check("REGISTRY_STATUS", "access group", "obsolete", ACCESS)

    def test_capitalization_cannot_change_the_definition(self):
        # Both spellings are independently valid exact matches.
        self.replace(METRIC, "\naliases: []", "\naliases:\n  - Access Group")
        self.replace(PRODUCT, "| access group |", f"| Access Group | in-force | `{METRIC}` |\n| access group |")
        self.check("REGISTRY_AMBIGUOUS", "access group", METRIC, ACCESS)

    def test_same_file_different_heading_is_ambiguous(self):
        self.replace(PRODUCT, f"Schema Drift Detection | recognized | `{QUALITY}#Schema drift detection`",
                     f"Schema Drift Detection | recognized | `{QUALITY}#Schema Drift Detection`")
        self.check("REGISTRY_AMBIGUOUS", f"{QUALITY}#Schema Drift Detection", f"{QUALITY}#Schema drift detection")

    def test_source_spelling_cannot_bypass_retirement(self):
        self.replace(PRODUCT, "Episodic memory | retired | `library/retired-labels.md`",
                     "Episodic memory | in-force | `library/data-eng/in-force/incident-memory.md`")
        self.check("REGISTRY_AMBIGUOUS", "episodic memory", "incident-memory.md", "retired-labels.md")

    def test_support_coverage_entry_is_not_the_definition(self):
        self.replace(SUPPORT, "Error budget | in-force | `library/data-eng/in-force/service-level.md`",
                     "Error budget | recognized | `library/support/recognized/reliability.md#Error budget`")
        self.check("REGISTRY_DESTINATION", "Error budget", "reliability.md#Error budget", "service-level.md")

    def test_redirect_still_requires_source_ownership(self):
        self.replace("library/support/recognized/reliability.md", 'source_terms:\n  - "Error budget"', "source_terms: []")
        self.check("SUPPORT_MISSING", "Error budget")

    def test_redirect_requires_a_matching_definition(self):
        self.replace("library/support/recognized/incident.md", "redirect: incident-commander", "redirect: metric")
        self.check("INVALID_REDIRECT", "incident.md#Incident commander", "metric")

    def test_retired_source_requires_a_rewrite(self):
        self.replace("library/retired-labels.md", "| episodic memory, for the incident timeline |",
                     "| unrelated phrase, for the incident timeline |")
        self.check("MISSING_REWRITE", "episodic memory", "library/retired-labels.md")

    def test_recognized_metadata_requires_recognized_status(self):
        self.replace("library/support/recognized/tickets.md", "id: oc-access-request\nstatus: recognized",
                     "id: oc-access-request\nstatus: in-force")
        self.check("STATUS", "tickets.md#Access request", "in-force", "recognized")


if __name__ == "__main__":
    unittest.main()
