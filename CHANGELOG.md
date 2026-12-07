# Changelog

All notable changes to the Reasoning-Circulation-Value
Ledger (RCV Ledger) project will be documented in this file.

The format is based on Keep a Changelog,
and this project follows Semantic Versioning.

---

## [0.1.0] - 2026-12-07

### Initial Release — Event Lineage Foundation

The initial experimental release of
Reasoning-Circulation-Value Ledger (RCV Ledger).

RCV Ledger establishes a model-independent,
event-driven, reference-based accounting and
audit layer for tracing intellectual circulation
across human-AI ecosystems.

This release connects question origins,
reasoning resource consumption, structural
asset formation, contribution attribution,
execution, reuse, value assessment,
virtual distribution, and circulation return.

---

### Added

#### Core Specification

- Added `README.md`.
- Added `specs/rcv-ledger-v0.1.md`.
- Defined the seven fundamental principles.
- Established a model-independent architecture.
- Established a reference-based integration model.
- Defined normative event validation requirements.
- Defined event-level and collection-level conformance.
- Defined 26 validation error categories.

#### Accounting Dimensions

Introduced five independent accounting dimensions:

- RP — Reasoning Parameter
- SP — Structure Point
- EP — Execution Point
- KV — Knowledge Value
- CF — Circulation Flow

Established explicit separation between:

- Reasoning resource consumption
- Structural asset formation
- Execution activities
- Knowledge value assessment
- Knowledge circulation

Prohibited direct aggregation of heterogeneous
accounting dimensions.

Preserved the distinction between unknown
measurements and recorded zero values.

#### Event Model

Introduced nine core event types:

1. `question_origin`
2. `reasoning_consumption`
3. `structure_creation`
4. `attribution`
5. `execution`
6. `structure_reuse`
7. `value_assessment`
8. `virtual_royalty`
9. `circulation_return`

Defined a common event envelope containing:

- Specification version
- Event identifier
- Circulation identifier
- Event type
- Timestamp
- Actor identifier
- Parent event references
- Accounting measurements
- Visibility policy

Added optional external source references,
event-specific payloads, evidence references,
and human-readable descriptions.

#### Question Origin

- Added question origin registration.
- Added question lineage references.
- Established exactly one question origin
  per circulation in a complete collection.
- Supported question-only circulations.
- Supported privacy-preserving question identifiers.
- Allowed subsequent questions to reference
  previous circulation return events.

#### Structural Lineage

- Introduced Directed Acyclic Graph (DAG)
  based causal event lineage.
- Supported multiple causal predecessors.
- Supported branching and merging activities.
- Distinguished causal event lineage
  from structural asset lineage.
- Supported multiple parent structural assets.
- Prohibited self-referencing events.
- Prohibited cyclic causal dependencies.

#### Attribution

- Added structural dependency records.
- Added intellectual contribution records.
- Introduced attribution status classifications:
  - `estimated`
  - `agreed`
  - `verified`
- Added evidence requirements for verified claims.
- Separated intellectual contribution ratios
  from contractual distribution ratios.
- Preserved the distinction between
  attribution and legal ownership.

#### Execution and Reuse

- Added execution activity records.
- Introduced execution status classifications:
  - `completed`
  - `failed`
  - `partial`
  - `aborted`
- Added structural asset reuse records.
- Added reuse occurrence identifiers.
- Added duplicate reuse identifier detection.
- Distinguished execution completion
  from value realization.
- Distinguished structural reuse
  from verified resource savings.

#### Value Assessment

Introduced three value states:

- `potential`
- `assessed`
- `realized`

Added realized value requirements:

- Event-level evidence references.
- Compatible measurement status.
- Supporting execution or reuse ancestry.
- Matching structural asset identifiers.

Separated knowledge value from monetary value.

#### Virtual Value Distribution

- Added virtual royalty events.
- Added virtual distribution identifiers.
- Added recipient allocation records.
- Added allocation ratio validation.
- Added duplicate recipient detection.
- Added assessment event references.
- Added structural asset consistency checks.
- Added measurement method consistency checks.
- Added individual distribution limits.
- Added cumulative distribution limits.
- Prohibited actual financial settlement.

Established the following accounting constraints:

```text
Sum of allocation ratios = 1

Individual distribution <= Assessed value

Cumulative distribution <= Assessed value
```

Applied an absolute numerical tolerance of 10^-9
to the applicable ratio and amount comparisons.

