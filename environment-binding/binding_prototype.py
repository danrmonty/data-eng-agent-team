"""Prototype of an environment binding for this agent organization.

The library holds meanings. The build document holds duties. This module
holds instance facts, and it checks the failure modes those two documents
already name.

Run: python3 environment-binding/binding_prototype.py

The README in this folder says how to run this module.
Blank blackboard records live in environments/templates/.
The README there is the fill order.
"""

from __future__ import annotations

import copy
from typing import Any


SEATS = {
    "data_product_owner",
    "supervisor",
    "architect",
    "analytics_engineer",
    "platform_engineer",
    "metric_steward",
    "reliability_engineer",
}

QUALITIES = {
    "completeness",
    "accuracy",
    "consistency",
    "uniqueness",
    "validity",
    "timeliness",
}

MEASUREMENTS = {
    "warehouse_load",
    "spill_bytes",
    "bytes_scanned",
    "concurrency",
    "queue_depth",
    "consumer_lag",
    "credits_vs_quota",
    "partitions_scanned_ratio",
}

# Build document already fixes these routes. Channel ids are filled later.
REQUIRED_ROUTES = {
    "error_budget_exhausted": {
        "destination": "pagerduty",
        "target": "data_product_owner",
        "action": "halt_new_gold_promotion",
        "keeps": "serving_refresh_and_healthy_grain",
    },
    "burn_before_breach": {
        "destination": "pagerduty",
        "target": "reliability_engineer",
        "action": "alert_only",
    },
    "delay_catalog_opened": {
        "destination": "owner_notice",
        "target": "data_product_owner",
        "action": "notify_once",
    },
    "stale_nl_answer": {"destination": "none", "action": "withhold_value"},
    "ambiguous_kpi": {"destination": "none", "action": "ask_asker"},
    "physical_layout_dissent": {"destination": "none", "action": "record_only"},
    "nrt_lag_daily_healthy": {
        "destination": "pagerduty",
        "target": "reliability_engineer",
        "action": "alert_only",
        "keeps": "healthy_grain",
    },
}

SECRET_KEYS = {"password", "passwd", "secret", "token", "api_key", "private_key"}
CARD_RANK = {"low": 0, "medium": 1, "high": 2}


