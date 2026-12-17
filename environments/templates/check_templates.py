"""Check environment-binding templates before they go on the blackboard.

Default run proves the blank templates still have FILL slots, then fills a
copy from the prototype example and runs validate_binding.

    python3 environments/templates/check_templates.py
    python3 environments/templates/check_templates.py --dir environments/your-id

Exit 0 when the requested check passes.
Exit 1 when the shape or the binding rules fail.
Exit 2 when --dir still contains FILL.
"""

from __future__ import annotations

import argparse
import copy
import importlib.util
import sys
from pathlib import Path
from typing import Any

import yaml


ROOT = Path(__file__).resolve().parents[2]
TEMPLATE_DIR = Path(__file__).resolve().parent
PROTO = ROOT / "environment-binding" / "binding_prototype.py"

BINDING_SECTIONS = (
    "identity",
    "connections",
    "guardrails",
    "name_map",
    "object_directory",
    "quality",
    "sql_standards",
    "retention",
    "query_log",
    "reader_registry",
    "alarm_routes",
    "scaling",
    "audit_log",
    "incident_index",
)


def load_prototype():
    spec = importlib.util.spec_from_file_location("binding_prototype", PROTO)
    if spec is None or spec.loader is None:
        raise SystemExit(f"cannot load {PROTO}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_records(directory: Path) -> list[dict[str, Any]]:
    paths = sorted(directory.glob("*.yaml"))
    if not paths:
        raise SystemExit(f"no yaml records in {directory}")
    records = []
    for path in paths:
        data = yaml.safe_load(path.read_text())
        if not isinstance(data, dict):
            raise SystemExit(f"{path.name} is not a mapping")
        data["_file"] = path.name
        records.append(data)
    return records


def fills(node: Any, path: str = "") -> list[str]:
    found: list[str] = []
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "_file":
                continue
            child = f"{path}.{key}" if path else str(key)
            found.extend(fills(value, child))
    elif isinstance(node, list):
        for index, value in enumerate(node):
            found.extend(fills(value, f"{path}[{index}]"))
    elif isinstance(node, str) and "FILL" in node:
        found.append(path or "<root>")
    return found


def contains_fill(node: Any) -> bool:
    return bool(fills(node))


def assemble(records: list[dict[str, Any]]) -> tuple[dict[str, Any], list[str]]:
    errors: list[str] = []
    binding: dict[str, Any] = {}
    env_ids = set()
    revisions = set()
    seen = set()
    for record in records:
        kind = record.get("record_type")
        if kind == "layout_proposal":
            continue
        if kind != "environment_binding":
            errors.append(f"{record['_file']} has record_type {kind!r}")
            continue
        section = record.get("section")
        if section not in BINDING_SECTIONS:
            errors.append(f"{record['_file']} has unknown section {section!r}")
            continue
        if section in seen:
            errors.append(f"duplicate section {section}")
        seen.add(section)
        body = record.get("body")
        if not isinstance(body, dict):
            errors.append(f"{record['_file']} has no body")
            continue
        binding[section] = body
        env_ids.add(record.get("environment_id"))
        revisions.add(record.get("revision"))
    missing = [name for name in BINDING_SECTIONS if name not in seen]
    for name in missing:
        errors.append(f"missing section {name}")
    if len(env_ids) != 1:
        errors.append(f"environment_id values differ: {sorted(map(str, env_ids))}")
    if len(revisions) != 1:
        errors.append(f"revision values differ: {sorted(map(str, revisions))}")
    if len(revisions) == 1:
        binding["revision"] = next(iter(revisions))
    return binding, errors


def overlay(template: Any, example: Any) -> Any:
    if isinstance(template, dict):
        example_dict = example if isinstance(example, dict) else {}
        out = {}
        for key, value in template.items():
            if key in example_dict:
                out[key] = overlay(value, example_dict[key])
            elif contains_fill(value):
                out[key] = "ref://filled-for-check"
            else:
                out[key] = copy.deepcopy(value)
        return out
    if isinstance(template, list):
        if not isinstance(example, list) or len(template) != len(example):
            raise SystemExit(
                f"list length {len(template)} does not match the example "
                f"({len(example) if isinstance(example, list) else 'not a list'})"
            )
        return [overlay(item, sample) for item, sample in zip(template, example)]
    if isinstance(template, str) and "FILL" in template:
        return example
    return copy.deepcopy(template)


def layout_records(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [record for record in records if record.get("record_type") == "layout_proposal"]


def check_blank_layout(records: list[dict[str, Any]]) -> list[str]:
    errors = []
    found = layout_records(records)
    if len(found) != 1:
        errors.append(f"expected one layout proposal, found {len(found)}")
        return errors
    body = found[0].get("body") or {}
    if body.get("status") != "withheld":
        errors.append("blank layout proposal status is not withheld")
    if body.get("applied") is not False:
        errors.append("blank layout proposal is marked applied")
    if body.get("cluster_keys") not in ([], None):
        errors.append("blank layout proposal already has cluster keys")
    return errors


def check_filled_layout(records: list[dict[str, Any]]) -> list[str]:
    errors = []
    for record in layout_records(records):
        body = record.get("body") or {}
        if body.get("applied") is True:
            errors.append(f"{record['_file']} marks a layout proposal applied")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Check environment binding templates.")
    parser.add_argument(
        "--dir",
        type=Path,
        help="Directory of filled records. Default checks the blank templates.",
    )
    args = parser.parse_args()
    proto = load_prototype()

    if args.dir:
        directory = args.dir
        records = load_records(directory)
        open_slots = []
        for record in records:
            for slot in fills(record):
                open_slots.append(f"{record['_file']} {slot}")
        if open_slots:
            print(f"not ready: {len(open_slots)} FILL slot(s)")
            for slot in open_slots:
                print(f"  {slot}")
            return 2
        binding, errors = assemble(records)
        errors.extend(check_filled_layout(records))
        if not errors:
            errors.extend(proto.validate_binding(binding))
        if errors:
            print("binding rejected:")
            for error in errors:
                print(f"  {error}")
            return 1
        print(f"ready: {directory}")
        return 0

    records = load_records(TEMPLATE_DIR)
    binding, errors = assemble(records)
    errors.extend(check_blank_layout(records))
    open_slots = []
    for record in records:
        for slot in fills(record):
            open_slots.append(f"{record['_file']} {slot}")
    if not open_slots:
        errors.append("blank templates have no FILL slots")
    if errors:
        print("blank templates rejected:")
        for error in errors:
            print(f"  {error}")
        return 1

    example = proto.valid_binding()
    filled_records = []
    for record in records:
        record = copy.deepcopy(record)
        if record["record_type"] == "environment_binding":
            record["body"] = overlay(record["body"], example[record["section"]])
        else:
            record["body"]["object"] = example["object_directory"]["objects"][0]["name"]
        record["environment_id"] = example["identity"]["environment_id"]
        record["revision"] = example["revision"]
        filled_records.append(record)

    filled, fill_errors = assemble(filled_records)
    fill_errors.extend(check_filled_layout(filled_records))
    leftover = fills(filled)
    if leftover:
        fill_errors.append("filled copy still has FILL: " + ", ".join(leftover))
    if not fill_errors:
        fill_errors.extend(proto.validate_binding(filled))
    if fill_errors:
        print("filled copy rejected:")
        for error in fill_errors:
            print(f"  {error}")
        return 1

    print(f"blank templates: {len(open_slots)} FILL slots, shape ok")
    print("in-memory filled copy: binding rules passed")
    print("layout proposal stays out of the binding and stays unapplied")
    return 0


if __name__ == "__main__":
    sys.exit(main())