#### Circulation Continuity

Introduced four circulation return types:

- `knowledge_return`
- `resource_return`
- `structural_return`
- `virtual_value_return`

Added causal ancestry requirements
for virtual value return events.

Supported cross-circulation connections
from return events to subsequent question origins.

Established the distinction between:

```text
Intellectual circulation: recurrent

Causal event lineage: acyclic
```

#### JSON Schema

Added:

```text
schemas/circulation-event.schema.json
```

Implemented JSON Schema Draft 2020-12
definitions for:

- Common event envelopes
- Event-specific payloads
- Accounting dimensions
- Measurement objects
- External source references
- Evidence references
- Attribution classifications
- Execution classifications
- Value states
- Virtual allocations
- Circulation return types

Added conditional validation rules
and prohibited unknown fields.

#### Example Fixtures

Added eight individual event examples:

```text
examples/question-origin.json
examples/reasoning-consumption.json
examples/structure-creation.json
examples/attribution.json
examples/execution.json
examples/structure-reuse.json
examples/value-assessment.json
examples/virtual-royalty.json
```

Added a complete circulation example:

```text
examples/full-circulation.json
```

The complete example contains:

- 10 events
- 9 event types
- 5 accounting dimensions
- 2 circulations
- 11 causal edges
- 1 cross-circulation connection

Added an intentionally invalid collection:

```text
examples/invalid-circulation.json
```

The invalid collection demonstrates excessive
cumulative virtual distribution:

```text
Assessed value:             100 KV
First virtual distribution:  80 KV
Second virtual distribution: 60 KV

Cumulative distribution:    140 KV
Excess distribution:         40 KV

Expected result:
REJECT — RCV-022
```

#### Python Reference Validator

Added:

```text
scripts/validate.py
```

Implemented:

- Strict JSON parsing
- Duplicate JSON key rejection
- Non-finite number rejection
- JSON Schema validation
- Event-level semantic validation
- Collection-level semantic validation
- Event identifier uniqueness
- Parent reference resolution
- DAG validation
- Timestamp relationship validation
- Circulation origin validation
- Origin reachability validation
- Cross-circulation boundary validation
- Realized value ancestry validation
- Virtual distribution accounting
- Virtual return ancestry validation

Used Kahn's algorithm for DAG validation.

Used iterative causal ancestry traversal.

Used Decimal and Fraction for precise
accounting calculations.

Added command-line validation modes:

```bash
python scripts/validate.py

python scripts/validate.py --examples-only

python scripts/validate.py \
  --file examples/full-circulation.json

python scripts/validate.py \
  --file examples/invalid-circulation.json \
  --expect-error RCV-022
```

#### Automated Test Suite

Added 72 validation checks:

| Category | Tests |
|---|---:|
| Schema initialization | 1 |
| Example fixture validation | 11 |
| Specification reference tests | 40 |
| Additional boundary tests | 20 |
| Total | 72 |

Added positive, negative, and boundary tests
covering structural, causal, and accounting
integrity.

Expected-invalid fixtures are considered
successful tests only when rejected for
an intended validation error category.

#### Continuous Integration

Added:

```text
.github/workflows/validate.yml
```

Configured GitHub Actions for:

- Push-triggered validation
- Pull request validation
- Manual workflow execution
- Python 3.11 validation
- Python 3.12 validation
- Python 3.13 validation
- Python syntax checking
- JSON Schema checking
- Complete reference test execution
- Independent normal fixture validation
- Independent RCV-022 rejection testing
- GitHub Actions step summaries

Configured read-only repository permissions
and per-job execution time limits.

GitHub Actions validation successfully passed,
as reported by the project maintainer.

#### Structural Capital Analysis

Added an informative analytical model
for reasoning resource savings:

```math
S_i = B_i - U_i - W_i
```

Added cumulative resource savings:

```math
S_{\mathrm{total}} =
\sum_{i=1}^{N} S_i
```

Added net resource return:

```math
R_{\mathrm{net}} =
S_{\mathrm{total}} - C - M
```

Added resource recovery rate:

```math
ROI_{\mathrm{resource}} =
\frac{R_{\mathrm{net}}}{C+M}
\times 100
```

Added break-even reuse analysis.

These models are informative research extensions
and are not mandatory for v0.1 conformance.

---

### Architecture

Established RCV Ledger as a logical integration
and audit layer.