def valid_binding() -> dict[str, Any]:
    return {
        "revision": "env-example.1",
        "identity": {
            "status": "declared",
            "writer": "data_product_owner",
            "environment_id": "domain-example",
            "nonprod_catalog": "domain_nonprod",
            "prod_catalog": "domain_prod",
            "dialect": "snowflake",
            "timezone": "America/Chicago",
            "week_start": "monday",
            "clock_source": "query_run_time",
        },
        "connections": {
            "status": "declared",
            "writer": "platform_engineer",
            "blackboard_ref": "blackboard://domain-example",
            "items": [
                {
                    "name": "warehouse",
                    "dialect": "snowflake",
                    "host_ref": "account://example",
                    "secret_handle": "secret://warehouse/role",
                    "credential_scope": "unassigned",
                }
            ],
        },
        "guardrails": {
            "status": "declared",
            "writer": "data_product_owner",
            "cost_limit": "10 credits",
            "row_limit": 10000,
            "statement_timeout_s": 120,
        },
        "name_map": {
            "status": "declared",
            "writer": "architect",
            "entries": [
                {
                    "business_name": "customer",
                    "physical_column": "customer_id",
                    "conformed": True,
                    "cardinality": "high",
                },
                {
                    "business_name": "event_date",
                    "physical_column": "event_date",
                    "conformed": False,
                    "cardinality": "low",
                },
            ],
        },
        "object_directory": {
            "status": "observed",
            "writer": "platform_engineer",
            "watermark": "2026-12-16T00:00:00Z",
            "objects": [
                {
                    "name": "service_event",
                    "layer": "gold",
                    "released": True,
                    "definition_ref": "metric-store://service_event_count",
                    "contract_ref": "contract://service_event@3",
                    "columns": ["event_date", "customer_id", "event_id"],
                    "stats_watermark": "2026-12-16T00:00:00Z",
                }
            ],
        },
        "quality": {
            "status": "declared",
            "writer": "reliability_engineer",
            "playbook_ref": "playbook://volume-anomaly",
            "sampling": {
                "max_rows": 100,
                "payload": "ids_only",
                "warehouse_class": "quality",
            },
            "checks": [
                {
                    "clause_id": "contract://service_event@3#event_id_unique",
                    "dimension": "uniqueness",
                    "threshold": "duplicate_count == 0",
                    "baseline_window": "7d",
                    "action": "quarantine",
                }
            ],
        },
        "sql_standards": {
            "status": "declared",
            "writer": "analytics_engineer",
            "linter": "sqlfluff",
            "dialect": "snowflake",
            "rules": [
                {"rule_id": "capitalisation.keywords", "setting": "lower"},
                {"rule_id": "ST05", "setting": "cte_over_subquery"},
            ],
        },
        "retention": {
            "status": "declared",
            "writer": "data_product_owner",
            "query_history_days": 90,
            "time_travel_days": 30,
            "quarantine_days": 14,
        },
        "query_log": {
            "status": "observed",
            "writer": "platform_engineer",
            "preferred_source": "access_history",
            "watermark": "2026-12-16T00:00:00Z",
            "change_window": "tue,thu 06:00-08:00 America/Chicago",
            "cadence": "weekly_maintenance",
        },
        "reader_registry": {
            "status": "observed",
            "writer": "metric_steward",
            "watermark": "2026-12-16T00:00:00Z",
            "readers": [
                {
                    "caller": "nl-agent",
                    "caller_version": "prompt@12",
                    "metric_id": "service_event_count",
                    "surface": "gold.service_event",
                }
            ],
        },
        "alarm_routes": {
            "status": "declared",
            "writer": "reliability_engineer",
            "payload": "ids_only",
            "routes": [
                {
                    "symptom": "error_budget_exhausted",
                    "destination": "pagerduty",
                    "target": "data_product_owner",
                    "action": "halt_new_gold_promotion",
                    "keeps": "serving_refresh_and_healthy_grain",
                },
                {
                    "symptom": "burn_before_breach",
                    "destination": "pagerduty",
                    "target": "reliability_engineer",
                    "action": "alert_only",
                },
                {
                    "symptom": "delay_catalog_opened",
                    "destination": "owner_notice",
                    "target": "data_product_owner",
                    "action": "notify_once",
                },
                {
                    "symptom": "stale_nl_answer",
                    "destination": "none",
                    "action": "withhold_value",
                },
                {
                    "symptom": "ambiguous_kpi",
                    "destination": "none",
                    "action": "ask_asker",
                },
                {
                    "symptom": "physical_layout_dissent",
                    "destination": "none",
                    "action": "record_only",
                },
                {
                    "symptom": "nrt_lag_daily_healthy",
                    "destination": "pagerduty",
                    "target": "reliability_engineer",
                    "action": "alert_only",
                    "keeps": "healthy_grain",
                },
            ],
        },
        "scaling": {
            "status": "declared",
            "writer": "platform_engineer",
            "quota_is_promise": False,
            "quota_credits_per_day": 100,
            "measurements": sorted(MEASUREMENTS),
            "pools": [
                {"workload_class": "natural_language", "warehouse": "wh_query", "min": 1, "max": 3},
                {"workload_class": "ad_hoc", "warehouse": "wh_query", "min": 1, "max": 2},
                {"workload_class": "calendar_refresh", "warehouse": "wh_query", "min": 1, "max": 2},
                {"workload_class": "nrt_readers", "warehouse": "wh_nrt", "min": 1, "max": 2},
                {"workload_class": "transform", "warehouse": "wh_transform", "min": 1, "max": 4},
                {"workload_class": "quality", "warehouse": "wh_quality", "min": 1, "max": 1},
            ],
        },
        "audit_log": {
            "status": "declared",
            "writer": "platform_engineer",
            "destination": "log://agent-audit",
        },
        "incident_index": {
            "status": "observed",
            "writer": "reliability_engineer",
            "watermark": "2026-12-16T00:00:00Z",
            "ref": "blackboard://incident-memory",
        },
    }


def _walk(node: Any, path: str = ""):
    if isinstance(node, dict):
        for key, value in node.items():
            child = f"{path}.{key}" if path else key
            yield child, key, value
            yield from _walk(value, child)
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from _walk(value, f"{path}[{index}]")


