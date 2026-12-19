"""Check an Intake Coordinator's plan and print next requests or a starter sheet.

The agent interprets the source and chooses contributors. This tool makes no
external calls and grants no authority to submit, approve or execute work.
"""

import argparse
from graphlib import CycleError, TopologicalSorter
from pathlib import Path
import sys

import yaml


TEMPLATE = Path(__file__).with_name("use-case.yaml")
ENTRY_TEAM = {"product": "engineering", "support": "administration"}
IN_FLIGHT = ("requested", "active")
FINISHED = ("completed", "declined")


def text(value, path):
    if not isinstance(value, str) or value.strip().casefold() in ("", "fill", "tbd", "n/a"):
        raise ValueError(f"{path}: supply text")
    return value.strip()


def entries(record, key):
    values = record.get(key)
    if not isinstance(values, list):
        raise ValueError(f"{key}: expected a list")
    return values


def check_request(item, name):
    via = text(item.get("via"), f"{name}.via")
    if via not in ENTRY_TEAM:
        raise ValueError(f"{name}.via: use product or support")
    for team in ENTRY_TEAM.values():
        if team == ENTRY_TEAM[via] or team in item:
            text(item.get(team), f"{name}.{team}")
    text(item.get("expected"), f"{name}.expected")
    status = item.get("status")
    if status not in ("planned", "held", *IN_FLIGHT, *FINISHED):
        raise ValueError(f"{name}.status: unknown status")
    if status == "held":
        text(item.get("reason"), f"{name}.reason")
    if status in IN_FLIGHT + FINISHED:
        text(item.get("reference"), f"{name}.reference")
    elif "reference" in item:
        raise ValueError(f"{name}: track the existing request instead of planning another")
    if status in FINISHED:
        text(item.get("evidence"), f"{name}.evidence")


def starter_sheet(plan):
    """Only seed reported needs. Never import approvals, results or station evidence."""
    sheet = yaml.safe_load(TEMPLATE.read_text())
    for key in ("use_case", "revision"):
        sheet[key] = text(plan.get(key), key)
    if "requires" in plan:
        # These are links to other cases, not completed work or proof of availability.
        if not isinstance(plan["requires"], dict):
            raise ValueError("requires: map prerequisite case IDs to their revisions")
        sheet["environment_id"] = plan.get("environment_id", "FILL")
        sheet["requires"] = {
            text(key, "requires"): text(revision, f"requires.{key}")
            for key, revision in plan["requires"].items()
        }
        if sheet["use_case"] in sheet["requires"]:
            raise ValueError("requires: a case cannot require itself")
        sheet["review"].update(available=None, verification_ref="FILL", decision_ref="FILL")
    sheet["review"]["next_review"] = text(plan.get("next_review"), "next_review")
    allowed = {"outcome", "measure.baseline", "measure.target", "measure.window", "measure.source"}
    allowed.update(f"impact.{key}" for key in sheet["impact"])
    seen = set()
    for index, claim in enumerate(entries(plan, "reported")):
        if not isinstance(claim, dict):
            raise ValueError(f"reported[{index}]: expected a mapping")
        field = text(claim.get("field"), f"reported[{index}].field")
        if field not in allowed:
            raise ValueError(f"{field}: not an intake field")
        if field in seen:
            raise ValueError(f"{field}: duplicate claim, resolve conflicting sources first")
        seen.add(field)
        text(claim.get("source"), f"{field}.source")
        section, _, key = field.rpartition(".")
        target = sheet[section] if section else sheet
        target[key] = text(claim.get("value"), f"{field}.value")
    return sheet


def review(plan):
    if not isinstance(plan, dict):
        raise ValueError("expected an intake plan")
    sheet = starter_sheet(plan)
    for key in ("requester_view", "routing_reason"):
        text(plan.get(key), key)
    for key in ("assumptions", "questions"):
        for index, value in enumerate(entries(plan, key)):
            text(value, f"{key}[{index}]")

    stations = {row["id"] for row in sheet["stations"]}
    work = {}
    dependencies = {}
    for index, item in enumerate(entries(plan, "work")):
        if not isinstance(item, dict):
            raise ValueError(f"work[{index}]: expected a mapping")
        name = text(item.get("id"), f"work[{index}].id")
        if name in work:
            raise ValueError(f"{name}: duplicate request")
        check_request(item, name)
        ids = entries(item, "stations")
        if not ids or any(not isinstance(s, str) or s not in stations for s in ids):
            raise ValueError(f"{name}.stations: link valid station IDs")
        dependencies[name] = [text(dep, f"{name}.depends_on") for dep in entries(item, "depends_on")]
        work[name] = item

    if work and sheet["outcome"] == "FILL":
        raise ValueError("report the customer outcome before planning requests")
    for name, deps in dependencies.items():
        for dep in deps:
            if dep not in work:
                raise ValueError(f"{name}: unknown dependency {dep}")
    try:
        order = list(TopologicalSorter(dependencies).static_order())
    except CycleError as exc:
        raise ValueError(f"dependency cycle: {' -> '.join(exc.args[1])}") from None

    lines = []
    blocked = set()
    for name in order:
        item = work[name]
        status = item["status"]
        pending = [dep for dep in dependencies[name] if work[dep]["status"] != "completed"]
        if pending and status not in ("planned", "held"):
            raise ValueError(f"{name}: {status} before completion of {', '.join(pending)}")
        blockers = [dep for dep in pending if dep in blocked]
        if status in ("held", "declined") or blockers:
            blocked.add(name)
        if status == "held":
            action = f"held: {item['reason']}"
        elif blockers:
            action = "blocked by " + ", ".join(blockers)
        elif pending:
            action = "waiting for " + ", ".join(pending)
        elif status == "planned" and sheet.get("requires"):
            action = "verify prerequisites before briefing: " + ", ".join(sheet["requires"])
        elif status == "planned":
            action = "ready to brief"
        else:
            action = f"{status}: {item['reference']}"
        teams = " + ".join(team for team in ENTRY_TEAM.values() if team in item)
        lines.append(f"{name} via {item['via']} ({teams}) — {action}")
    return sheet, lines


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--draft", action="store_true", help="Print a new partial use-case sheet")
    args = parser.parse_args()
    try:
        plan = yaml.safe_load(args.plan.read_text())
        sheet, lines = review(plan)
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(f"{args.plan}: {exc}", file=sys.stderr)
        return 1
    if args.draft:
        print(yaml.safe_dump(sheet, sort_keys=False, allow_unicode=True), end="")
    else:
        print(f"{sheet['use_case']} revision {sheet['revision']} — planning only")
        print("\n".join(lines) or "No team requests planned.")
        print("Next review:", sheet["review"]["next_review"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
