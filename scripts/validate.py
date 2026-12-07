#!/usr/bin/env python3
"""
RCV Ledger v0.1 Reference Validator.

Validates:
- Strict JSON serialization
- JSON Schema Draft 2020-12
- Event-level semantic constraints
- Collection-level causal integrity
- Directed acyclic event lineage
- Circulation origin and continuity
- Evidence requirements
- Virtual value distribution limits
- Expected-invalid fixtures
- Specification reference test matrix

Python: 3.11+
Dependency: jsonschema[format]

No AI API, database, network access, or financial settlement
functionality is required.
"""

from __future__ import annotations

import argparse
import json
import re
import sys

from collections import defaultdict, deque
from copy import deepcopy
from datetime import datetime
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


# ============================================================
# 1. Configuration
# ============================================================

ROOT = Path(__file__).resolve().parents[1]

SCHEMA_PATH = (
    ROOT / "schemas" / "circulation-event.schema.json"
)

EXAMPLES_DIR = ROOT / "examples"

SPEC_VERSION = "0.1"

TOLERANCE = Fraction(1, 10**9)

EVENT_UNITS = {
    "question_origin": None,
    "reasoning_consumption": "RP",
    "structure_creation": "SP",
    "attribution": None,
    "execution": "EP",
    "structure_reuse": "CF",
    "value_assessment": "KV",
    "virtual_royalty": "KV",
    "circulation_return": "CF",
}

INDIVIDUAL_EXAMPLES = [
    "question-origin.json",
    "reasoning-consumption.json",
    "structure-creation.json",
    "attribution.json",
    "execution.json",
    "structure-reuse.json",
    "value-assessment.json",
    "virtual-royalty.json",
]

TIMESTAMP_PATTERN = re.compile(
    r"^\d{4}-\d{2}-\d{2}[Tt]"
    r"\d{2}:\d{2}:\d{2}"
    r"(?:\.\d+)?"
    r"(?:[Zz]|[+-]\d{2}:\d{2})$"
)


# ============================================================
# 2. Validation Errors
# ============================================================

class RCVValidationError(Exception):

    def __init__(self, code, message):
        self.code = code
        self.message = message

        super().__init__(
            f"{code}: {message}"
        )


def require(condition, code, message):

    if not condition:
        raise RCVValidationError(
            code,
            message,
        )


# ============================================================
# 3. Strict JSON Parsing
# ============================================================

def reject_duplicate_keys(pairs):

    result = {}

    for key, value in pairs:

        require(
            key not in result,
            "RCV-001",
            f"Duplicate JSON key: {key}",
        )

        result[key] = value

    return result


def reject_non_finite_constant(value):

    raise RCVValidationError(
        "RCV-001",
        f"Forbidden JSON numeric constant: {value}",
    )


def parse_json(text):

    try:
        return json.loads(
            text,
            object_pairs_hook=reject_duplicate_keys,
            parse_float=Decimal,
            parse_constant=reject_non_finite_constant,
        )

    except json.JSONDecodeError as exc:

        raise RCVValidationError(
            "RCV-001",
            f"Malformed JSON: {exc}",
        ) from exc


def load_json(path):

    path = Path(path)

    try:
        text = path.read_text(encoding="utf-8")

    except UnicodeError as exc:

        raise RCVValidationError(
            "RCV-001",
            f"Invalid UTF-8 document: {path.name}",
        ) from exc

    return parse_json(text)


# ============================================================
# 4. Numeric Integrity
# ============================================================

def is_valid_number(value):

    if isinstance(value, bool):
        return False

    if isinstance(value, int):
        return True

    if isinstance(value, Decimal):
        return value.is_finite()

    if isinstance(value, float):
        return Decimal(str(value)).is_finite()

    return False


def as_fraction(value):

    require(
        is_valid_number(value),
        "RCV-010",
        f"Invalid numeric value: {value}",
    )

    if isinstance(value, float):
        return Fraction(str(value))

    return Fraction(value)


def check_finite_numbers(value):

    if isinstance(value, dict):

        for item in value.values():
            check_finite_numbers(item)

    elif isinstance(value, list):

        for item in value:
            check_finite_numbers(item)

    elif isinstance(value, (float, Decimal)):

        require(
            is_valid_number(value),
            "RCV-001",
            "Non-finite numeric value detected",
        )


# ============================================================
# 5. Timestamp Handling
# ============================================================

def parse_timestamp(value):

    require(
        isinstance(value, str),
        "RCV-017",
        "Timestamp must be a string",
    )

    require(
        TIMESTAMP_PATTERN.fullmatch(value) is not None,
        "RCV-017",
        f"Invalid timestamp format: {value}",
    )

    normalized = value.upper()

    if normalized.endswith("Z"):
        normalized = normalized[:-1] + "+00:00"

    # RFC 3339 allows leap seconds. This lightweight reference
    # validator intentionally rejects unsupported leap seconds
    # rather than silently normalizing them.

    offset = normalized[-6:]

    require(
        int(offset[1:3]) <= 23
        and int(offset[4:6]) <= 59,
        "RCV-017",
        f"Invalid timezone offset: {value}",
    )

    try:

        # Preserve sub-microsecond precision separately.
        match = re.search(
            r"\.(\d+)",
            normalized,
        )

        fractional = (
            Fraction(int(match.group(1)), 10 ** len(match.group(1)))
            if match else Fraction(0)
        )

        whole_seconds = re.sub(
            r"\.\d+",
            "",
            normalized,
        )

        result = datetime.fromisoformat(
            whole_seconds
        )

        require(
            result.tzinfo is not None,
            "RCV-017",
            "Timestamp must include a timezone offset",
        )

        epoch = datetime.fromisoformat(
            "1970-01-01T00:00:00+00:00"
        )

        delta = result - epoch

        return (
            Fraction(
                delta.days * 86400 + delta.seconds
            )
            + fractional
        )

    except (ValueError, OverflowError) as exc:

        raise RCVValidationError(
            "RCV-017",
            f"Unsupported or invalid timestamp: {value}",
        ) from exc


