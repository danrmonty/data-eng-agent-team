"""Exercise planning decisions after interpretation, without external submissions."""

from pathlib import Path
import subprocess
import sys
import unittest

import yaml

from rollout.check_use_case import STATIONS, validate
from rollout.plan_intake import review


ROLLOUT = Path(__file__).resolve().parents[1] / "rollout"
EXAMPLE = ROLLOUT / "intake.example.yaml"


class IntakeTests(unittest.TestCase):
    def setUp(self):
        self.plan = yaml.safe_load(EXAMPLE.read_text())
        self.snapshot, self.membership, self.pilot = self.plan["work"]

    def test_discovery_without_forced_participation(self):
        plan = yaml.safe_load((ROLLOUT / "intake.yaml").read_text())
        plan.update(
            use_case="arrivals", routing_reason="Existing report may suffice.",
            questions=["Which deadline applies: brief section 1 or section 3?"],
            next_review="Operations compares the existing report after the cutoff decision.",
        )
        sheet, lines = review(plan)
        self.assertEqual(lines, [])
        self.assertEqual(sheet["measure"]["target"], "FILL")
        self.assertTrue(validate(sheet))

    def test_draft_cli_preserves_stations_without_claiming_delivery(self):
        result = subprocess.run(
            [sys.executable, "-B", str(ROLLOUT / "plan_intake.py"), str(EXAMPLE), "--draft"],
            text=True, capture_output=True, check=True,
        )
        sheet = yaml.safe_load(result.stdout)
        self.assertCountEqual([row["id"] for row in sheet["stations"]], STATIONS)
        self.assertEqual(sheet["measure"]["target"], self.plan["reported"][1]["value"])
        self.assertEqual(sheet["measure"]["observed"], "FILL")
        self.assertEqual(sheet["alignment"]["customers"][0]["agreement"], "FILL")
        self.assertTrue(all(row["evidence"] == "FILL" for row in sheet["stations"]))
        self.assertTrue(validate(sheet))

    def test_source_limits_and_disagreements(self):
        claim = self.plan["reported"][1]
        for field in ("measure.observed", "review.recommendation", "stations", "alignment", "outcome"):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "not an intake|duplicate"):
                claim["field"] = field
                review(self.plan)
        claim.update(field="measure.target", source=" ")
        with self.assertRaisesRegex(ValueError, "target.source"):
            review(self.plan)

    def test_one_team_or_both_through_one_ticket(self):
        self.plan["work"] = [self.snapshot]
        self.assertEqual(review(self.plan)[1], ["snapshot via product (engineering) — ready to brief"])
        self.plan["work"] = [self.membership]
        self.assertEqual(review(self.plan)[1], ["membership via support (administration) — requested: HELP-27"])
        self.membership["engineering"] = "Owner decision on a new reader class via the existing ticket."
        self.assertEqual(review(self.plan)[1], [
            "membership via support (engineering + administration) — requested: HELP-27"
        ])

    def test_acknowledgment_is_not_completion(self):
        self.assertIn("waiting for snapshot, membership", review(self.plan)[1][-1])
        self.snapshot.update(status="completed", reference="P-11", evidence="Released surface S-2")
        self.membership.update(status="active")
        self.assertIn("waiting for membership", review(self.plan)[1][-1])
        self.pilot.update(status="requested", reference="P-12")
        with self.assertRaisesRegex(ValueError, "before completion of membership"):
            review(self.plan)
        self.membership.update(status="completed", evidence="Eligible readers added, reply R-3")
        self.assertIn("requested: P-12", review(self.plan)[1][-1])

    def test_hold_and_refusal_do_not_stop_unrelated_work(self):
        self.membership.update(status="declined", evidence="Owner decision D-2")
        _, lines = review(self.plan)
        self.assertIn("ready to brief", lines[0])
        self.assertIn("blocked by membership", lines[-1])
        self.snapshot.update(status="held", reason="Requester prohibited contact.")
        self.assertIn("blocked by snapshot, membership", review(self.plan)[1][-1])

    def test_invalid_routes_status_and_references(self):
        for change, error in (
            ({"via": "T2"}, "via"),
            ({"via": "support"}, "administration"),
            ({"stations": ["A99"]}, "stations"),
            ({"status": "held"}, "reason"),
            ({"status": "approved"}, "status"),
            ({"status": "active"}, "reference"),
            ({"status": "completed", "reference": "P-11"}, "evidence"),
            ({"reference": "P-11"}, "existing request"),
            ({"depends_on": ["unknown"]}, "unknown dependency"),
            ({"depends_on": ["pilot"]}, "dependency cycle"),
        ):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, error):
                self.plan["work"][0] = {**self.snapshot, **change}
                review(self.plan)
        self.plan["work"] = [self.membership, self.membership]
        with self.assertRaisesRegex(ValueError, "duplicate request"):
            review(self.plan)
