"""Check coverage of one use case, not the truth of its evidence or permission to act."""

import argparse
from pathlib import Path

import yaml


STATIONS = {
    f"{line}{number:02}"
    for line, first, last in (
        ("A", 1, 7), ("B", 8, 13), ("C", 14, 19),
        ("D", 20, 27), ("E", 28, 33), ("F", 34, 40),
    )
    for number in range(first, last + 1)
}


def validate(case: object) -> list[str]:
    if not isinstance(case, dict):
        return ["expected a use-case mapping"]
    errors = []

    def require(record, path, *fields):
        if not isinstance(record, dict):
            errors.append(f"{path}: expected a mapping")
            return
        for field in fields:
            value = record.get(field)
            if not isinstance(value, str) or value.strip().casefold() in (
                "", "fill", "tbd", "n/a", "not applicable", "done",
            ):
                errors.append(f"{path}.{field}: supply text instead of a blank or placeholder")

    def require_entries(entries, path, *fields):
        if not isinstance(entries, list) or not entries:
            errors.append(f"{path}: expected at least one entry")
            return
        for index, entry in enumerate(entries):
            require(entry, f"{path}[{index}]", *fields)

    require(case, "case", "use_case", "revision", "outcome")
    require_entries(case.get("applies_to"), "applies_to", "id", "version")
    require(case.get("measure"), "measure", "baseline", "target", "window", "source", "observed")
    require(
        case.get("impact"), "impact", "infrastructure", "data_models", "deployment",
        "maintenance", "operations",
    )
    require(case.get("review"), "review", "recommendation", "next_review")
    if "requires" in case:
        require(case, "case", "environment_id")
        if not isinstance(case["requires"], dict):
            errors.append("requires: map prerequisite case IDs to their revisions")
        else:
            for key in case["requires"]:
                require(case["requires"], "requires", key)
        result = case.get("review")
        if isinstance(result, dict) and result.get("available") is True:
            require(result, "review", "verification_ref", "decision_ref")
            measure = case.get("measure")
            if isinstance(measure, dict) and str(measure.get("target")).strip().lower().startswith("proposed trial:"):
                errors.append("measure.target: replace the proposed trial with the agreed target")
            decision, _, reason = str(result.get("recommendation")).partition(":")
            if decision.strip().lower() not in ("maintain", "expand"):
                errors.append("review.recommendation: availability needs 'Maintain:' or 'Expand:' and a reason")
            require({"reason": reason}, "review.recommendation", "reason")

    alignment = case.get("alignment")
    if not isinstance(alignment, dict):
        errors.append("alignment: expected a mapping")
    else:
        for group in ("team", "partners", "customers"):
            require_entries(
                alignment.get(group), f"alignment.{group}", "representative", "commitment", "agreement",
            )

    stations = case.get("stations")
    if not isinstance(stations, list):
        return errors + ["stations: expected a list"]
    seen = set()
    for index, row in enumerate(stations):
        station = row.get("id") if isinstance(row, dict) else None
        if not isinstance(station, str) or station not in STATIONS:
            errors.append(f"stations[{index}]: unknown or missing ID {station!r}")
            continue
        if station in seen:
            errors.append(f"{station}: duplicate station")
        seen.add(station)
        require(row, station, "owner", "evidence")
        if "reason" in row or "revisit" in row:
            require(row, station, "reason", "revisit")
    for station in sorted(STATIONS - seen):
        errors.append(f"{station}: missing station")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    path = parser.parse_args().record
    try:
        errors = validate(yaml.safe_load(path.read_text()))
    except (OSError, UnicodeError, yaml.YAMLError) as exc:
        errors = [str(exc)]
    if errors:
        for error in errors:
            print(f"{path}: {error}")
        return 1
    print(f"{path}: {len(STATIONS)}/{len(STATIONS)} stations documented. Not a release approval.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
