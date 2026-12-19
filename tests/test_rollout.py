"""Keep the editable record and the six reviews aligned with the supplied map."""

from pathlib import Path
import re
import unittest

import yaml

from rollout.check_use_case import STATIONS, validate


ROOT = Path(__file__).resolve().parents[1]
ROLLOUT = ROOT / "rollout"


class RolloutTests(unittest.TestCase):
    def setUp(self):
        self.case = yaml.safe_load((ROLLOUT / "daily-close.example.yaml").read_text())

    def test_stations_and_shared_stops(self):
        guide = (ROOT / "skills" / "cover-use-case.md").read_text()
        self.assertEqual(re.findall(r"^### (\d\d \w+)$", guide, re.MULTILINE), [
            "01 Frame", "02 Understand", "03 Prove", "04 Harden", "05 Adopt", "06 Expand",
        ])
        reviews = re.findall(r"^- \*\*([A-F]\d\d[^:]*):\*\*", guide, re.MULTILINE)
        self.assertEqual(len(STATIONS), 40)
        self.assertCountEqual(re.findall(r"[A-F]\d\d", " ".join(reviews)), STATIONS)
        self.assertCountEqual([group for group in reviews if "+" in group], [
            "B08 + F34", "B09 + C16", "A04 + F35", "A05 + E28 + B11",
            "C18 + D24", "A06 + D27", "E33 + B12 + F38", "A07 + F40",
        ])

    def test_blank_needs_evidence_but_has_every_field(self):
        template = (ROLLOUT / "use-case.yaml").read_text()
        self.assertTrue(validate(yaml.safe_load(template)))
        self.assertEqual(validate(yaml.safe_load(template.replace("FILL", "sample"))), [])

    def test_full_coverage_even_when_pilot_misses_target(self):
        self.assertEqual(validate(self.case), [])

    def test_coverage_must_identify_the_work_and_version(self):
        del self.case["applies_to"][0]["version"]
        self.assertIn("applies_to[0].version", "\n".join(validate(self.case)))
        self.case["applies_to"] = []
        self.assertIn("applies_to", "\n".join(validate(self.case)))

    def test_forty_rows_do_not_prove_coverage(self):
        self.case["stations"][0]["id"] = "A02"
        errors = validate(self.case)
        self.assertIn("A01: missing station", errors)
        self.assertIn("A02: duplicate station", errors)

    def test_scope_and_agreement_gaps(self):
        del self.case["impact"]["maintenance"]
        self.case["measure"]["target"] = " "
        self.case["alignment"]["team"] = []
        del self.case["alignment"]["partners"][1]["agreement"]
        self.case["alignment"]["customers"][0]["commitment"] = "FILL"
        errors = "\n".join(validate(self.case))
        for field in ("impact.maintenance", "measure.target", "alignment.team",
                      "alignment.partners[1].agreement", "alignment.customers[0].commitment"):
            self.assertIn(field, errors)

    def test_station_and_exception_requirements(self):
        rows = {row["id"]: row for row in self.case["stations"]}
        rows["F40"]["evidence"] = "N/A"
        rows["D24"]["owner"] = None
        del rows["E30"]["revisit"]
        self.case["stations"].append({"id": "F41"})
        errors = "\n".join(validate(self.case))
        for field in ("F40.evidence", "D24.owner", "E30.revisit", "F41"):
            self.assertIn(field, errors)