def validate_binding(doc: dict[str, Any]) -> list[str]:
    errors: list[str] = []

    def need(section: str) -> dict[str, Any] | None:
        value = doc.get(section)
        if not isinstance(value, dict):
            errors.append(f"missing section {section}")
            return None
        writer = value.get("writer")
        if writer not in SEATS:
            errors.append(f"{section} writer {writer!r} is outside the standing seats")
        status = value.get("status")
        if status not in {"declared", "observed", "derived"}:
            errors.append(f"{section} has no epistemic status")
        if status == "observed" and not value.get("watermark"):
            errors.append(f"{section} is observed and has no watermark")
        if status == "derived":
            errors.append(f"{section} is derived inside the binding; proposals stay off the declared record")
        return value

    for section in (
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
    ):
        need(section)

    for path, key, value in _walk(doc):
        if key.lower() in SECRET_KEYS and isinstance(value, str) and not value.startswith("secret://"):
            errors.append(f"raw secret at {path}")
        if isinstance(value, str) and (
            "-----BEGIN" in value or value.startswith(("sk-", "ghp_", "xoxb-"))
        ):
            errors.append(f"raw secret material at {path}")
        if key == "credential_scope" and value != "unassigned":
            errors.append(f"credential scope filled at {path}; that assignment is still open")
        if key in {"formula", "metric_sql"}:
            errors.append(f"inlined metric definition at {path}")
        if key == "is_cluster_key":
            errors.append(f"cluster decision stored on the name map at {path}")
        if key == "applied" and value is True:
            errors.append(f"derived layout marked applied at {path}")

    identity = doc.get("identity") if isinstance(doc.get("identity"), dict) else {}
    standards = doc.get("sql_standards") if isinstance(doc.get("sql_standards"), dict) else {}
    if identity and standards:
        if standards.get("dialect") != identity.get("dialect"):
            errors.append("sql standards dialect differs from identity dialect")
        rules = standards.get("rules") or []
        if not rules:
            errors.append("sql standards have no linter rules")
        for rule in rules:
            if not isinstance(rule, dict) or not rule.get("rule_id"):
                errors.append("sql standard has prose and no rule_id")

    connections = doc.get("connections") if isinstance(doc.get("connections"), dict) else {}
    items = connections.get("items") or []
    if connections and not items:
        errors.append("connections list no handles")
    for item in items:
        handle = item.get("secret_handle", "")
        if not str(handle).startswith("secret://"):
            errors.append("connection is missing a secret handle")
        if "credential_scope" not in item:
            errors.append("connection has no credential_scope slot")

    directory = doc.get("object_directory") if isinstance(doc.get("object_directory"), dict) else {}
    for obj in directory.get("objects") or []:
        if obj.get("layer") == "gold" and obj.get("released"):
            ref = str(obj.get("definition_ref", ""))
            if not ref.startswith("metric-store://"):
                errors.append(f"{obj.get('name')} is released gold without a metric-store definition ref")
            if not obj.get("stats_watermark"):
                errors.append(f"{obj.get('name')} has no stats watermark")

    quality = doc.get("quality") if isinstance(doc.get("quality"), dict) else {}
    if quality and not quality.get("playbook_ref"):
        errors.append("quality has no playbook ref")
    sampling = quality.get("sampling") or {}
    if quality and sampling.get("payload") != "ids_only":
        errors.append("anomaly sampling can return row values")
    for check in quality.get("checks") or []:
        if check.get("dimension") not in QUALITIES:
            errors.append(f"quality dimension {check.get('dimension')!r} is outside the six")
        if not check.get("clause_id"):
            errors.append("quality check has no contract clause")
        if not check.get("baseline_window"):
            errors.append("quality check has no baseline window")
        if check.get("action") not in {"quarantine", "fail_task", "page"}:
            errors.append(f"quality action {check.get('action')!r} is not a gate")

    retention = doc.get("retention") if isinstance(doc.get("retention"), dict) else {}
    clocks = ("query_history_days", "time_travel_days", "quarantine_days")
    if retention and any(name not in retention for name in clocks):
        errors.append("retention uses one clock for query history, time travel, and quarantine")

    query_log = doc.get("query_log") if isinstance(doc.get("query_log"), dict) else {}
    if query_log and query_log.get("preferred_source") != "access_history":
        errors.append("query log preferred source is not access history")
    if query_log and not query_log.get("change_window"):
        errors.append("query log analysis has no change window")

    readers = doc.get("reader_registry") if isinstance(doc.get("reader_registry"), dict) else {}
    for reader in readers.get("readers") or []:
        if not reader.get("metric_id") or not reader.get("caller_version"):
            errors.append("reader registry row has no metric id or caller version")

    routes = doc.get("alarm_routes") if isinstance(doc.get("alarm_routes"), dict) else {}
    if routes and routes.get("payload") != "ids_only":
        errors.append("alarm payload can include row values")
    by_symptom = {route.get("symptom"): route for route in routes.get("routes") or []}
    for symptom, expect in REQUIRED_ROUTES.items():
        got = by_symptom.get(symptom)
        if got is None:
            errors.append(f"alarm route {symptom} is missing")
            continue
        for field, value in expect.items():
            if got.get(field) != value:
                errors.append(f"alarm route {symptom} {field} is {got.get(field)!r}")

    scaling = doc.get("scaling") if isinstance(doc.get("scaling"), dict) else {}
    present = set(scaling.get("measurements") or [])
    missing = MEASUREMENTS - present
    if scaling and missing:
        errors.append("scaling measurements omit " + ", ".join(sorted(missing)))
    warehouses: dict[str, set[str]] = {}
    for pool in scaling.get("pools") or []:
        warehouses.setdefault(pool.get("warehouse"), set()).add(pool.get("workload_class"))
    for warehouse, classes in warehouses.items():
        if "natural_language" in classes and "transform" in classes:
            errors.append(f"{warehouse} runs natural language and transform together")
        if "quality" in classes and "transform" in classes:
            errors.append(f"{warehouse} runs anomaly sampling and transform together")

    return errors