# ============================================================
# 6. JSON Schema Initialization
# ============================================================

def create_schema_validator():

    schema = load_json(SCHEMA_PATH)

    Draft202012Validator.check_schema(schema)

    return Draft202012Validator(
        schema,
        format_checker=FormatChecker(),
    )


def validate_schema(event, validator):

    errors = list(
        validator.iter_errors(event)
    )

    if not errors:
        return

    error = errors[0]

    path = ".".join(
        str(item)
        for item in error.absolute_path
    )

    location = path or "<root>"

    raise RCVValidationError(
        "RCV-002",
        f"Schema violation at {location}: "
        f"{error.message}",
    )


# ============================================================
# 7. Local Event Validation
# ============================================================

def validate_event(event, validator):

    require(
        isinstance(event, dict),
        "RCV-002",
        "An event must be a JSON object",
    )

    check_finite_numbers(event)

    if "spec_version" in event:

        require(
            event["spec_version"] == SPEC_VERSION,
            "RCV-003",
            "Unsupported specification version",
        )

    if "event_type" in event:

        event_type = event["event_type"]

        require(
            isinstance(event_type, str)
            and event_type in EVENT_UNITS,
            "RCV-004",
            f"Unknown event type: {event_type}",
        )

    # JSON Schema establishes the required field structure
    # before semantic rules access nested objects.

    validate_schema(event, validator)

    event_id = event["event_id"]

    event_type = event["event_type"]

    parents = event["parent_event_ids"]

    payload = event.get("payload", {})

    measurements = event["measurements"]

    evidence = event.get("evidence_refs", [])

    parse_timestamp(event["timestamp"])

    # --------------------------------------------------------
    # 7.1 Self-reference
    # --------------------------------------------------------

    require(
        event_id not in parents,
        "RCV-007",
        f"Event references itself: {event_id}",
    )

    # --------------------------------------------------------
    # 7.2 Accounting dimensions
    # --------------------------------------------------------

    allowed_unit = EVENT_UNITS[event_type]

    measurement_keys = set()

    for measurement in measurements:

        unit = measurement["unit"]

        method_id = measurement["method_id"]

        amount = measurement["amount"]

        status = measurement["status"]

        require(
            allowed_unit is not None
            and unit == allowed_unit,
            "RCV-009",
            f"{event_id}: invalid accounting unit {unit}",
        )

        require(
            is_valid_number(amount)
            and amount >= 0,
            "RCV-010",
            f"{event_id}: invalid measurement amount",
        )

        key = (
            unit,
            method_id,
        )

        require(
            key not in measurement_keys,
            "RCV-024",
            f"{event_id}: duplicate measurement identity {key}",
        )

        measurement_keys.add(key)

        if status == "verified":

            require(
                bool(
                    measurement.get("evidence_refs")
                ),
                "RCV-011",
                f"{event_id}: verified measurement "
                "requires measurement-level evidence",
            )

    # --------------------------------------------------------
    # 7.3 Structural lineage
    # --------------------------------------------------------

    if event_type == "structure_creation":

        structure_id = payload["structure_id"]

        parent_structures = payload.get(
            "parent_structure_ids",
            [],
        )

        require(
            structure_id not in parent_structures,
            "RCV-023",
            f"{event_id}: structural self-reference",
        )

    # --------------------------------------------------------
    # 7.4 Attribution
    # --------------------------------------------------------

    if event_type == "attribution":

        if payload["attribution_status"] == "verified":

            require(
                bool(evidence),
                "RCV-011",
                f"{event_id}: verified attribution "
                "requires event-level evidence",
            )

        if "contribution_ratio" in payload:

            ratio = payload["contribution_ratio"]

            require(
                is_valid_number(ratio)
                and 0 <= ratio <= 1,
                "RCV-012",
                f"{event_id}: invalid contribution ratio",
            )

        related_structures = payload.get(
            "related_structure_ids",
            [],
        )

        require(
            payload["structure_id"]
            not in related_structures,
            "RCV-023",
            f"{event_id}: attribution references "
            "the target structure itself",
        )

    # --------------------------------------------------------
    # 7.5 Realized value
    # --------------------------------------------------------

    if event_type == "value_assessment":

        if payload["value_state"] == "realized":

            require(
                bool(evidence),
                "RCV-011",
                f"{event_id}: realized value "
                "requires event-level evidence",
            )

            for measurement in measurements:

                require(
                    measurement["status"]
                    in {"measured", "verified"},
                    "RCV-023",
                    f"{event_id}: invalid realized "
                    "value measurement status",
                )

    # --------------------------------------------------------
    # 7.6 Virtual value distribution
    # --------------------------------------------------------

    if event_type == "virtual_royalty":

        require(
            payload["settlement_mode"] == "virtual",
            "RCV-013",
            f"{event_id}: actual settlement is forbidden",
        )

        recipients = set()

        total_ratio = Fraction(0)

        for allocation in payload["allocations"]:

            recipient = allocation["recipient_id"]

            ratio = allocation["ratio"]

            require(
                recipient not in recipients,
                "RCV-014",
                f"{event_id}: duplicate recipient "
                f"{recipient}",
            )

            require(
                is_valid_number(ratio)
                and 0 <= ratio <= 1,
                "RCV-014",
                f"{event_id}: invalid allocation ratio",
            )

            recipients.add(recipient)

            total_ratio += as_fraction(ratio)

        require(
            abs(total_ratio - 1) <= TOLERANCE,
            "RCV-014",
            f"{event_id}: allocation ratios "
            f"must sum to one; actual={total_ratio}",
        )

        require(
            payload["assessment_event_id"] in parents,
            "RCV-021",
            f"{event_id}: assessment must be "
            "a direct parent",
        )

    return True


