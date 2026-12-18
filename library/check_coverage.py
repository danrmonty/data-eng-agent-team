#!/usr/bin/env python3
"""Check source-term coverage, file shape, unique ids, and registry lookup."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / "library"


def product_dirs(kind: str) -> list[Path]:
    folders = [LIB / kind, LIB / "data-eng" / kind]
    return [folder for folder in folders if folder.is_dir()]


def vocab_files(kind: str) -> list[Path]:
    found = []
    for folder in product_dirs(kind):
        found.extend(sorted(folder.glob("*.md")))
    return found


REQUIRED_KEYS = [
    "id",
    "label",
    "status",
    "aliases",
    "retired_aliases",
    "source_terms",
    "distinguishes",
]
REQUIRED_SECTIONS = ["Definition", "Scope in this org", "Not this term", "Source"]

# Lookup keys that retired-labels.md resolves. Conditional rows stay on that file.
RETIRED_LOOKUP = [
    "process close",
    "close",
    "supervisor close",
    "gold",
    "serve plane",
    "serve-plane",
    "read plane",
    "read-plane",
    "the model",
    "the five",
    "the five questions",
    "partition group",
    "write",
    "systems design",
    "Staff Data Engineer",
    "episodic memory",
    "single source of truth",
    "SLA",
    "checkpoint",
    "DAG",
    "overwrite when the served snapshot must not move",
]


def bullets(path: Path) -> list[str]:
    found = []
    for line in path.read_text().splitlines():
        match = re.match(r"^- (.+)$", line)
        if match:
            found.append(match.group(1).strip())
    return found


def parse_front_matter(text: str) -> tuple[dict, str] | tuple[None, str]:
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return None, text
    raw = text[4:end]
    body = text[end + 5 :]
    data: dict = {}
    current = None
    for line in raw.splitlines():
        if re.match(r"^[A-Za-z0-9_]+:", line):
            key, _, rest = line.partition(":")
            rest = rest.strip()
            current = key
            if rest == "[]":
                data[key] = []
            elif rest == "":
                data[key] = []
            else:
                data[key] = rest.strip('"')
        elif current and line.startswith("  - "):
            item = line[4:].strip().strip('"')
            if not isinstance(data.get(current), list):
                data[current] = []
            data[current].append(item)
    return data, body


def claimed() -> dict[str, list[str]]:
    owners: dict[str, list[str]] = {}
    for path in vocab_files("in-force") + vocab_files("recognized"):
        text = path.read_text()
        in_block = False
        for line in text.splitlines():
            if line.startswith("source_terms:"):
                in_block = True
                continue
            if in_block:
                stripped = line.strip()
                if stripped.startswith("- "):
                    term = stripped[2:].strip().strip('"')
                    owners.setdefault(term, []).append(str(path.relative_to(ROOT)))
                elif stripped == "":
                    continue
                else:
                    in_block = False
    return owners


def registry_rows() -> list[tuple[str, str, str]]:
    text = (LIB / "registry.md").read_text()
    return re.findall(r"^\| ([^|]+) \| (in-force|recognized|retired) \| `([^`]+)` \|", text, re.M)


def recognized_entries() -> list[tuple[Path, str, str]]:
    entries = []
    for path in vocab_files("recognized"):
        blocks = re.split(r"^## ", path.read_text(), flags=re.M)[1:]
        for block in blocks:
            heading = block.splitlines()[0].strip()
            match = re.search(r"^id: (.+)$", block, re.M)
            rid = match.group(1).strip() if match else ""
            entries.append((path, heading, rid))
    return entries


def support_files() -> list[Path]:
    folders = [LIB / "support" / "in-force", LIB / "support" / "recognized"]
    found = []
    for folder in folders:
        found.extend(sorted(folder.glob("*.md")))
    return found


def claimed_in(files: list[Path]) -> dict[str, list[str]]:
    owners: dict[str, list[str]] = {}
    for path in files:
        in_block = False
        for line in path.read_text().splitlines():
            if line.startswith("source_terms:"):
                in_block = True
                continue
            if in_block:
                stripped = line.strip()
                if stripped.startswith("- "):
                    term = stripped[2:].strip().strip('"')
                    owners.setdefault(term, []).append(str(path.relative_to(ROOT)))
                elif stripped == "":
                    continue
                else:
                    in_block = False
    return owners


def support_recognized() -> list[tuple[Path, str, str]]:
    entries = []
    for path in sorted((LIB / "support" / "recognized").glob("*.md")):
        blocks = re.split(r"^## ", path.read_text(), flags=re.M)[1:]
        for block in blocks:
            heading = block.splitlines()[0].strip()
            match = re.search(r"^id: (.+)$", block, re.M)
            rid = match.group(1).strip() if match else ""
            entries.append((path, heading, rid))
    return entries


def file_of(ref: str) -> str:
    return ref.split("#", 1)[0]


def check_support(errors: list[str], product_inforce_ids: set[str], product_recognized_ids: set[str]) -> None:
    files = support_files()
    owners = claimed_in(files)
    product_owners = claimed()
    sources = bullets(ROOT / "terms" / "term-list-on-call-support.md")
    unique = list(dict.fromkeys(sources))
    missing = [term for term in unique if term not in owners]
    dupes = {term: paths for term, paths in owners.items() if len(paths) > 1}
    unknown = [term for term in owners if term not in set(unique)]
    cross = {term: product_owners[term] for term in unique if term in product_owners}
    print(f"support bullets: {len(sources)} unique: {len(unique)}")
    print(
        f"support claimed: {len(owners)} missing: {len(missing)} "
        f"dupes: {len(dupes)} unknown: {len(unknown)} cross: {len(cross)}"
    )
    if missing:
        errors.append("SUPPORT_MISSING")
        errors.extend(f"- {term}" for term in missing)
    if dupes:
        errors.append("SUPPORT_DUPES")
        errors.extend(f"- {term}: {paths}" for term, paths in dupes.items())
    if unknown:
        errors.append("SUPPORT_UNKNOWN")
        errors.extend(f"- {term}" for term in unknown)
    if cross:
        errors.append("SUPPORT_CROSS")
        errors.extend(f"- {term}: {paths}" for term, paths in cross.items())

    support_ids = set()
    for path in sorted((LIB / "support" / "in-force").glob("*.md")):
        fm, body = parse_front_matter(path.read_text())
        if fm is None:
            errors.append(f"NO_FRONTMATTER {path.name}")
            continue
        for key in REQUIRED_KEYS:
            if key not in fm:
                errors.append(f"MISSING_KEY {path.name} {key}")
        if fm.get("id") != path.stem:
            errors.append(f"ID_NE_STEM {path.name} id={fm.get('id')}")
        if fm.get("status") != "in-force":
            errors.append(f"STATUS {path.name}")
        sid = fm.get("id")
        if sid in product_inforce_ids or sid in support_ids:
            errors.append(f"SUPPORT_ID_OVERLAP {sid}")
        support_ids.add(sid)
        headings = re.findall(r"^## (.+)$", body, re.M)
        for section in REQUIRED_SECTIONS:
            if section not in headings:
                errors.append(f"MISSING_SECTION {path.name} {section}")

    seen: dict[str, str] = {}
    for path, heading, rid in support_recognized():
        if not rid:
            errors.append(f"NO_RECOGNIZED_ID {path.name} #{heading}")
            continue
        if rid in seen or rid in product_recognized_ids or rid in product_inforce_ids or rid in support_ids:
            errors.append(f"SUPPORT_DUP_RECOGNIZED_ID {rid}")
        seen[rid] = f"{path.name}#{heading}"

    rows = re.findall(
        r"^\| ([^|]+) \| (in-force|recognized|retired) \| `([^`]+)` \|",
        (LIB / "support" / "registry.md").read_text(),
        re.M,
    )
    by_label: dict[str, list[tuple[str, str]]] = {}
    for label, status, file in rows:
        by_label.setdefault(label.strip(), []).append((status, file))
    print(f"support registry rows: {len(rows)}")
    for label, hits in by_label.items():
        if len(hits) > 1:
            errors.append(f"SUPPORT_REGISTRY_DUP {label}: {hits}")

    def has(label: str) -> bool:
        return label in by_label

    for path in sorted((LIB / "support" / "in-force").glob("*.md")):
        fm, _ = parse_front_matter(path.read_text())
        if not fm:
            continue
        label = str(fm.get("label", ""))
        if not has(label):
            errors.append(f"SUPPORT_REGISTRY_MISSING_LABEL {label}")
        for alias in fm.get("aliases") or []:
            if not has(str(alias)):
                errors.append(f"SUPPORT_REGISTRY_MISSING_ALIAS {alias}")
        for term in fm.get("source_terms") or []:
            if not has(str(term)):
                errors.append(f"SUPPORT_REGISTRY_MISSING_SOURCE {term}")

    for path, heading, _rid in support_recognized():
        if not has(heading):
            errors.append(f"SUPPORT_REGISTRY_MISSING_HEADING {heading}")
        block = None
        for part in re.split(r"^## ", path.read_text(), flags=re.M)[1:]:
            if part.splitlines()[0].strip() == heading:
                block = part
                break
        if not block:
            continue
        in_block = False
        for line in block.splitlines():
            if line.startswith("source_terms:"):
                in_block = True
                continue
            if in_block:
                stripped = line.strip()
                if stripped.startswith("- "):
                    term = stripped[2:].strip().strip('"')
                    if not has(term):
                        errors.append(f"SUPPORT_REGISTRY_MISSING_SOURCE {term}")
                elif stripped == "":
                    continue
                else:
                    in_block = False

    for _label, hits in by_label.items():
        _status, file = hits[0]
        if not (ROOT / file_of(file)).exists():
            errors.append(f"SUPPORT_REGISTRY_MISSING_FILE {file}")

    product_rows = registry_rows()
    product_files: dict[str, set[str]] = {}
    for label, _status, file in product_rows:
        product_files.setdefault(label.strip().casefold(), set()).add(file_of(file))
    support_files_by_label: dict[str, set[str]] = {}
    for label, _status, file in rows:
        support_files_by_label.setdefault(label.strip().casefold(), set()).add(file_of(file))

    collisions: dict[str, tuple[set[str], set[str]]] = {}
    for key, sfiles in support_files_by_label.items():
        pfiles = product_files.get(key)
        if pfiles and pfiles != sfiles:
            collisions[key] = (pfiles, sfiles)

    conflict_text = (LIB / "support" / "conflicts.md").read_text()
    recorded: dict[str, tuple[str, str]] = {}
    in_table = False
    for line in conflict_text.splitlines():
        if line.startswith("## Label collisions"):
            in_table = True
            continue
        if in_table and line.startswith("## "):
            break
        if not in_table or not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) < 3 or cells[0] in {"Label", "---"}:
            continue
        recorded[cells[0].casefold()] = (file_of(cells[1].strip("`")), file_of(cells[2].strip("`")))

    for key, (pfiles, sfiles) in collisions.items():
        row = recorded.get(key)
        if row is None:
            errors.append(f"CONFLICT_UNLISTED {key}: product {pfiles} support {sfiles}")
            continue
        if row[0] not in pfiles or row[1] not in sfiles:
            errors.append(f"CONFLICT_PATH {key}: row {row} product {pfiles} support {sfiles}")
    for key in recorded:
        if key not in collisions:
            errors.append(f"CONFLICT_STALE {key}")


def main() -> int:
    errors: list[str] = []

    sources = bullets(ROOT / "terms" / "term-list-data-engineering.md") + bullets(
        ROOT / "terms" / "term-list-ai-agent-team.md"
    )
    unique = list(dict.fromkeys(sources))
    owners = claimed()
    missing = [term for term in unique if term not in owners]
    dupes = {term: paths for term, paths in owners.items() if len(paths) > 1}
    unknown = [term for term in owners if term not in set(unique)]
    print(f"source bullets: {len(sources)} unique: {len(unique)}")
    print(f"claimed: {len(owners)} missing: {len(missing)} dupes: {len(dupes)} unknown: {len(unknown)}")
    if missing:
        errors.append("MISSING")
        errors.extend(f"- {term}" for term in missing)
    if dupes:
        errors.append("DUPES")
        errors.extend(f"- {term}: {paths}" for term, paths in dupes.items())
    if unknown:
        errors.append("UNKNOWN")
        errors.extend(f"- {term}" for term in unknown)

    # In-force shape
    inforce_ids = set()
    for path in vocab_files("in-force"):
        fm, body = parse_front_matter(path.read_text())
        if fm is None:
            errors.append(f"NO_FRONTMATTER {path.name}")
            continue
        for key in REQUIRED_KEYS:
            if key not in fm:
                errors.append(f"MISSING_KEY {path.name} {key}")
        if fm.get("id") != path.stem:
            errors.append(f"ID_NE_STEM {path.name} id={fm.get('id')}")
        if fm.get("status") != "in-force":
            errors.append(f"STATUS {path.name}")
        inforce_ids.add(path.stem)
        headings = re.findall(r"^## (.+)$", body, re.M)
        for section in REQUIRED_SECTIONS:
            if section not in headings:
                errors.append(f"MISSING_SECTION {path.name} {section}")

    # Recognized ids
    seen_ids: dict[str, str] = {}
    for path, heading, rid in recognized_entries():
        if not rid:
            errors.append(f"NO_RECOGNIZED_ID {path.name} #{heading}")
            continue
        if rid in seen_ids:
            errors.append(f"DUP_RECOGNIZED_ID {rid}: {seen_ids[rid]} and {path.name}#{heading}")
        seen_ids[rid] = f"{path.name}#{heading}"
        if rid in inforce_ids:
            errors.append(f"ID_OVERLAP {rid}")

    # Registry lookup
    rows = registry_rows()
    by_label: dict[str, list[tuple[str, str]]] = {}
    for label, status, file in rows:
        by_label.setdefault(label.strip(), []).append((status, file))
    print(f"registry rows: {len(rows)}")
    for label, hits in by_label.items():
        if len(hits) > 1:
            errors.append(f"REGISTRY_DUP {label}: {hits}")

    def has(label: str) -> bool:
        return label in by_label

    for path in vocab_files("in-force"):
        fm, _ = parse_front_matter(path.read_text())
        if not fm:
            continue
        label = str(fm.get("label", ""))
        if not has(label):
            errors.append(f"REGISTRY_MISSING_LABEL {label}")
        for alias in fm.get("aliases") or []:
            if not has(str(alias)):
                errors.append(f"REGISTRY_MISSING_ALIAS {alias} ({path.name})")
        for term in fm.get("source_terms") or []:
            if not has(str(term)):
                errors.append(f"REGISTRY_MISSING_SOURCE {term} ({path.name})")

    for path, heading, _rid in recognized_entries():
        if not has(heading):
            errors.append(f"REGISTRY_MISSING_HEADING {heading}")
        text = path.read_text()
        block = None
        for part in re.split(r"^## ", text, flags=re.M)[1:]:
            if part.splitlines()[0].strip() == heading:
                block = part
                break
        if not block:
            continue
        in_block = False
        for line in block.splitlines():
            if line.startswith("source_terms:"):
                in_block = True
                continue
            if in_block:
                stripped = line.strip()
                if stripped.startswith("- "):
                    term = stripped[2:].strip().strip('"')
                    if not has(term):
                        errors.append(f"REGISTRY_MISSING_SOURCE {term} ({path.name})")
                elif stripped == "":
                    continue
                else:
                    in_block = False

    for key in RETIRED_LOOKUP:
        hits = by_label.get(key)
        if not hits:
            errors.append(f"REGISTRY_MISSING_RETIRED {key}")
        elif hits[0][0] != "retired":
            errors.append(f"REGISTRY_RETIRED_STATUS {key}: {hits}")

    for label, hits in by_label.items():
        status, file = hits[0]
        target = file.split("#", 1)[0]
        if not (ROOT / target).exists():
            errors.append(f"REGISTRY_MISSING_FILE {label} {file}")

    product_recognized_ids = set(seen_ids)
    check_support(errors, inforce_ids, product_recognized_ids)

    if errors:
        print("\nERRORS")
        for item in errors:
            print(item)
        return 1
    print("shape, ids, and registry lookup: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