def resolve_name(column: str, name_map: list[dict[str, Any]]) -> str:
    for entry in name_map:
        if column in {entry["business_name"], entry["physical_column"]}:
            return entry["physical_column"]
    return column


def propose_layout(
    obj: dict[str, Any],
    name_map: list[dict[str, Any]],
    query_rows: list[dict[str, Any]],
    logical_model_accepted: bool,
    grain_requires_partition_on: str | None = None,
) -> dict[str, Any]:
    """Cluster and partition proposal.

    Access history outranks SQL text. The name map is a prior used when that
    object has no access history. Nothing returned here is applied.
    """
    withheld = {
        "status": "withheld",
        "applied": False,
        "evidence": "none",
        "cluster_keys": [],
        "partition": None,
        "cliff": False,
        "cliff_reason": None,
    }
    if not logical_model_accepted:
        withheld["reason"] = "physical layout waits until the question set has two answers"
        return withheld

    columns = {resolve_name(column, name_map) for column in obj["columns"]}
    card = {entry["physical_column"]: entry["cardinality"] for entry in name_map}
    access = [
        row
        for row in query_rows
        if row["object"] == obj["name"] and row["source"] == "access_history"
    ]
    text = [
        row
        for row in query_rows
        if row["object"] == obj["name"] and row["source"] == "sql_text"
    ]
    evidence_rows = access or text
    evidence = "access_history" if access else ("sql_text_degraded" if text else "prior_only")

    scores: dict[str, float] = {}
    for row in evidence_rows:
        for column in row.get("filter_columns", []):
            physical = resolve_name(column, name_map)
            if physical in columns:
                scores[physical] = scores.get(physical, 0) + row["full_scan_bytes"]
        for column in row.get("join_columns", []):
            physical = resolve_name(column, name_map)
            if physical in columns:
                scores[physical] = scores.get(physical, 0) + 0.5 * row["full_scan_bytes"]

    if scores:
        top = max(scores.values())
        chosen = [column for column, score in scores.items() if score >= 0.4 * top]
        chosen.sort(key=lambda column: (CARD_RANK.get(card.get(column, "high"), 2), -scores[column]))
        cluster = chosen[:3]
    else:
        conformed = [
            entry["physical_column"]
            for entry in name_map
            if entry.get("conformed")
            and (
                entry["physical_column"] in columns
                or entry["business_name"] in obj["columns"]
            )
        ]
        cluster = conformed[:1]
        evidence = "prior_only"

    partition = next((column for column in cluster if card.get(column) == "low"), None)
    cliff = False
    cliff_reason = None
    if grain_requires_partition_on:
        required = resolve_name(grain_requires_partition_on, name_map)
        if card.get(required, "high") == "high":
            cliff = True
            cliff_reason = "high-cardinality partition the grain needs to stay correct"
            if partition == required:
                partition = None

    return {
        "status": "derived",
        "applied": False,
        "evidence": evidence,
        "cluster_keys": cluster,
        "partition": partition,
        "cliff": cliff,
        "cliff_reason": cliff_reason,
        "scores": scores,
        "reason": None,
    }