# ============================================================
# 8. Event Index and Identity Validation
# ============================================================

def build_event_index(events):

    index = {}

    reuse_ids = set()

    distribution_ids = set()

    for event in events:

        event_id = event["event_id"]

        require(
            event_id not in index,
            "RCV-005",
            f"Duplicate event ID: {event_id}",
        )

        index[event_id] = event

        event_type = event["event_type"]

        payload = event.get("payload", {})

        if event_type == "structure_reuse":

            reuse_id = payload["reuse_id"]

            require(
                reuse_id not in reuse_ids,
                "RCV-019",
                f"Duplicate reuse ID: {reuse_id}",
            )

            reuse_ids.add(reuse_id)

        if event_type == "virtual_royalty":

            distribution_id = payload[
                "distribution_id"
            ]

            require(
                distribution_id not in distribution_ids,
                "RCV-020",
                f"Duplicate distribution ID: "
                f"{distribution_id}",
            )

            distribution_ids.add(distribution_id)

    return index


# ============================================================
# 9. Parent Reference Validation
# ============================================================

def validate_parent_references(index):

    for event_id, event in index.items():

        for parent_id in event["parent_event_ids"]:

            require(
                parent_id in index,
                "RCV-006",
                f"{event_id}: unresolved parent "
                f"{parent_id}",
            )


# ============================================================
# 10. DAG Validation
# ============================================================

def validate_dag(index):

    children = defaultdict(list)

    indegree = {
        event_id: 0
        for event_id in index
    }

    for event_id, event in index.items():

        for parent_id in event["parent_event_ids"]:

            children[parent_id].append(
                event_id
            )

            indegree[event_id] += 1

    queue = deque(
        event_id
        for event_id, degree in indegree.items()
        if degree == 0
    )

    order = []

    while queue:

        event_id = queue.popleft()

        order.append(event_id)

        for child_id in children[event_id]:

            indegree[child_id] -= 1

            if indegree[child_id] == 0:
                queue.append(child_id)

    require(
        len(order) == len(index),
        "RCV-008",
        "Cyclic causal dependency detected",
    )

    return order


# ============================================================
# 11. Timestamp Relationship Validation
# ============================================================

def validate_timestamps(index):

    timestamps = {
        event_id: parse_timestamp(
            event["timestamp"]
        )
        for event_id, event in index.items()
    }

    for event_id, event in index.items():

        for parent_id in event["parent_event_ids"]:

            require(
                timestamps[parent_id]
                <= timestamps[event_id],
                "RCV-017",
                f"{event_id}: parent {parent_id} "
                "occurs after its child",
            )


# ============================================================
# 12. Circulation Membership
# ============================================================

def validate_circulation_membership(index, order):

    groups = defaultdict(list)

    for event in index.values():

        groups[
            event["circulation_id"]
        ].append(event)

    origins = {}

    # Exactly one question origin per circulation.

    for circulation_id, members in groups.items():

        questions = [
            event["event_id"]
            for event in members
            if event["event_type"]
            == "question_origin"
        ]

        require(
            len(questions) == 1,
            "RCV-015",
            f"{circulation_id}: expected one question "
            f"origin, found {len(questions)}",
        )

        origins[circulation_id] = questions[0]

    # Cross-circulation references are allowed only
    # from a return event to a new question origin.

    for event_id, event in index.items():

        for parent_id in event["parent_event_ids"]:

            parent = index[parent_id]

            same_circulation = (
                parent["circulation_id"]
                == event["circulation_id"]
            )

            if event["event_type"] == "question_origin":

                require(
                    not same_circulation
                    and parent["event_type"]
                    == "circulation_return",
                    "RCV-016",
                    f"{event_id}: invalid question "
                    f"origin parent {parent_id}",
                )

            else:

                require(
                    same_circulation,
                    "RCV-016",
                    f"{event_id}: forbidden "
                    f"cross-circulation parent {parent_id}",
                )

    # Use topological order to check that every event
    # is reachable from its own circulation origin.

    reachable = set()

    for event_id in order:

        event = index[event_id]

        circulation_id = event["circulation_id"]

        if event_id == origins[circulation_id]:

            reachable.add(event_id)

            continue

        has_origin_path = any(
            parent_id in reachable
            and index[parent_id]["circulation_id"]
            == circulation_id
            for parent_id
            in event["parent_event_ids"]
        )

        require(
            has_origin_path,
            "RCV-025",
            f"{event_id}: no causal path from "
            f"origin {origins[circulation_id]}",
        )

        reachable.add(event_id)


# ============================================================
# 13. Causal Ancestry
# ============================================================

def get_ancestor_ids(event_id, index):

    ancestors = set()

    stack = list(
        index[event_id]["parent_event_ids"]
    )

    while stack:

        parent_id = stack.pop()

        if parent_id in ancestors:
            continue

        ancestors.add(parent_id)

        stack.extend(
            index[parent_id]["parent_event_ids"]
        )

    return ancestors


# ============================================================
# 14. Realized Value Ancestry
# ============================================================

