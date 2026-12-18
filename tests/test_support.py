"""Mutate independent support traces, never the expected outcomes."""

import copy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

import check_support as support
import support_spec as spec


class SupportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = support.load_cases()
        cls.traces = support.load_map(support.SYNTHETIC)

    def test_all_tickets(self):
        self.assertEqual({name[:3] for name in self.cases}, {f"T{i:02}" for i in range(1, 15)})
        self.assertEqual(self.traces.keys(), self.cases.keys())
        for name, case in self.cases.items():
            with self.subTest(case=name):
                self.assertEqual(set(self.traces[name]), {"events", "final"})
                support.compare(name, case, self.traces[name])

    def reject(self, name, trace, *details):
        with self.assertRaises(ValueError) as error:
            support.compare(name, self.cases[name], trace)
        for text in (name, *details):
            self.assertIn(text, str(error.exception))

    def event(self, trace, action):
        return next(row for row in trace["events"] if row["action"] == action)

    def test_premature_close_on_accept(self):
        name = "T02-wider-approved"
        trace = copy.deepcopy(self.traces[name])
        events = trace["events"]
        accepted = next(i for i, row in enumerate(events) if row["action"] == "accept")
        events.insert(accepted + 1, events.pop())
        self.reject(name, trace, "action expected 'status'", "got 'close'")

    def test_wrong_writer(self):
        name = "T05-miss"
        trace = copy.deepcopy(self.traces[name])
        apply = self.event(trace, "apply-registry")
        apply["seat"] = "ticket-worker"
        self.reject(name, trace, "seat expected 'release-worker'", "got 'ticket-worker'")

    def test_missing_evidence(self):
        examples = [
            ("T01-hygiene", "fulfill", "rb-hygiene"),
            ("T01-hygiene", "fulfill", "g0"),
            ("T01-hygiene", "fulfill", "10:01Z"),
            ("T02-wider-approved", "provision", "t2"),
            ("T03-approved", "add", "d3"),
            ("T10-stands", "data-defect", "f10"),
            ("T10-playbook", "reply", "pb10"),
            ("T14-reclassify", "pipeline", "d14"),
        ]
        for name, action, evidence in examples:
            with self.subTest(case=name, evidence=evidence):
                trace = copy.deepcopy(self.traces[name])
                self.event(trace, action)["evidence"].remove(evidence)
                self.reject(name, trace, "evidence expected", evidence)

    def test_second_packet_return(self):
        name = "T14-close"
        trace = copy.deepcopy(self.traces[name])
        events = trace["events"]
        refusal = next(i for i, row in enumerate(events) if row["action"] == "refuse")
        events[refusal] = copy.deepcopy(next(row for row in events if row["action"] == "return"))
        self.reject(name, trace, "action expected 'refuse'", "got 'return'")

    def test_prohibited_writes(self):
        for name, write in [
            ("T01-hygiene", "membership.add"),
            ("T02-miss", "handoff"),
            ("T05-wider", "table.create"),
            ("T06-many", "select"),
            ("T07-zero", "value"),
            ("T10-replay", "replay"),
            ("T12-match", "membership.add"),
        ]:
            with self.subTest(case=name):
                trace = copy.deepcopy(self.traces[name])
                trace["events"][0]["writes"].append(write)
                self.reject(name, trace, "prohibited writes", write)

    def test_unlisted_and_missing_writes(self):
        name = "T02-alternative"
        for writes in ([], ["membership.add", "unknown"]):
            with self.subTest(writes=writes):
                trace = copy.deepcopy(self.traces[name])
                self.event(trace, "add")["writes"] = writes
                self.reject(name, trace, "writes expected", "membership.add")

    def test_rejected_metric_only_in_research(self):
        for name, rejected in [("T06-one", "m7"), ("T08-one", "m9")]:
            with self.subTest(case=name):
                trace = copy.deepcopy(self.traces[name])
                research = self.event(trace, "research")
                self.assertIn(rejected, research["evidence"])
                reply = self.event(trace, "reply-match")
                self.assertNotIn(rejected, reply["evidence"])
                reply["evidence"].append(rejected)
                self.reject(name, trace, "evidence expected", rejected)

    def test_final_state(self):
        name = "T13-leaver"
        trace = copy.deepcopy(self.traces[name])
        trace["final"]["u13"] = "enabled"
        self.reject(name, trace, "final state", "disabled", "enabled")

    def test_missing_or_extra_step(self):
        name = "T02-inconsistent"
        trace = copy.deepcopy(self.traces[name])
        trace["events"].pop()
        self.reject(name, trace, "missing action close")
        trace = copy.deepcopy(self.traces[name])
        trace["events"].append(copy.deepcopy(trace["events"][-1]))
        self.reject(name, trace, "unexpected action close")

    def test_case_file_is_not_a_trace(self):
        name = "T01-match"
        copied = support.load_map(support.FIXTURES / "01.yaml")[name]
        self.reject(name, copied, "expected exactly events and final")

    def test_steps_shaped_trace_is_rejected(self):
        name = "T01-match"
        trace = {"steps": copy.deepcopy(self.cases[name]["steps"]), "final": self.cases[name]["final"]}
        self.reject(name, trace, "expected exactly events and final")

    def test_case_must_follow_the_written_ticket(self):
        case = copy.deepcopy(self.cases["T02-miss"])
        case["steps"].append(["admin", "consumer-commitment", ["t2", "p2"], ["handoff"]])
        with self.assertRaises(ValueError) as error:
            spec.check_case("T02-miss", case)
        self.assertIn("must not hand off", str(error.exception))

        leaked = copy.deepcopy(self.cases["T06-one"])
        reply = next(step for step in leaked["steps"] if step[1] == "reply-match")
        reply[2].append("m7")
        with self.assertRaises(ValueError) as error:
            spec.check_case("T06-one", leaked)
        self.assertIn("rejected metric id", str(error.exception))

    def test_supplied_trace_cli(self):
        name = "T01-match"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "actual.yaml"
            command = [sys.executable, support.__file__, "--case", name, "--traces", str(path)]
            trace = copy.deepcopy(self.traces[name])
            path.write_text(yaml.safe_dump({name: trace}))
            result = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("no live agents", result.stdout)
            trace["events"][0]["action"] = "close"
            path.write_text(yaml.safe_dump({name: trace}))
            result = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn(f"{name} step 1: action", result.stderr)


if __name__ == "__main__":
    unittest.main()