def relative_bytes(queries: list[dict[str, Any]], cluster_keys: list[str], match_fraction: float = 0.15) -> int:
    """Toy prune model. Only the leading cluster key is credited."""
    leading = cluster_keys[0] if cluster_keys else None
    total = 0
    for query in queries:
        base = query["full_scan_bytes"]
        if leading and leading in query["filter_columns"]:
            total += int(base * match_fraction)
        else:
            total += base
    return total


def slice_for_natural_language(doc: dict[str, Any]) -> dict[str, Any]:
    directory = doc["object_directory"]
    visible = [
        obj
        for obj in directory["objects"]
        if obj.get("layer") == "gold" and obj.get("released")
    ]
    return {
        "dialect": doc["identity"]["dialect"],
        "clock_source": doc["identity"]["clock_source"],
        "timezone": doc["identity"]["timezone"],
        "guardrails": {
            "cost_limit": doc["guardrails"]["cost_limit"],
            "row_limit": doc["guardrails"]["row_limit"],
            "statement_timeout_s": doc["guardrails"]["statement_timeout_s"],
        },
        "sql_standards": doc["sql_standards"]["rules"],
        "objects": visible,
        "name_map": doc["name_map"]["entries"],
    }


def propose_scale(used_credits: float, add_credits: float, quota: float, quota_is_promise: bool) -> dict[str, Any]:
    projected = used_credits + add_credits
    if projected > quota:
        return {
            "status": "cliff",
            "applied": False,
            "reason": "cost past the FinOps quota",
            "promise_change": quota_is_promise,
        }
    return {"status": "maintenance", "applied": False, "projected": projected, "promise_change": False}


def workload(object_name: str, date_queries: int, customer_queries: int, bytes_each: int) -> list[dict[str, Any]]:
    rows = []
    for _ in range(date_queries):
        rows.append(
            {
                "object": object_name,
                "source": "access_history",
                "filter_columns": ["event_date"],
                "join_columns": [],
                "full_scan_bytes": bytes_each,
            }
        )
    for _ in range(customer_queries):
        rows.append(
            {
                "object": object_name,
                "source": "access_history",
                "filter_columns": ["customer_id"],
                "join_columns": [],
                "full_scan_bytes": bytes_each,
            }
        )
    return rows