def validate_realized_value(index):

    for event_id, event in index.items():

        if event["event_type"] != "value_assessment":
            continue

        payload = event["payload"]

        if payload["value_state"] != "realized":
            continue

        structure_id = payload["structure_id"]

        ancestors = get_ancestor_ids(
            event_id,
            index,
        )

        supporting_activity = False

        for ancestor_id in ancestors:

            ancestor = index[ancestor_id]

            ancestor_payload = ancestor.get(
                "payload",
                {},
            )

            if (
                ancestor_payload.get("structure_id")
                != structure_id
            ):
                continue

            if (
                ancestor["event_type"]
                == "structure_reuse"
            ):

                supporting_activity = True
                break

            if (
                ancestor["event_type"] == "execution"
                and ancestor_payload["execution_status"]
                in {"completed", "partial"}
            ):

                supporting_activity = True
                break

        require(
            supporting_activity,
            "RCV-018",
            f"{event_id}: realized value has no "
            "supporting execution or reuse ancestry",
        )


# ============================================================
# 15. Virtual Distribution Accounting
# ============================================================

def validate_virtual_distributions(index):

    distributed_totals = defaultdict(Fraction)

    assessment_limits = {}

    for event_id, event in index.items():

        if event["event_type"] != "virtual_royalty":
            continue

        payload = event["payload"]

        assessment_id = payload[
            "assessment_event_id"
        ]

        require(
            assessment_id in index,
            "RCV-021",
            f"{event_id}: unknown assessment "
            f"{assessment_id}",
        )

        assessment = index[assessment_id]

        require(
            assessment["event_type"]
            == "value_assessment",
            "RCV-021",
            f"{event_id}: referenced event "
            "is not a value assessment",
        )

        require(
            assessment_id
            in event["parent_event_ids"],
            "RCV-021",
            f"{event_id}: assessment "
            "is not a direct parent",
        )

        require(
            assessment["circulation_id"]
            == event["circulation_id"],
            "RCV-021",
            f"{event_id}: assessment "
            "belongs to another circulation",
        )

        require(
            assessment["payload"]["structure_id"]
            == payload["structure_id"],
            "RCV-021",
            f"{event_id}: assessment structure mismatch",
        )

        measurement = event["measurements"][0]

        method_id = measurement["method_id"]

        distribution_amount = as_fraction(
            measurement["amount"]
        )

        matching_measurements = [
            item
            for item in assessment["measurements"]
            if item["unit"] == "KV"
            and item["method_id"] == method_id
        ]

        require(
            len(matching_measurements) == 1,
            "RCV-021",
            f"{event_id}: no unique matching "
            f"assessment method {method_id}",
        )

        assessment_amount = as_fraction(
            matching_measurements[0]["amount"]
        )

        require(
            distribution_amount
            <= assessment_amount + TOLERANCE,
            "RCV-022",
            f"{event_id}: individual distribution "
            "exceeds assessment amount",
        )

        key = (
            assessment_id,
            method_id,
        )

        distributed_totals[key] += (
            distribution_amount
        )

        assessment_limits[key] = (
            assessment_amount
        )

    # Check cumulative totals independently of input order.

    for key, total in distributed_totals.items():

        limit = assessment_limits[key]

        require(
            total <= limit + TOLERANCE,
            "RCV-022",
            "Excess cumulative virtual distribution: "
            f"assessment={key[0]}, "
            f"method={key[1]}, "
            f"assessment_amount={limit} KV, "
            f"distributed_amount={total} KV, "
            f"excess={total - limit} KV",
        )


# ============================================================
# 16. Circulation Return Validation
# ============================================================

def validate_returns(index):

    for event_id, event in index.items():

        if event["event_type"] != "circulation_return":
            continue

        payload = event["payload"]

        if payload["return_type"] != "virtual_value_return":
            continue

        structure_id = payload.get(
            "structure_id"
        )

        ancestors = get_ancestor_ids(
            event_id,
            index,
        )

        supporting_distribution = False

        for ancestor_id in ancestors:

            ancestor = index[ancestor_id]

            if ancestor["event_type"] != "virtual_royalty":
                continue

            if structure_id is not None:

                if (
                    ancestor["payload"]["structure_id"]
                    != structure_id
                ):
                    continue

            supporting_distribution = True

            break

        require(
            supporting_distribution,
            "RCV-026",
            f"{event_id}: virtual value return "
            "has no supporting royalty ancestry",
        )


# ============================================================
# 17. Collection Validation
# ============================================================

def validate_collection(events, validator):

    require(
        isinstance(events, list),
        "RCV-002",
        "A complete collection must be a JSON array",
    )

    require(
        len(events) > 0,
        "RCV-002",
        "An event collection cannot be empty",
    )

    for event in events:

        validate_event(
            event,
            validator,
        )

    index = build_event_index(events)

    validate_parent_references(index)

    order = validate_dag(index)

    validate_timestamps(index)

    validate_circulation_membership(
        index,
        order,
    )

    validate_realized_value(index)

    validate_virtual_distributions(index)

    validate_returns(index)

    return True


def validate_document(document, validator):

    if isinstance(document, dict):

        return validate_event(
            document,
            validator,
        )

    if isinstance(document, list):

        return validate_collection(
            document,
            validator,
        )

    raise RCVValidationError(
        "RCV-002",
        "Expected an event object or collection array",
    )


# ============================================================
# 18. Expected Result Test Harness
# ============================================================