The following protocols and architectural concepts
are identified as integration targets:

| Component | Responsibility |
|---|---|
| QuestionTube | Question origin and lineage |
| HIC | Intelligence circulation |
| RRAP | Reasoning resource accounting |
| SAP | Structural asset identification |
| Structural DNA | Structural lineage |
| RZIP | Reasoning artifact reuse |
| Royalty OS | Value attribution and distribution |
| GEAN | Economic and structural circulation |
| RCV Ledger | Cross-protocol tracing and auditing |

RCV Ledger does not replace the internal
functions of these components.

External protocol references are supported,
but native interoperability has not yet
been independently verified.

---

### Security and Safety Boundaries

Established explicit restrictions against:

- Actual monetary settlement
- Cryptocurrency transactions
- Transferable token issuance
- Automatic royalty payments
- Unauthorized execution instructions
- Automatic legal ownership determination

Established three visibility classifications:

- `public`
- `restricted`
- `private`

Visibility metadata declares an intended
disclosure policy but does not enforce
access control.

Separated structural validation from
factual and cryptographic verification.

No AI API, external database, blockchain,
or financial settlement infrastructure
is required by the reference validator.

---

### Validation Status

| Component | Status |
|---|---|
| Core specification | Implemented |
| JSON Schema | Implemented |
| Individual event fixtures | Implemented |
| Complete circulation fixture | Implemented |
| Expected-invalid fixture | Implemented |
| Python reference validator | Implemented |
| Automated test suite | Implemented |
| GitHub Actions | Passed |
| External protocol interoperability | Unverified |
| Cryptographic event authentication | Not implemented |
| Actual financial settlement | Not supported |

---

### Known Limitations

RCV Ledger v0.1.0 remains an experimental
specification and reference implementation.

Current limitations include:

- External source records are not automatically
  retrieved or authenticated.
- Evidence references are checked structurally,
  not independently verified.
- Actor identifiers are not authenticated.
- Measurement methods are not universally standardized.
- Accounting dimensions are not directly convertible.
- External protocol interoperability remains unverified.
- Semantic duplication across different identifiers
  is not automatically detected.
- Duplicate valuation across distinct assessment
  events is not automatically detected.
- Full correction event semantics are not implemented.
- Cryptographic signatures are not implemented.
- Persistent append-only enforcement is not implemented.
- Visibility policies require external enforcement.
- Partial collection verification is not implemented.
- RFC 3339 leap seconds are not supported
  by the reference validator.
- Dependency versions and GitHub Actions references
  are not fully pinned to immutable versions.
- Production-scale resource limits are not enforced.
- Actual financial settlement is outside the scope.

RCV Ledger does not guarantee factual authenticity,
legal validity, or cryptographic tamper resistance.

---

### Design Principles Established

1. Question Origin
2. Unit Separation
3. Structural Lineage
4. Event Integrity
5. Evidence-Based Attribution
6. Value Realization
7. Circulation Continuity

These principles establish the foundation
for future RCV Ledger development.

---

### Future Research

#### v0.2 — Interoperability

Candidate features:

- RRAP record adapters
- SAP asset reference resolution
- Structural DNA lineage mappings
- QuestionTube integration
- Royalty OS event mappings
- GEAN circulation mappings
- Event correction semantics
- Resource allocation and savings events

#### v0.3 — Integrity and Audit

Candidate features:

- Canonical event serialization
- Content hashing
- Signed event receipts
- Append-only persistence
- Cross-repository provenance verification
- Partial collection verification

#### Long-Term Research

- Structural capital accounting
- Reasoning dividend analysis
- Knowledge circulation metrics
- Evidence trust frameworks
- Privacy-preserving attribution
- Cross-protocol accounting interoperability

These are research directions,
not committed implementation schedules.

---

### Release Philosophy

RCV Ledger v0.1.0 establishes the first
self-validating foundation for intellectual
circulation accounting.

```text
Question
    |
    v
Reasoning
    |
    v
Structure
    |
    v
Execution / Reuse
    |
    v
Value
    |
    v
Circulation Return
    |
    v
Next Question
```

The objective is not to own intelligence,
centralize intellectual activities,
or execute economic transactions.

The objective is to preserve lineage,
observe intellectual circulation,
and validate accounting consistency.

> Trace intelligence.
> Preserve lineage.
> Enable circulation.

---

[0.1.0]: ../../releases/tag/v0.1.0