def main() -> None:
    binding = valid_binding()
    errors = validate_binding(binding)
    print(f"valid binding errors: {len(errors)}")
    for error in errors:
        print(f"  {error}")
    if errors:
        raise SystemExit(1)

    mutants: list[tuple[str, Any]] = []

    def add(label: str, mutate) -> None:
        doc = copy.deepcopy(binding)
        mutate(doc)
        mutants.append((label, validate_binding(doc)))

    add("inline password", lambda doc: doc["connections"]["items"][0].__setitem__("password", "hunter2"))
    add(
        "invented credential scope",
        lambda doc: doc["connections"]["items"][0].__setitem__("credential_scope", "transform_worker_writes_prod"),
    )
    add(
        "inlined metric",
        lambda doc: doc["object_directory"]["objects"][0].__setitem__("formula", "count(*)"),
    )
    add("prose sql standard", lambda doc: doc["sql_standards"].__setitem__("rules", [{"text": "use CTEs"}]))
    add("dialect drift", lambda doc: doc["sql_standards"].__setitem__("dialect", "spark"))
    add(
        "name map decides clustering",
        lambda doc: doc["name_map"]["entries"][0].__setitem__("is_cluster_key", True),
    )
    add(
        "page on stale answer",
        lambda doc: _route(doc, "stale_nl_answer").update(
            {"destination": "pagerduty", "target": "data_product_owner", "action": "page"}
        ),
    )
    add(
        "error budget stops serving refresh",
        lambda doc: _route(doc, "error_budget_exhausted").__setitem__("keeps", "nothing"),
    )
    add(
        "shared warehouse",
        lambda doc: doc["scaling"]["pools"][0].__setitem__("warehouse", "wh_transform"),
    )
    add(
        "watch it quality action",
        lambda doc: doc["quality"]["checks"][0].__setitem__("action", "watch"),
    )
    add("stale observation", lambda doc: doc["query_log"].__setitem__("watermark", None))
    add("sixth seat", lambda doc: doc["query_log"].__setitem__("writer", "environment_steward"))
    add(
        "sql text as preferred source",
        lambda doc: doc["query_log"].__setitem__("preferred_source", "sql_text"),
    )
    add("one retention clock", lambda doc: doc["retention"].pop("quarantine_days"))

    caught = 0
    print("mutants:")
    for label, found in mutants:
        ok = bool(found)
        caught += int(ok)
        print(f"  {'caught' if ok else 'MISSED'}  {label}")
        if not ok:
            raise SystemExit(1)
    print(f"mutants caught: {caught}/{len(mutants)}")

    name_map = binding["name_map"]["entries"]
    new_object = {"name": "new_fact", "columns": ["customer", "amount"]}
    prior = propose_layout(new_object, name_map, [], logical_model_accepted=True)
    print(
        f"new object prior: keys={prior['cluster_keys']} evidence={prior['evidence']} "
        f"partition={prior['partition']} applied={prior['applied']}"
    )
    if prior["cluster_keys"] != ["customer_id"] or prior["evidence"] != "prior_only" or prior["applied"]:
        raise SystemExit("prior resolution failed")
    if prior["partition"] is not None:
        raise SystemExit("prior assigned a high-cardinality partition")

    waited = propose_layout(new_object, name_map, [], logical_model_accepted=False)
    print(f"before logical model: status={waited['status']} keys={waited['cluster_keys']}")
    if waited["status"] != "withheld" or waited["cluster_keys"]:
        raise SystemExit("layout escaped the question set")

    rows = workload("service_event", 80, 20, 1_000_000)
    rows.append(
        {
            "object": "service_event",
            "source": "sql_text",
            "filter_columns": ["customer_id"],
            "join_columns": [],
            "full_scan_bytes": 1_000_000,
        }
    )
    lived = {"name": "service_event", "columns": ["event_date", "customer_id", "event_id"]}
    evidence = propose_layout(lived, name_map, rows, logical_model_accepted=True)
    print(
        f"lived object: keys={evidence['cluster_keys']} partition={evidence['partition']} "
        f"evidence={evidence['evidence']} applied={evidence['applied']}"
    )
    if evidence["cluster_keys"][:1] != ["event_date"] or evidence["evidence"] != "access_history":
        raise SystemExit("access history lost to the name map or to SQL text")

    text_only = [row for row in rows if row["source"] == "sql_text"]
    degraded = propose_layout(lived, name_map, text_only, logical_model_accepted=True)
    print(f"sql text only: keys={degraded['cluster_keys']} evidence={degraded['evidence']}")
    if degraded["evidence"] != "sql_text_degraded" or degraded["cluster_keys"] != ["customer_id"]:
        raise SystemExit("degraded mode did not label itself")

    cliff = propose_layout(
        lived,
        name_map,
        rows,
        logical_model_accepted=True,
        grain_requires_partition_on="customer_id",
    )
    print(f"grain needs customer partition: cliff={cliff['cliff']} partition={cliff['partition']}")
    if not cliff["cliff"] or cliff["partition"] == "customer_id":
        raise SystemExit("high-cardinality partition was treated as physical layout")

    date_only = [row for row in rows if row["source"] == "access_history" and row["filter_columns"] == ["event_date"]]
    customer_only = [
        row for row in rows if row["source"] == "access_history" and row["filter_columns"] == ["customer_id"]
    ]
    cost_rows = date_only + customer_only
    prior_bytes = relative_bytes(cost_rows, ["customer_id"])
    evidence_bytes = relative_bytes(cost_rows, ["event_date"])
    print(
        f"relative bytes on 80 date + 20 customer queries, "
        f"leading-key prune at 15%: prior={prior_bytes} evidence={evidence_bytes}"
    )
    if evidence_bytes >= prior_bytes:
        raise SystemExit("evidence policy did not beat the prior on this workload")

    scale = propose_scale(90, 20, binding["scaling"]["quota_credits_per_day"], False)
    print(f"scale past quota: status={scale['status']} applied={scale['applied']}")
    if scale["status"] != "cliff" or scale["applied"]:
        raise SystemExit("auto-scale crossed the quota")

    visible = slice_for_natural_language(binding)
    blob = str(visible)
    if "secret://" in blob or "credential_scope" in blob or "hunter2" in blob:
        raise SystemExit("natural-language slice saw a credential")
    print(f"natural-language slice objects: {[obj['name'] for obj in visible['objects']]}")
    print("prototype passed")


def _route(doc: dict[str, Any], symptom: str) -> dict[str, Any]:
    for route in doc["alarm_routes"]["routes"]:
        if route["symptom"] == symptom:
            return route
    raise KeyError(symptom)


if __name__ == "__main__":
    main()