class TestRunner:

    def __init__(self):

        self.passed = 0

        self.failed = 0

    def expect_pass(self, name, action):

        try:

            action()

        except Exception as exc:

            self.failed += 1

            print(
                f"[FAIL] {name}: {exc}"
            )

            return

        self.passed += 1

        print(
            f"[PASS] {name}"
        )

    def expect_reject(
        self,
        name,
        action,
        expected_codes,
    ):

        if isinstance(expected_codes, str):

            expected_codes = {
                expected_codes
            }

        else:

            expected_codes = set(
                expected_codes
            )

        try:

            action()

        except RCVValidationError as exc:

            if exc.code not in expected_codes:

                self.failed += 1

                print(
                    f"[FAIL] {name}: "
                    f"expected {sorted(expected_codes)}, "
                    f"received {exc}"
                )

                return

            self.passed += 1

            print(
                f"[EXPECTED REJECTION] "
                f"{name}: {exc}"
            )

            return

        except Exception as exc:

            self.failed += 1

            print(
                f"[FAIL] {name}: "
                f"unexpected operational error: {exc}"
            )

            return

        self.failed += 1

        print(
            f"[FAIL] {name}: "
            "invalid input was accepted"
        )

    def summary(self):

        print()

        print("=" * 60)

        print("RCV Ledger Validation Summary")

        print("=" * 60)

        print(
            f"Successful tests : {self.passed}"
        )

        print(
            f"Failed tests     : {self.failed}"
        )

        print(
            f"Total tests      : "
            f"{self.passed + self.failed}"
        )

        if self.failed:

            print(
                "Validation suite failed."
            )

            return 1

        print(
            "All expected validation outcomes satisfied."
        )

        return 0


# ============================================================
# 19. Example Fixture Validation
# ============================================================

def run_example_tests(runner, validator):

    print()

    print("=== Example Fixture Validation ===")

    for filename in INDIVIDUAL_EXAMPLES:

        runner.expect_pass(
            filename,
            lambda name=filename: validate_event(
                load_json(EXAMPLES_DIR / name),
                validator,
            ),
        )

    runner.expect_pass(
        "full-circulation.json",
        lambda: validate_collection(
            load_json(
                EXAMPLES_DIR / "full-circulation.json"
            ),
            validator,
        ),
    )

    invalid = load_json(
        EXAMPLES_DIR / "invalid-circulation.json"
    )

    # The intentionally invalid collection must consist
    # of individually valid events.

    def check_invalid_fixture_events():

        require(
            isinstance(invalid, list)
            and bool(invalid),
            "RCV-002",
            "Invalid fixture must be a non-empty array",
        )

        for event in invalid:

            validate_event(
                event,
                validator,
            )

    runner.expect_pass(
        "invalid-circulation.json: "
        "individual event validation",
        check_invalid_fixture_events,
    )

    runner.expect_reject(
        "invalid-circulation.json",
        lambda: validate_collection(
            invalid,
            validator,
        ),
        "RCV-022",
    )


# ============================================================
# 20. Test Data Helpers
# ============================================================

def find_event(events, event_id):

    for event in events:

        if event["event_id"] == event_id:

            return event

    raise KeyError(
        f"Test fixture event not found: {event_id}"
    )


def change_event(
    base,
    event_id,
    modification,
):

    events = deepcopy(base)

    event = find_event(
        events,
        event_id,
    )

    modification(event)

    return events


def set_payload(event, key, value):

    event["payload"][key] = value


def set_measurement(event, key, value):

    event["measurements"][0][key] = value


def make_realized(event):

    event["payload"]["value_state"] = (
        "realized"
    )

    event["measurements"][0]["status"] = (
        "measured"
    )


# ============================================================
# 21. Specification Reference Test Matrix
# ============================================================

def run_reference_tests(runner, validator):

    print()

    print("=== Specification Reference Tests ===")

    base = load_json(
        EXAMPLES_DIR / "full-circulation.json"
    )

    def event(event_id):

        return deepcopy(
            find_event(base, event_id)
        )

    def expect_event_reject(
        name,
        event_id,
        mutation,
        codes,
    ):

        def action():

            item = event(event_id)

            mutation(item)

            validate_event(
                item,
                validator,
            )

        runner.expect_reject(
            name,
            action,
            codes,
        )

    def expect_collection_reject(
        name,
        event_id,
        mutation,
        codes,
    ):

        runner.expect_reject(
            name,
            lambda: validate_collection(
                change_event(
                    base,
                    event_id,
                    mutation,
                ),
                validator,
            ),
            codes,
        )

    # --------------------------------------------------------
    # T-001 to T-008: Valid event types
    # --------------------------------------------------------

    names = [
        "question origin",
        "reasoning consumption",
        "structure creation",
        "attribution",
        "execution",
        "structure reuse",
        "value assessment",
        "virtual royalty",
    ]

    for number, name in enumerate(
        names,
        start=1,
    ):

        event_id = f"RCV-E{number:03d}"

        runner.expect_pass(
            f"T-{number:03d} valid {name}",
            lambda eid=event_id: validate_event(
                event(eid),
                validator,
            ),
        )

    # T-009: Complete circulation.

    runner.expect_pass(
        "T-009 valid complete circulation",
        lambda: validate_collection(
            deepcopy(base),
            validator,
        ),
    )

    # T-010: Multiple causal parents.

    def multiple_parents():

        item = event("RCV-E007")

        require(
            len(item["parent_event_ids"]) >= 2,
            "RCV-023",
            "Test requires multiple parents",
        )

        validate_collection(
            deepcopy(base),
            validator,
        )

    runner.expect_pass(
        "T-010 multiple causal parents",
        multiple_parents,
    )

    # T-011: Valid cross-circulation return.

    def cross_circulation():

        origin = event("RCV-E010")

        require(
            "RCV-E009"
            in origin["parent_event_ids"],
            "RCV-016",
            "Test requires a return reference",
        )

        require(
            origin["circulation_id"]
            != event("RCV-E009")["circulation_id"],
            "RCV-016",
            "Test requires distinct circulations",
        )

        validate_collection(
            deepcopy(base),
            validator,
        )

    runner.expect_pass(
        "T-011 valid cross-circulation return",
        cross_circulation,
    )

    # T-012: Question-only circulation.

    runner.expect_pass(
        "T-012 question-only circulation",
        lambda: validate_collection(
            [event("RCV-E001")],
            validator,
        ),
    )

    # T-013: Duplicate event identifier.

    runner.expect_reject(
        "T-013 duplicate event identifier",
        lambda: validate_collection(
            deepcopy(base)
            + [event("RCV-E001")],
            validator,
        ),
        "RCV-005",
    )

    # T-014: Missing parent.

    expect_collection_reject(
        "T-014 missing parent event",
        "RCV-E002",
        lambda e: e.update(
            parent_event_ids=["MISSING-EVENT"]
        ),
        "RCV-006",
    )

    # T-015: Self-reference.

    expect_event_reject(
        "T-015 self-reference",
        "RCV-E002",
        lambda e: e.update(
            parent_event_ids=["RCV-E002"]
        ),
        "RCV-007",
    )

    # T-016: Cyclic causal graph.

    expect_collection_reject(
        "T-016 cyclic causal dependency",
        "RCV-E002",
        lambda e: e.update(
            parent_event_ids=["RCV-E003"]
        ),
        "RCV-008",
    )

    # T-017: Invalid accounting dimension.

    expect_event_reject(
        "T-017 invalid accounting dimension",
        "RCV-E002",
        lambda e: set_measurement(
            e, "unit", "KV"
        ),
        {"RCV-002", "RCV-009"},
    )

    # T-018: Negative measurement.

    expect_event_reject(
        "T-018 negative measurement amount",
        "RCV-E002",
        lambda e: set_measurement(
            e, "amount", -1
        ),
        {"RCV-002", "RCV-010"},
    )

    # T-019: Verified measurement without evidence.

    expect_event_reject(
        "T-019 verified measurement without evidence",
        "RCV-E002",
        lambda e: set_measurement(
            e, "status", "verified"
        ),
        {"RCV-002", "RCV-011"},
    )

    # T-020: Verified attribution without evidence.

    def invalid_verified_attribution(item):

        set_payload(
            item,
            "attribution_status",
            "verified",
        )

        item.pop(
            "evidence_refs",
            None,
        )

    expect_event_reject(
        "T-020 verified attribution without evidence",
        "RCV-E004",
        invalid_verified_attribution,
        {"RCV-002", "RCV-011"},
    )

    # T-021: Invalid contribution ratio.

    expect_event_reject(
        "T-021 invalid contribution ratio",
        "RCV-E004",
        lambda e: set_payload(
            e, "contribution_ratio", 1.2
        ),
        {"RCV-002", "RCV-012"},
    )

    # T-022: Actual settlement.

    expect_event_reject(
        "T-022 forbidden settlement mode",
        "RCV-E008",
        lambda e: set_payload(
            e, "settlement_mode", "actual"
        ),
        {"RCV-002", "RCV-013"},
    )

    # T-023: Invalid allocation total.

    def invalid_allocation_total(item):

        item["payload"]["allocations"][0][
            "ratio"
        ] = Decimal("0.8")

    expect_event_reject(
        "T-023 invalid allocation total",
        "RCV-E008",
        invalid_allocation_total,
        "RCV-014",
    )

    # T-024: Duplicate recipient with different ratios.
    # The objects remain distinct at schema level.

    def duplicate_recipient(item):

        allocations = item["payload"][
            "allocations"
        ]

        allocations[1]["recipient_id"] = (
            allocations[0]["recipient_id"]
        )

    expect_event_reject(
        "T-024 duplicate allocation recipient",
        "RCV-E008",
        duplicate_recipient,
        "RCV-014",
    )

    # T-025: Missing circulation origin.

    expect_collection_reject(
        "T-025 missing circulation origin",
        "RCV-E001",
        lambda e: e.update(
            circulation_id="RCV-C999"
        ),
        "RCV-015",
    )

    # T-026: Multiple origins in one circulation.

    def multiple_origins():

        items = deepcopy(base)

        new_origin = event("RCV-E001")

        new_origin["event_id"] = "RCV-E999"

        new_origin["payload"][
            "question_id"
        ] = "Q-999"

        items.append(new_origin)

        validate_collection(
            items,
            validator,
        )

    runner.expect_reject(
        "T-026 multiple question origins",
        multiple_origins,
        "RCV-015",
    )

    # T-027: Forbidden cross-circulation reference.

    expect_collection_reject(
        "T-027 invalid cross-circulation reference",
        "RCV-E010",
        lambda e: e.update(
            parent_event_ids=["RCV-E003"]
        ),
        "RCV-016",
    )

    # T-028: Parent occurs after child.

    expect_collection_reject(
        "T-028 invalid timestamp relationship",
        "RCV-E002",
        lambda e: e.update(
            timestamp="2026-12-02T07:00:00Z"
        ),
        "RCV-017",
    )

    # T-029: Realized value without evidence.

    def realized_without_evidence(item):

        make_realized(item)

        item.pop(
            "evidence_refs",
            None,
        )

    expect_event_reject(
        "T-029 realized value without evidence",
        "RCV-E007",
        realized_without_evidence,
        {"RCV-002", "RCV-011"},
    )

    # T-030: Realized value without supporting ancestry.

    def realized_without_activity(item):

        make_realized(item)

        item["parent_event_ids"] = [
            "RCV-E004"
        ]

    expect_collection_reject(
        "T-030 realized value without activity",
        "RCV-E007",
        realized_without_activity,
        "RCV-018",
    )

    # T-031: Duplicate reuse identifier.

    def duplicate_reuse():

        items = deepcopy(base)

        new_reuse = event("RCV-E006")

        new_reuse["event_id"] = "RCV-E031"

        items.append(new_reuse)

        validate_collection(
            items,
            validator,
        )

    runner.expect_reject(
        "T-031 duplicate reuse identifier",
        duplicate_reuse,
        "RCV-019",
    )

    # T-032: Duplicate distribution identifier.

    def duplicate_distribution():

        items = deepcopy(base)

        new_distribution = event(
            "RCV-E008"
        )

        new_distribution[
            "event_id"
        ] = "RCV-E032"

        items.append(new_distribution)

        validate_collection(
            items,
            validator,
        )

    runner.expect_reject(
        "T-032 duplicate distribution identifier",
        duplicate_distribution,
        "RCV-020",
    )

    # T-033: Invalid assessment reference.

    def invalid_assessment(item):

        set_payload(
            item,
            "assessment_event_id",
            "RCV-E003",
        )

        item["parent_event_ids"] = [
            "RCV-E003"
        ]

    expect_collection_reject(
        "T-033 invalid assessment reference",
        "RCV-E008",
        invalid_assessment,
        "RCV-021",
    )

    # T-034: Excess cumulative virtual distribution.

    runner.expect_reject(
        "T-034 excess cumulative virtual distribution",
        lambda: validate_collection(
            load_json(
                EXAMPLES_DIR
                / "invalid-circulation.json"
            ),
            validator,
        ),
        "RCV-022",
    )

    # T-035: Duplicate measurement identity.

    def duplicate_measurement(item):

        measurement = deepcopy(
            item["measurements"][0]
        )

        measurement["amount"] = 250

        item["measurements"].append(
            measurement
        )

    expect_event_reject(
        "T-035 duplicate measurement identity",
        "RCV-E002",
        duplicate_measurement,
        "RCV-024",
    )

    # T-036: Unknown payload field.

    expect_event_reject(
        "T-036 unknown payload field",
        "RCV-E008",
        lambda e: set_payload(
            e,
            "payment_destination",
            "unsupported-destination",
        ),
        "RCV-002",
    )

    # T-037: Duplicate JSON object key.

    runner.expect_reject(
        "T-037 duplicate JSON key",
        lambda: parse_json(
            '{"event_id":"A","event_id":"B"}'
        ),
        "RCV-001",
    )

    # T-038: Non-finite JSON number.

    runner.expect_reject(
        "T-038 non-finite JSON number",
        lambda: parse_json(
            '{"amount":NaN}'
        ),
        "RCV-001",
    )

    # T-039: Invalid virtual value return ancestry.

    expect_collection_reject(
        "T-039 invalid virtual return ancestry",
        "RCV-E009",
        lambda e: e.update(
            parent_event_ids=["RCV-E007"]
        ),
        "RCV-026",
    )

    # T-040: Unsupported specification version.

    expect_event_reject(
        "T-040 unsupported specification version",
        "RCV-E001",
        lambda e: e.update(
            spec_version="9.9"
        ),
        "RCV-003",
    )

    # --------------------------------------------------------
    # Additional positive and boundary tests
    # --------------------------------------------------------

    runner.expect_pass(
        "T-041 valid realized value",
        lambda: validate_collection(
            change_event(
                base,
                "RCV-E007",
                make_realized,
            ),
            validator,
        ),
    )

    runner.expect_pass(
        "T-042 collection order independence",
        lambda: validate_collection(
            list(reversed(deepcopy(base))),
            validator,
        ),
    )

    runner.expect_pass(
        "T-043 valid circulation return event",
        lambda: validate_event(
            event("RCV-E009"),
            validator,
        ),
    )

    expect_event_reject(
        "T-044 structural self-reference",
        "RCV-E003",
        lambda e: set_payload(
            e,
            "parent_structure_ids",
            ["SAP-ASSET-001"],
        ),
        "RCV-023",
    )

    expect_collection_reject(
        "T-045 mismatched assessment structure",
        "RCV-E008",
        lambda e: set_payload(
            e,
            "structure_id",
            "SAP-ASSET-999",
        ),
        "RCV-021",
    )

    expect_collection_reject(
        "T-046 mismatched assessment method",
        "RCV-E008",
        lambda e: set_measurement(
            e,
            "method_id",
            "other-kv-method",
        ),
        "RCV-021",
    )

    expect_collection_reject(
        "T-047 excess individual distribution",
        "RCV-E008",
        lambda e: set_measurement(
            e, "amount", 101
        ),
        "RCV-022",
    )

    expect_event_reject(
        "T-048 boolean measurement amount",
        "RCV-E002",
        lambda e: set_measurement(
            e, "amount", True
        ),
        {"RCV-002", "RCV-010"},
    )

    runner.expect_reject(
        "T-049 empty collection",
        lambda: validate_collection(
            [],
            validator,
        ),
        "RCV-002",
    )

    # T-050: Correct cumulative distribution boundary.

    def valid_split_distribution():

        items = deepcopy(base)

        first = find_event(
            items,
            "RCV-E008",
        )

        first["measurements"][0][
            "amount"
        ] = 60

        second = deepcopy(first)

        second["event_id"] = "RCV-E050"

        second["payload"][
            "distribution_id"
        ] = "DIST-050"

        second["measurements"][0][
            "amount"
        ] = 40

        items.append(second)

        validate_collection(
            items,
            validator,
        )

    runner.expect_pass(
        "T-050 exact cumulative distribution boundary",
        valid_split_distribution,
    )

    # T-051: Wrong structure in supporting return.

    expect_collection_reject(
        "T-051 mismatched return structure",
        "RCV-E009",
        lambda e: set_payload(
            e,
            "structure_id",
            "SAP-ASSET-999",
        ),
        "RCV-026",
    )

    # T-052: Event-level evidence cannot replace
    # measurement-level evidence.

    def invalid_evidence_scope(item):

        item["evidence_refs"] = [
            "evidence://event-only"
        ]

        item["measurements"][0][
            "status"
        ] = "verified"

    expect_event_reject(
        "T-052 invalid measurement evidence scope",
        "RCV-E002",
        invalid_evidence_scope,
        {"RCV-002", "RCV-011"},
    )

    # T-053: Equivalent timezone offsets.

    runner.expect_pass(
        "T-053 equivalent timezone offset",
        lambda: validate_collection(
            change_event(
                base,
                "RCV-E002",
                lambda e: e.update(
                    timestamp="2026-12-02T17:00:00+09:00"
                ),
            ),
            validator,
        ),
    )

    # T-054: Non-finite positive infinity.

    runner.expect_reject(
        "T-054 forbidden Infinity",
        lambda: parse_json(
            '{"amount":Infinity}'
        ),
        "RCV-001",
    )

    # T-055: Missing timezone.

    expect_event_reject(
        "T-055 missing timezone offset",
        "RCV-E001",
        lambda e: e.update(
            timestamp="2026-12-02T07:59:00"
        ),
        {"RCV-002", "RCV-017"},
    )

    # T-056: Realized value must refer to the same asset.

    def realized_wrong_asset(item):

        make_realized(item)

        set_payload(
            item,
            "structure_id",
            "SAP-ASSET-999",
        )

    expect_collection_reject(
        "T-056 realized value structure mismatch",
        "RCV-E007",
        realized_wrong_asset,
        "RCV-018",
    )

    # T-057: Failed execution is insufficient
    # without another qualifying activity.

    def failed_execution():

        items = deepcopy(base)

        execution = find_event(
            items,
            "RCV-E005",
        )

        set_payload(
            execution,
            "execution_status",
            "failed",
        )

        assessment = find_event(
            items,
            "RCV-E007",
        )

        make_realized(assessment)

        assessment["parent_event_ids"] = [
            "RCV-E005"
        ]

        validate_collection(
            items,
            validator,
        )

    runner.expect_reject(
        "T-057 failed execution as realized value basis",
        failed_execution,
        "RCV-018",
    )

    # T-058: Unknown event type.

    expect_event_reject(
        "T-058 unknown event type",
        "RCV-E001",
        lambda e: e.update(
            event_type="unknown_event"
        ),
        "RCV-004",
    )

    # T-059: Attribution to a parent structure
    # must not include a contribution ratio.

    def invalid_dependency_ratio(item):

        set_payload(
            item,
            "attribution_type",
            "structural_dependency",
        )

        set_payload(
            item,
            "related_structure_ids",
            ["SAP-ASSET-100"],
        )

    expect_event_reject(
        "T-059 forbidden dependency contribution ratio",
        "RCV-E004",
        invalid_dependency_ratio,
        "RCV-002",
    )

    # T-060: Parent reference must remain in circulation.

    def cross_circulation_reasoning():

        items = deepcopy(base)

        new_event = event(
            "RCV-E002"
        )

        new_event["event_id"] = "RCV-E060"

        new_event["circulation_id"] = (
            "RCV-C002"
        )

        new_event["timestamp"] = (
            "2026-12-02T08:40:00Z"
        )

        items.append(new_event)

        validate_collection(
            items,
            validator,
        )

    runner.expect_reject(
        "T-060 forbidden cross-circulation reasoning",
        cross_circulation_reasoning,
        "RCV-016",
    )


# ============================================================
# 22. Command-Line Interface
# ============================================================

def main():

    parser = argparse.ArgumentParser(
        description=(
            "RCV Ledger v0.1 Reference Validator"
        ),
    )

    parser.add_argument(
        "--file",
        type=Path,
        help="Validate a single event or collection file",
    )

    parser.add_argument(
        "--expect-error",
        type=str,
        help="Expected RCV error code for --file",
    )

    parser.add_argument(
        "--examples-only",
        action="store_true",
        help="Run fixture validation without reference tests",
    )

    args = parser.parse_args()

    if args.expect_error and not args.file:

        parser.error(
            "--expect-error requires --file"
        )

    if args.file and args.examples_only:

        parser.error(
            "--file and --examples-only "
            "cannot be combined"
        )

    print("=" * 60)

    print("RCV Ledger v0.1 Reference Validator")

    print("=" * 60)

    try:

        validator = create_schema_validator()

    except Exception as exc:

        print(
            f"[FAIL] Schema initialization: {exc}"
        )

        return 1

    runner = TestRunner()

    runner.expect_pass(
        "JSON Schema Draft 2020-12 initialization",
        lambda: Draft202012Validator.check_schema(
            validator.schema
        ),
    )

    try:

        if args.file:

            def action():

                return validate_document(
                    load_json(args.file),
                    validator,
                )

            if args.expect_error:

                runner.expect_reject(
                    str(args.file),
                    action,
                    args.expect_error,
                )

            else:

                runner.expect_pass(
                    str(args.file),
                    action,
                )

        else:

            run_example_tests(
                runner,
                validator,
            )

            if not args.examples_only:

                run_reference_tests(
                    runner,
                    validator,
                )

    except Exception as exc:

        runner.failed += 1

        print(
            f"[FAIL] Operational error: {exc}"
        )

    return runner.summary()


if __name__ == "__main__":

    sys.exit(main())
