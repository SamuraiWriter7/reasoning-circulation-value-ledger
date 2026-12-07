# Reasoning-Circulation-Value Ledger Specification

## RCV Ledger v0.1

| Property | Value |
|---|---|
| Specification | Reasoning-Circulation-Value Ledger |
| Abbreviation | RCV Ledger |
| Specification Version | 0.1 |
| Target Release | v0.1.0 |
| Status | Experimental Draft |
| Architecture | Event-driven / Reference-based |
| Model Dependency | None |
| Serialization | JSON |
| Schema Standard | JSON Schema Draft 2020-12 |

---

## 1. Abstract

Reasoning-Circulation-Value Ledger (RCV Ledger)
defines a model-independent event protocol for
recording and auditing intellectual circulation
across human-AI ecosystems.

The protocol connects:

- Question origins
- Reasoning resource consumption
- Structural asset formation
- Structural lineage
- Contribution attribution
- Execution activities
- Structural asset reuse
- Knowledge value assessment
- Virtual value distribution
- Circulation return

RCV Ledger provides a common reference layer
without replacing the internal functions
of existing protocols.

The primary objective is traceability,
not centralized control.

RCV Ledger v0.1 defines structural validation
and semantic consistency requirements.

It does not establish the factual authenticity
of external records or execute financial settlements.

---

## 2. Specification Terminology

The following terms express normative requirements
within this specification.

| Term | Meaning |
|---|---|
| MUST | Mandatory requirement |
| MUST NOT | Mandatory prohibition |
| SHOULD | Recommended requirement |
| SHOULD NOT | Recommended prohibition |
| MAY | Optional capability |

A conforming implementation MUST satisfy
all applicable mandatory requirements.

---

## 3. Design Objectives

RCV Ledger defines the following design objectives.

### 3.1 Model Independence

The protocol MUST NOT depend on a particular
AI model, vendor, inference engine,
or reasoning architecture.

### 3.2 Protocol Independence

External protocols MUST retain responsibility
for their own accounting, evaluation,
ownership, and distribution rules.

### 3.3 Traceability

Intellectual activities MUST be representable
as identifiable events connected through
explicit causal references.

### 3.4 Dimensional Separation

Different accounting dimensions MUST remain
semantically distinct.

### 3.5 Minimal Implementation

The v0.1 reference implementation SHOULD
operate without:

- AI APIs
- External databases
- Blockchain infrastructure
- Distributed consensus
- Financial settlement services

### 3.6 Privacy Preservation

The protocol MUST NOT require disclosure
of private conversations or hidden reasoning.

### 3.7 Human Authority

RCV Ledger MUST NOT independently establish
legal ownership, payment obligations,
or authorization to execute external actions.

---

## 4. Fundamental Principles

### P-001: Question Origin

Every circulation MUST contain exactly one
question origin event within a complete
validated event collection.

### P-002: Unit Separation

RP, SP, EP, KV, and CF MUST NOT be treated
as interchangeable accounting dimensions.

### P-003: Structural Lineage

Events MUST support traceable origins
and multiple causal predecessors.

### P-004: Event Integrity

Events MUST have unique identifiers
within the validated collection.

Invalid causal references and cyclic
dependencies MUST be rejected.

### P-005: Evidence-Based Attribution

Verified claims MUST contain evidence references.

### P-006: Value Realization

Potential, assessed, and realized value
MUST be distinguished.

### P-007: Circulation Continuity

A new circulation MAY reference the return
of one or more previous circulations.

The causal event graph MUST remain acyclic.

---

## 5. Architectural Position

RCV Ledger occupies a logical integration layer
above independent protocol components.

```mermaid
flowchart TD

    Q[QuestionTube]
    H[HIC]
    R[RRAP]
    S[SAP]
    D[Structural DNA]
    Z[RZIP]
    O[Royalty OS]
    G[GEAN]

    L[RCV Ledger]

    Q -.-> L
    H -.-> L
    R -.-> L
    S -.-> L
    D -.-> L
    Z -.-> L
    O -.-> L
    G -.-> L

    L --> A[Traceability]
    L --> B[Lineage Validation]
    L --> C[Cross-Protocol Audit]
```

### 5.1 Responsibility Separation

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
| RCV Ledger | Cross-protocol event integration |

These components are conceptual integration targets.

Native interoperability is not established
by this specification alone.

### 5.2 Reference-Based Integration

RCV Ledger SHOULD reference external records
instead of duplicating their internal data models.

An external reference MUST NOT be interpreted
as proof of authenticity or compatibility.

---

## 6. Accounting Dimensions

RCV Ledger defines five accounting dimensions.

| Symbol | Name | Dimension |
|---|---|---|
| RP | Reasoning Parameter | Reasoning resources |
| SP | Structure Point | Structural formation |
| EP | Execution Point | Execution activities |
| KV | Knowledge Value | Knowledge value |
| CF | Circulation Flow | Reuse and circulation |

Let an accounting observation be represented as:

```math
\mathbf{A} = (RP, SP, EP, KV, CF)
```

This representation is a conceptual tuple
of independent accounting dimensions.

It does not imply that the dimensions
share a common numerical scale.

### 6.1 Prohibited Aggregation

The following expression MUST NOT be used
as a universal total value:

```math
V = RP + SP + EP + KV + CF
```

### 6.2 Measurement Identity

A measurement MUST be interpreted in the context
of its unit and declared measurement method.

Two measurements with the same unit
but different methods MUST NOT automatically
be considered comparable.

### 6.3 Unknown Values

An unknown measurement MUST NOT be represented
as zero unless zero is the actual recorded value.

Unknown or unavailable measurements
SHOULD be omitted.

### 6.4 Resource Accounting Separation

The following RP concepts MUST remain distinct:

- Resource consumption
- Resource allocation
- Resource savings

RCV Ledger v0.1 defines a core event
for reasoning consumption.

Allocation and savings MAY be represented
in external RRAP records or informative
analytical extensions.

RCV Ledger MUST NOT redefine the RRAP formula.

---

## 7. Data Model

### 7.1 Event

An event represents an identifiable
intellectual activity or accounting observation.

### 7.2 Circulation

A circulation is a collection of related events
identified by a common circulation identifier.

A circulation MAY be:

- Incomplete
- Successful
- Unsuccessful
- Non-monetary
- Branched
- Merged through causal references

A circulation does not need to produce
a value assessment or royalty event.

### 7.3 Collection

A collection is a finite set of RCV events
provided to a validator.

A complete collection MUST contain all
parent events referenced by its members.

An isolated event example MAY be validated
without collection-level validation.

### 7.4 External Reference

An external reference identifies a record
maintained outside RCV Ledger.

### 7.5 Evidence Reference

An evidence reference identifies material
supporting a recorded claim.

The existence of an evidence reference
does not establish its reliability.

### 7.6 Structural Asset

A structural asset represents an identifiable
intellectual structure, knowledge artifact,
design, specification, or reusable result.

RCV Ledger references structural assets
without determining their legal ownership.

---

## 8. Identifier Model

### 8.1 Event Identifier

Field:

```text
event_id
```

Requirements:

- MUST be a non-empty string.
- MUST be unique within a validated collection.
- MUST NOT identify more than one event
  within the same collection.

Example:

```text
RCV-E001
```

### 8.2 Circulation Identifier

Field:

```text
circulation_id
```

Requirements:

- MUST be a non-empty string.
- MUST identify the circulation to which
  the event belongs.
- MAY be shared by multiple related events.

Example:

```text
RCV-C001
```

### 8.3 Actor Identifier

Field:

```text
actor_id
```

Requirements:

- MUST be a non-empty string.
- SHOULD identify a responsible human,
  AI agent, organization, or external system.
- MAY be pseudonymous or opaque.

Examples:

```text
human://designer-001
agent://reasoning-agent-001
organization://research-group-001
system://external-ledger-001
```

Actor identifiers do not constitute
authenticated identities.

### 8.4 Structural Asset Identifier

Field:

```text
structure_id
```

Examples:

```text
SAP-ASSET-001
structure://hic-architecture-v1
```

An implementation SHOULD preserve identifiers
assigned by the originating asset protocol.

### 8.5 Identifier Constraints

Unless otherwise specified, identifiers:

- MUST contain at least one non-whitespace character.
- MUST NOT contain leading or trailing whitespace.
- MUST be compared as case-sensitive strings.

UUIDs and URI-based identifiers MAY be used.

A globally unique identifier format
is not mandatory in v0.1.

---

## 9. Event Types

RCV Ledger v0.1 defines nine event types.

| Event Type | Primary Responsibility |
|---|---|
| question_origin | Question registration |
| reasoning_consumption | Reasoning resource accounting |
| structure_creation | Structural asset registration |
| attribution | Lineage and contribution recording |
| execution | Execution activity recording |
| structure_reuse | Structural asset reuse |
| value_assessment | Knowledge value assessment |
| virtual_royalty | Virtual value distribution |
| circulation_return | Return to subsequent activities |

Unknown event types MUST be rejected
by a v0.1 conforming validator.

---

## 10. Common Event Envelope

Every event MUST conform to the common
event envelope.

### 10.1 Required Fields

| Field | Type | Description |
|---|---|---|
| spec_version | string | Specification version |
| event_id | string | Unique event identifier |
| circulation_id | string | Circulation identifier |
| event_type | string | Event classification |
| timestamp | string | Event occurrence timestamp |
| actor_id | string | Responsible actor |
| parent_event_ids | array | Causal predecessor identifiers |
| measurements | array | Accounting measurements |
| visibility | string | Declared visibility |

### 10.2 Optional Fields

| Field | Type | Description |
|---|---|---|
| source | object | External record reference |
| payload | object | Event-specific information |
| evidence_refs | array | Supporting evidence |
| description | string | Human-readable description |

Event-specific requirements MAY make
an otherwise optional field mandatory.

Unknown top-level fields MUST be rejected.

### 10.3 Common Example

```json
{
  "spec_version": "0.1",
  "event_id": "RCV-E002",
  "circulation_id": "RCV-C001",
  "event_type": "reasoning_consumption",
  "timestamp": "2026-12-02T08:00:00Z",
  "actor_id": "agent://reasoning-agent-001",
  "parent_event_ids": [
    "RCV-E001"
  ],
  "source": {
    "protocol": "RRAP",
    "version": "0.1",
    "record_id": "RRAP-R001"
  },
  "measurements": [
    {
      "unit": "RP",
      "amount": 500,
      "method_id": "example-rp-method-v1",
      "status": "estimated"
    }
  ],
  "visibility": "public"
}
```

---

## 11. Timestamp Requirements

The `timestamp` field MUST contain
an RFC 3339 date-time value.

Examples:

```text
2026-12-02T08:00:00Z
2026-12-02T17:00:00+09:00
```

A timezone offset MUST be present.

Parent event timestamps MUST NOT occur
after their child event timestamps.

Equivalent timestamps are permitted.

Timestamp comparisons MUST account
for timezone offsets.

Timestamps alone MUST NOT establish
the authenticity or causal validity of an event.

Explicit parent references remain mandatory
where required.

---

## 12. External Source Reference

The optional `source` object identifies
an originating protocol record.

### 12.1 Required Source Fields

| Field | Type |
|---|---|
| protocol | string |
| version | string |
| record_id | string |

### 12.2 Example

```json
{
  "protocol": "RRAP",
  "version": "0.1",
  "record_id": "RRAP-R001"
}
```

### 12.3 Source Rules

The source object:

- MUST contain all three required fields.
- MUST NOT contain unknown fields.
- SHOULD identify the original record
  without duplicating its entire contents.

External records MAY be unavailable
during local validation.

The reference validator is not required
to retrieve external records.

A source reference MUST NOT be treated
as verified evidence by default.

---

## 13. Measurement Object

### 13.1 Required Fields

| Field | Type | Description |
|---|---|---|
| unit | string | Accounting dimension |
| amount | number | Recorded amount |
| method_id | string | Measurement methodology |
| status | string | Measurement status |

### 13.2 Optional Fields

| Field | Type | Description |
|---|---|---|
| evidence_refs | array | Supporting evidence |

Unknown measurement fields MUST be rejected.

### 13.3 Example

```json
{
  "unit": "RP",
  "amount": 500,
  "method_id": "example-rp-method-v1",
  "status": "estimated"
}
```

### 13.4 Amount Constraints

The amount:

- MUST be a finite JSON number.
- MUST be greater than or equal to zero.
- MUST NOT be a Boolean.
- MUST NOT be null.
- MUST NOT be NaN or infinity.

Negative adjustment values are outside
the v0.1 measurement model.

### 13.5 Measurement Status

| Status | Description |
|---|---|
| estimated | Estimated observation |
| measured | Reported measurement |
| verified | Evidence-supported verification claim |

A verified measurement MUST contain
at least one evidence reference within
its own measurement object.

Event-level evidence alone does not satisfy
this measurement-specific requirement.

### 13.6 Measurement Duplication

Within one event, the combination of:

```text
unit + method_id
```

MUST be unique.

A producer requiring multiple observations
under the same method SHOULD record
separate events.

### 13.7 Method Identity

A measurement method identifier SHOULD include
a stable version or refer to a versioned definition.

RCV Ledger v0.1 does not maintain
a universal measurement method registry.

---

## 14. Event-Dimension Compatibility

Each event type permits only specified
accounting dimensions.

| Event Type | Allowed Units | Minimum Measurements |
|---|---|---:|
| question_origin | None | 0 |
| reasoning_consumption | RP | 1 |
| structure_creation | SP | 0 |
| attribution | None | 0 |
| execution | EP | 0 |
| structure_reuse | CF | 0 |
| value_assessment | KV | 1 |
| virtual_royalty | KV | 1 |
| circulation_return | CF | 0 |

For event types with no allowed units,
the `measurements` array MUST be empty.

For all other event types,
every measurement MUST use an allowed unit.

Optional measurements support traceability
when numerical evaluation is unavailable.

An event MUST NOT invent a numerical value
merely to satisfy an accounting requirement.

If a reasoning activity cannot provide
an RP measurement, it MUST NOT be represented
as a conforming reasoning consumption event
until a measurement is available.

It MAY be documented outside the core event model.

---

## 15. Event-Specific Payload

The `payload` object contains event-specific
information.

Each event type defines its own allowed
payload fields.

Unknown payload fields MUST be rejected.

This restriction prevents arbitrary execution
or settlement instructions from being embedded
in the event-specific data model.

RCV Ledger remains a descriptive protocol.

No payload field grants authority
to execute an external action.

---

## 16. Question Origin Event

Event type:

```text
question_origin
```

### 16.1 Purpose

Registers the origin of an intellectual circulation.

### 16.2 Payload Fields

| Field | Type | Required |
|---|---|---|
| question_id | string | Yes |
| question_text | string | No |
| question_ref | string | No |

The payload MUST contain `question_id`.

The question text MAY be omitted
for privacy or confidentiality.

The question identifier alone is sufficient
for structural registration.

### 16.3 Parent Rules

A question origin event:

- MAY have no parents.
- MAY reference circulation return events.
- MUST NOT reference a parent belonging
  to the same circulation.
- MUST NOT reference a non-return event
  as a direct parent.

### 16.4 Example Payload

```json
{
  "question_id": "Q-001",
  "question_text": "How can intelligence circulation be audited?"
}
```

### 16.5 Accounting Rule

The measurements array MUST be empty.

---

## 17. Reasoning Consumption Event

Event type:

```text
reasoning_consumption
```

### 17.1 Purpose

Records reasoning resource consumption
associated with an intellectual activity.

### 17.2 Payload Fields

| Field | Type | Required |
|---|---|---|
| reasoning_id | string | No |

The payload MAY be omitted.

### 17.3 Source

A source reference to RRAP or another
declared resource accounting protocol
SHOULD be included when available.

### 17.4 Accounting Rule

At least one RP measurement MUST be present.

Other accounting dimensions MUST be rejected.

### 17.5 Parent Rule

At least one causal parent MUST be present.

### 17.6 Example Measurement

```json
{
  "unit": "RP",
  "amount": 500,
  "method_id": "example-rp-method-v1",
  "status": "estimated"
}
```

---

## 18. Structure Creation Event

Event type:

```text
structure_creation
```

### 18.1 Purpose

Registers the formation of a structural asset.

### 18.2 Payload Fields

| Field | Type | Required |
|---|---|---|
| structure_id | string | Yes |
| structure_name | string | No |
| parent_structure_ids | array | No |

### 18.3 Example Payload

```json
{
  "structure_id": "SAP-ASSET-001",
  "structure_name": "HIC Architecture",
  "parent_structure_ids": [
    "SAP-ASSET-100",
    "SAP-ASSET-101"
  ]
}
```

### 18.4 Structural Lineage Rules

The parent structure identifier array:

- MUST NOT contain duplicate identifiers.
- MUST NOT contain the structure's own identifier.
- MAY contain identifiers maintained
  outside RCV Ledger.

External parent structures do not need
to be resolved by the v0.1 validator.

The acyclicity of external structural asset graphs
is outside local validation scope.

### 18.5 Accounting Rule

SP measurements MAY be included.

Other accounting dimensions MUST be rejected.

### 18.6 Parent Rule

At least one causal parent event MUST be present.

---

## 19. Attribution Event

Event type:

```text
attribution
```

### 19.1 Purpose

Records a claim of structural dependency
or intellectual contribution.

### 19.2 Payload Fields

| Field | Type | Required |
|---|---|---|
| structure_id | string | Yes |
| contributor_id | string | Yes |
| attribution_type | string | Yes |
| attribution_status | string | Yes |
| contribution_ratio | number | No |
| related_structure_ids | array | No |

### 19.3 Attribution Types

Allowed values:

```text
structural_dependency
intellectual_contribution
```

### 19.4 Attribution Status

Allowed values:

```text
estimated
agreed
verified
```

### 19.5 Contribution Ratio

If present, `contribution_ratio` MUST be
a finite number in the closed interval:

```math
0 \leq r \leq 1
```

For example:

```text
0.40 = 40 percent
```

A contribution ratio MAY be omitted
when no defensible evaluation is available.

For `structural_dependency` attribution,
the contribution ratio MUST be omitted.

### 19.6 Evidence Rule

A verified attribution MUST contain
at least one event-level evidence reference.

An agreed attribution does not necessarily
represent independently verified attribution.

### 19.7 Related Structures

For `structural_dependency`,
`related_structure_ids` MUST contain
at least one identifier.

The array MUST NOT contain duplicate identifiers
or the target structure's own identifier.

External structures MAY remain unresolved.

### 19.8 Example Payload

```json
{
  "structure_id": "SAP-ASSET-001",
  "contributor_id": "human://designer-001",
  "attribution_type": "intellectual_contribution",
  "attribution_status": "estimated",
  "contribution_ratio": 0.4
}
```

### 19.9 Accounting Rule

The measurements array MUST be empty.

Contribution ratios are not accounting units.

### 19.10 Parent Rule

At least one causal parent MUST be present.

### 19.11 Legal Boundary

Attribution events MUST NOT be interpreted
as automatic determinations of:

- Copyright ownership
- Legal authorship
- Contractual entitlement
- Royalty payment obligations

Contribution ratios and contractual
distribution ratios MUST remain separate.

---

## 20. Execution Event

Event type:

```text
execution
```

### 20.1 Purpose

Records the application of a structural asset
or intellectual result to an execution activity.

### 20.2 Payload Fields

| Field | Type | Required |
|---|---|---|
| execution_id | string | Yes |
| structure_id | string | Yes |
| execution_status | string | Yes |

### 20.3 Execution Status

Allowed values:

```text
completed
failed
partial
aborted
```

### 20.4 Example Payload

```json
{
  "execution_id": "EXEC-001",
  "structure_id": "SAP-ASSET-001",
  "execution_status": "completed"
}
```

### 20.5 Accounting Rule

EP measurements MAY be included.

A completed execution does not automatically
establish realized knowledge value.

### 20.6 Parent Rule

At least one causal parent MUST be present.

---

## 21. Structure Reuse Event

Event type:

```text
structure_reuse
```

### 21.1 Purpose

Records the reuse of an existing structural asset.

### 21.2 Payload Fields

| Field | Type | Required |
|---|---|---|
| reuse_id | string | Yes |
| structure_id | string | Yes |
| reuse_purpose | string | No |

### 21.3 Example Payload

```json
{
  "reuse_id": "REUSE-001",
  "structure_id": "SAP-ASSET-001",
  "reuse_purpose": "Architecture specification"
}
```

### 21.4 Reuse Identity

The `reuse_id` MUST uniquely identify
a reuse occurrence within a validated collection.

Duplicate reuse identifiers MUST be rejected.

Reuse counts SHOULD be derived from
unique reuse events.

### 21.5 Accounting Rule

CF measurements MAY be included.

A reuse event MUST NOT automatically
establish:

- Positive resource savings
- Successful execution
- Monetary value
- Legal entitlement

### 21.6 Parent Rule

At least one causal parent MUST be present.

---

## 22. Value Assessment Event

Event type:

```text
value_assessment
```

### 22.1 Purpose

Records a declared assessment of knowledge
or structural value.

### 22.2 Payload Fields

| Field | Type | Required |
|---|---|---|
| assessment_id | string | Yes |
| structure_id | string | Yes |
| value_state | string | Yes |

### 22.3 Value States

Allowed values:

```text
potential
assessed
realized
```

### 22.4 State Definitions

Potential:

A hypothetical or expected value.

Assessed:

A value evaluated under a declared methodology.

Realized:

A value associated with an actual
and evidenced outcome.

### 22.5 Example Payload

```json
{
  "assessment_id": "VALUE-001",
  "structure_id": "SAP-ASSET-001",
  "value_state": "assessed"
}
```

### 22.6 Accounting Rule

At least one KV measurement MUST be present.

### 22.7 Realized Value Requirements

If `value_state` is `realized`:

1. At least one event-level evidence reference
   MUST be present.

2. At least one execution or structure reuse
   event for the same structural asset
   MUST exist in its causal ancestry.

3. The supporting execution event, if used,
   MUST have `execution_status` equal to
   `completed` or `partial`.

4. All KV measurements MUST have status
   `measured` or `verified`.

These requirements establish structural
consistency only.

They do not independently prove that
the recorded value was actually realized.

### 22.8 Parent Rule

At least one causal parent MUST be present.

---

## 23. Virtual Royalty Event

Event type:

```text
virtual_royalty
```

### 23.1 Purpose

Records a hypothetical or internal
non-monetary value allocation.

### 23.2 Payload Fields

| Field | Type | Required |
|---|---|---|
| distribution_id | string | Yes |
| structure_id | string | Yes |
| settlement_mode | string | Yes |
| assessment_event_id | string | Yes |
| distribution_method_id | string | Yes |
| allocations | array | Yes |

### 23.3 Settlement Mode

The only permitted settlement mode is:

```text
virtual
```

Any other settlement mode MUST be rejected.

### 23.4 Allocation Object

Each allocation MUST contain:

| Field | Type |
|---|---|
| recipient_id | string |
| ratio | number |

Unknown allocation fields MUST be rejected.

Example:

```json
{
  "recipient_id": "human://designer-001",
  "ratio": 0.6
}
```

### 23.5 Ratio Constraints

For each allocation ratio:

```math
0 \leq r_i \leq 1
```

The total allocation ratio MUST equal one,
subject to the following numerical tolerance:

```math
\left|\sum_{i=1}^{n} r_i - 1\right|
\leq 10^{-9}
```

At least one allocation MUST be present.

Duplicate recipient identifiers
within one distribution MUST be rejected.

### 23.6 Assessment Reference

The `assessment_event_id` MUST:

- Resolve to an existing event.
- Identify a `value_assessment` event.
- Appear in the direct parent event identifiers.
- Belong to the same circulation.
- Reference the same structural asset.

The referenced assessment MAY be potential,
assessed, or realized.

A virtual distribution does not convert
potential value into realized value.

### 23.7 Accounting Rule

Exactly one KV measurement MUST be present
in a virtual royalty event.

Its `method_id` MUST match one KV measurement
in the referenced value assessment.

The distributed KV amount MUST NOT exceed
the referenced assessment amount.

Across all virtual royalty events referencing
the same assessment event and measurement method,
the cumulative distributed amount MUST NOT exceed
the corresponding assessed amount.

A numerical tolerance of 10^-9 MAY be used
for these amount comparisons.

### 23.8 Example Payload

```json
{
  "distribution_id": "DIST-001",
  "structure_id": "SAP-ASSET-001",
  "settlement_mode": "virtual",
  "assessment_event_id": "RCV-E007",
  "distribution_method_id": "example-distribution-v1",
  "allocations": [
    {
      "recipient_id": "human://designer-001",
      "ratio": 0.6
    },
    {
      "recipient_id": "agent://assistant-001",
      "ratio": 0.4
    }
  ]
}
```

An AI agent recipient identifier represents
an accounting participant in a simulation.

It does not establish legal personhood
or entitlement to receive money.

### 23.9 Settlement Prohibitions

RCV Ledger v0.1 MUST NOT support:

- Actual monetary settlement
- Cryptocurrency transactions
- Transferable token issuance
- Payment destination instructions
- Automatic royalty payments
- Financial account transfers

### 23.10 Distribution Identity

Distribution identifiers MUST be unique
within a validated collection.

---

## 24. Circulation Return Event

Event type:

```text
circulation_return
```

### 24.1 Purpose

Records intellectual resources or outcomes
made available for subsequent activities.

### 24.2 Payload Fields

| Field | Type | Required |
|---|---|---|
| return_id | string | Yes |
| return_type | string | Yes |
| structure_id | string | No |

### 24.3 Return Types

Allowed values:

```text
knowledge_return
resource_return
structural_return
virtual_value_return
```

### 24.4 Example Payload

```json
{
  "return_id": "RETURN-001",
  "return_type": "knowledge_return",
  "structure_id": "SAP-ASSET-001"
}
```

### 24.5 Accounting Rule

CF measurements MAY be included.

CF MUST NOT be interpreted as a universal
conversion of RP, SP, EP, or KV.

### 24.6 Parent Rule

At least one causal parent MUST be present.

A `virtual_value_return` event MUST have
at least one virtual royalty event
in its causal ancestry.

If a structure identifier is specified,
the supporting virtual royalty event
MUST reference the same structure.

### 24.7 Subsequent Circulation

A later question origin event MAY reference
this event as a causal predecessor.

A future question event does not need
to exist when the return event is recorded.

Forward references to nonexistent events
are not required for circulation continuity.

---

## 25. Event Lineage

RCV Ledger represents causal event relationships
as a directed acyclic graph.

Let:

```math
G = (V,E)
```

Where:

- V represents the set of events.
- E represents the set of causal relationships.

A directed edge from event A to event B
exists when B references A as a parent.

```math
(A,B) \in E
```

### 25.1 Parent Reference Rules

Each parent reference MUST:

- Resolve within a complete validated collection.
- Identify an event other than the child itself.
- Appear no more than once in the parent array.
- Satisfy applicable event-specific constraints.

### 25.2 Multiple Parents

An event MAY reference multiple causal parents.

```json
{
  "parent_event_ids": [
    "RCV-E003",
    "RCV-E004"
  ]
}
```

### 25.3 Cycle Prohibition

No event may be reachable from itself
through one or more causal edges.

```math
\forall v \in V,\quad v \not\leadsto v
```

Here, reachability denotes a path
containing at least one edge.

### 25.4 Invalid Cycle Example

```text
E001 -> E002
E002 -> E003
E003 -> E001
```

This collection MUST be rejected.

### 25.5 Valid Recurrence

```text
Q001 -> R001 -> S001 -> RETURN001
                           |
                           v
Q002 -> R002 -> S002 -> RETURN002
```

The second question has a new event identifier
and circulation identifier.

Intellectual recurrence is permitted.

Causal graph cycles are prohibited.

---

## 26. Circulation Membership

### 26.1 Origin Uniqueness

Each circulation in a complete collection
MUST contain exactly one question origin event.

### 26.2 Origin Reachability

Every non-origin event MUST have a causal
path from the question origin event
of its own circulation.

This path MUST consist of events belonging
to that circulation.

### 26.3 Cross-Circulation References

Cross-circulation direct parent references
are permitted only when:

- The child is a `question_origin` event.
- The parent is a `circulation_return` event.
- The parent belongs to another circulation.

All other direct parent references MUST remain
within the same circulation.

### 26.4 External Structural Dependencies

An event MAY reference assets originating
in other circulations through structural identifiers
or external source references.

These references are distinct from
causal parent event references.

### 26.5 Partial Intellectual Activity

A circulation does not need to contain
all nine event types.

A question-only circulation is valid.

A circulation without execution, assessment,
distribution, or return events is also valid.

---

## 27. Evidence Model

### 27.1 Evidence References

Field:

```text
evidence_refs
```

An evidence reference array contains
non-empty strings identifying supporting material.

Examples:

```json
[
  "evidence://experiment-001",
  "report://resource-measurement-001"
]
```

Duplicate evidence references within
one array MUST be rejected.

### 27.2 Mandatory Evidence

Evidence is mandatory for:

- Verified measurements
- Verified attribution claims
- Realized value assessment events

### 27.3 Evidence Scope

Measurement evidence MUST be recorded
inside the measurement object.

Attribution and value realization evidence
MUST be recorded at event level.

### 27.4 Verification Boundary

The v0.1 validator checks:

- Presence
- Data type
- Non-empty identifiers
- Required evidence relationships

It does not establish:

- Authenticity
- Independence
- Factual correctness
- Legal validity
- Cryptographic integrity

A verification status is a recorded claim,
not a guarantee issued by RCV Ledger.

---

## 28. Visibility Model

The `visibility` field MUST contain
one of the following values.

| Value | Meaning |
|---|---|
| public | Intended for public disclosure |
| restricted | Intended for authorized recipients |
| private | Not intended for general disclosure |

### 28.1 Visibility Boundary

Visibility metadata does not enforce
access permissions.

Implementations MUST apply authorization
outside the event schema.

### 28.2 Privacy Requirements

Implementations SHOULD:

- Minimize personal information.
- Use opaque identifiers where appropriate.
- Avoid storing authentication credentials.
- Protect confidential evidence.
- Avoid exposing private question text.
- Avoid collecting unnecessary reasoning details.

### 28.3 Public Projection

A public export MAY omit restricted
or private information.

Such an export MUST NOT be represented
as a complete validated collection if required
parent events are missing.

Public redaction and partial graph
verification are future extension topics.

---

## 29. Integrity Model

RCV Ledger v0.1 distinguishes three forms
of integrity.

### 29.1 Structural Integrity

Correct event shape, field types,
enumerations, and permitted values.

### 29.2 Semantic Integrity

Correct relationships between events,
accounting dimensions, evidence claims,
and circulation boundaries.

### 29.3 Cryptographic Integrity

Protection against unauthorized
historical modification.

Cryptographic integrity is outside
the mandatory v0.1 implementation.

RCV Ledger v0.1 MUST NOT claim
cryptographic tamper resistance.

### 29.4 Historical Record Policy

Accepted historical records SHOULD NOT
be silently overwritten.

Future correction mechanisms SHOULD preserve
references to the original records.

Persistent append-only enforcement
and correction event semantics are
reserved for future versions.

---

## 30. Collection Identity and Duplication

A complete validated collection MUST NOT contain:

- Duplicate event identifiers
- Duplicate reuse identifiers
- Duplicate distribution identifiers

Event identifier uniqueness is scoped
to the entire validated collection.

The protocol does not guarantee
global uniqueness across unrelated deployments.

Repeated external source references
MAY be valid because multiple events
can describe different aspects of one record.

Consumers MUST NOT assume that event ID
uniqueness alone prevents semantic duplication
or fraudulent accounting.

---

## 31. Serialization Format

### 31.1 Event Serialization

Events MUST be serialized as JSON objects.

The reference validator MUST reject:

- Duplicate JSON object keys
- Non-standard numeric values
- Malformed JSON documents

### 31.2 Collection Serialization

A complete event collection MUST be
serialized as a JSON array.

Example:

```json
[
  {
    "spec_version": "0.1",
    "event_id": "RCV-E001",
    "circulation_id": "RCV-C001",
    "event_type": "question_origin",
    "timestamp": "2026-12-02T07:59:00Z",
    "actor_id": "human://designer-001",
    "parent_event_ids": [],
    "measurements": [],
    "payload": {
      "question_id": "Q-001"
    },
    "visibility": "public"
  },
  {
    "spec_version": "0.1",
    "event_id": "RCV-E002",
    "circulation_id": "RCV-C001",
    "event_type": "reasoning_consumption",
    "timestamp": "2026-12-02T08:00:00Z",
    "actor_id": "agent://reasoning-agent-001",
    "parent_event_ids": [
      "RCV-E001"
    ],
    "measurements": [
      {
        "unit": "RP",
        "amount": 500,
        "method_id": "example-rp-method-v1",
        "status": "estimated"
      }
    ],
    "visibility": "public"
  }
]
```

### 31.3 Collection Constraints

A complete collection MUST contain
at least one event.

Array ordering is not authoritative.

A validator MUST use identifiers and
parent references to reconstruct lineage.

---

## 32. Validation Architecture

RCV Ledger defines two validation levels.

### 32.1 Event-Level Validation

Event-level validation checks an individual
event without resolving external parent events.

It MUST check:

- Required fields
- Field types
- Event type
- Accounting dimensions
- Numeric constraints
- Event-specific payloads
- Local evidence requirements
- Local identifier duplication
- Settlement mode

An isolated event MAY pass event-level
validation while remaining insufficient
for complete collection validation.

### 32.2 Collection-Level Validation

Collection-level validation MUST additionally check:

- Unique event identifiers
- Parent reference resolution
- Causal graph acyclicity
- Timestamp consistency
- Circulation origin uniqueness
- Origin reachability
- Cross-circulation restrictions
- Realized value ancestry
- Reuse identifier uniqueness
- Distribution identifier uniqueness
- Referenced assessment consistency
- Distribution amount limits
- Virtual return ancestry

### 32.3 Validation Architecture

```mermaid
flowchart TD

    J[JSON Document]
    P[Strict JSON Parsing]
    S[Schema Validation]
    E[Event Semantic Validation]
    M{Validation Mode}
    C[Collection Validation]
    G[DAG and Lineage Validation]
    A[Accounting Constraints]
    V[PASS]
    F[REJECT]

    J --> P
    P --> S
    S --> E
    E --> M

    M -->|Event| V
    M -->|Collection| C

    C --> G
    G --> A
    A --> V

    P -.->|Invalid| F
    S -.->|Invalid| F
    E -.->|Invalid| F
    C -.->|Invalid| F
    G -.->|Invalid| F
    A -.->|Invalid| F
```

---

## 33. Validation Error Categories

A reference implementation SHOULD provide
machine-readable validation error identifiers.

| Code | Description |
|---|---|
| RCV-001 | Invalid JSON serialization |
| RCV-002 | Schema violation |
| RCV-003 | Unsupported specification version |
| RCV-004 | Unknown event type |
| RCV-005 | Duplicate event identifier |
| RCV-006 | Unresolved parent reference |
| RCV-007 | Self-reference |
| RCV-008 | Cyclic causal dependency |
| RCV-009 | Invalid accounting dimension |
| RCV-010 | Invalid measurement amount |
| RCV-011 | Missing required evidence |
| RCV-012 | Invalid contribution ratio |
| RCV-013 | Forbidden settlement mode |
| RCV-014 | Invalid distribution ratio |
| RCV-015 | Invalid circulation origin |
| RCV-016 | Invalid cross-circulation reference |
| RCV-017 | Invalid timestamp relationship |
| RCV-018 | Invalid realized value ancestry |
| RCV-019 | Duplicate reuse identifier |
| RCV-020 | Duplicate distribution identifier |
| RCV-021 | Invalid assessment reference |
| RCV-022 | Excess virtual distribution |
| RCV-023 | Invalid event payload |
| RCV-024 | Duplicate measurement identity |
| RCV-025 | Invalid origin reachability |
| RCV-026 | Invalid return ancestry |

Error categories are diagnostic identifiers.

A validator MAY report more than one error
for an invalid event or collection.

A schema-level error MAY be reported
before a more specific semantic error.

Exact error reporting order is not normative.

---

## 34. Reference Validation Requirements

The reference implementation SHOULD use:

```text
Python 3.11+
jsonschema
JSON Schema Draft 2020-12
```

The validator MUST support:

1. Schema definition validation.
2. Individual event validation.
3. Complete collection validation.
4. Expected-invalid test fixtures.

The validator MUST NOT depend on
a running AI model.

### 34.1 Normal Validation

A valid event or collection
MUST receive a successful validation result.

An invalid event or collection
MUST receive a rejection result.

### 34.2 Expected-Invalid Fixtures

An expected-invalid test succeeds
when the validator rejects the fixture
for an intended validation category.

Rejection of a negative test fixture
is not a CI failure.

### 34.3 Process Exit Status

The reference test runner MUST return:

```text
0 = All expected validation outcomes satisfied
1 = One or more expected outcomes not satisfied
```

Unexpected operational errors
MUST also produce a non-zero exit status.

---

## 35. Reference Test Matrix

| ID | Test | Expected |
|---|---|---|
| T-001 | Valid question event | PASS |
| T-002 | Valid reasoning event | PASS |
| T-003 | Valid structure event | PASS |
| T-004 | Valid attribution event | PASS |
| T-005 | Valid execution event | PASS |
| T-006 | Valid reuse event | PASS |
| T-007 | Valid assessment event | PASS |
| T-008 | Valid virtual royalty event | PASS |
| T-009 | Valid complete circulation | PASS |
| T-010 | Multiple causal parents | PASS |
| T-011 | Valid cross-circulation return | PASS |
| T-012 | Question-only circulation | PASS |
| T-013 | Duplicate event identifier | REJECT |
| T-014 | Missing parent event | REJECT |
| T-015 | Self-referencing event | REJECT |
| T-016 | Cyclic causal graph | REJECT |
| T-017 | Invalid accounting dimension | REJECT |
| T-018 | Negative measurement amount | REJECT |
| T-019 | Verified measurement without evidence | REJECT |
| T-020 | Verified attribution without evidence | REJECT |
| T-021 | Invalid contribution ratio | REJECT |
| T-022 | Actual settlement mode | REJECT |
| T-023 | Invalid allocation total | REJECT |
| T-024 | Duplicate allocation recipient | REJECT |
| T-025 | Missing question origin | REJECT |
| T-026 | Multiple origins in one circulation | REJECT |
| T-027 | Invalid cross-circulation reference | REJECT |
| T-028 | Parent timestamp after child | REJECT |
| T-029 | Realized value without evidence | REJECT |
| T-030 | Realized value without supporting activity | REJECT |
| T-031 | Duplicate reuse identifier | REJECT |
| T-032 | Duplicate distribution identifier | REJECT |
| T-033 | Invalid assessment event reference | REJECT |
| T-034 | Excess cumulative virtual distribution | REJECT |
| T-035 | Duplicate measurement identity | REJECT |
| T-036 | Unknown payload field | REJECT |
| T-037 | Duplicate JSON object key | REJECT |
| T-038 | Non-finite JSON number | REJECT |
| T-039 | Invalid virtual return ancestry | REJECT |
| T-040 | Unsupported specification version | REJECT |

Additional tests MAY be derived programmatically
from valid example events and collections.

A separate JSON fixture is not required
for every test case.

---

## 36. Full Circulation Reference Model

The following event sequence illustrates
a complete intellectual circulation.

| Event | Type | Circulation |
|---|---|---|
| E001 | question_origin | C001 |
| E002 | reasoning_consumption | C001 |
| E003 | structure_creation | C001 |
| E004 | attribution | C001 |
| E005 | execution | C001 |
| E006 | structure_reuse | C001 |
| E007 | value_assessment | C001 |
| E008 | virtual_royalty | C001 |
| E009 | circulation_return | C001 |
| E010 | question_origin | C002 |

### 36.1 Reference Graph

```mermaid
flowchart TD

    Q[Question E001]
    R[Reasoning E002]
    S[Structure E003]
    A[Attribution E004]
    X[Execution E005]
    U[Reuse E006]
    V[Value E007]
    P[Virtual Royalty E008]
    C[Return E009]
    N[Next Question E010]

    Q --> R
    R --> S
    S --> A
    S --> X
    S --> U

    A --> V
    X --> V
    U --> V

    V --> P
    P --> C
    C --> N
```

### 36.2 Illustrative Measurements

```text
Reasoning consumption: 500 RP
Structural formation:   10 SP
Execution activity:      1 EP
Structure reuse:         1 CF
Value assessment:      100 KV
Virtual distribution:  100 KV
Circulation return:      1 CF
```

All amounts are hypothetical observations
under declared measurement methods.

They MUST NOT be added into
a single universal accounting total.

The assessment and distribution amounts
represent related accounting records,
not two independent instances of created value.

---

## 37. Structural Capital Analysis

This section is informative.

It is not required for v0.1 conformance.

### 37.1 Reasoning Dividend

Reusable structural assets may reduce
future reasoning resource consumption.

For a reuse occurrence i:

```math
S_i = B_i - U_i - W_i
```

Where:

- B_i is the estimated baseline reasoning cost.
- U_i is the observed reuse-related reasoning cost.
- W_i is additional verification cost.

U_i and W_i MUST be non-overlapping
cost components for this analytical model.

All terms must use comparable
RP measurement methods.

### 37.2 Cumulative Resource Savings

```math
S_{\mathrm{total}} =
\sum_{i=1}^{N} S_i
```

### 37.3 Net Resource Return

```math
R_{\mathrm{net}} =
\sum_{i=1}^{N} S_i - C - M
```

Where:

- C is the initial structural design cost.
- M is additional fixed maintenance cost.

### 37.4 Resource Recovery Rate

When C + M is greater than zero:

```math
ROI_{\mathrm{resource}} =
\frac{R_{\mathrm{net}}}{C+M}
\times 100
```

### 37.5 Break-Even Reuse Count

For constant positive net savings S:

```math
N_{\mathrm{break-even}} =
\left\lceil\frac{C+M}{S}\right\rceil
```

If S is zero or negative and the initial
and fixed costs are positive, no finite
break-even reuse count exists under this model.

### 37.6 Illustrative Calculation

```text
Initial cost:              10,000 RP
Net savings per reuse:        800 RP
Reuse count:                   50
Fixed maintenance cost:         0 RP

Cumulative savings:        40,000 RP
Net resource return:       30,000 RP
Resource recovery rate:       300%
Break-even reuse count:         13
```

### 37.7 Analytical Limitations

The model assumes:

- Comparable output quality
- Comparable safety requirements
- Comparable accounting methods
- Explicit baseline assumptions
- Non-overlapping cost components
- Inclusion of verification costs

Baseline reasoning cost may be counterfactual
and therefore uncertain.

Negative net savings are possible.

Reuse does not guarantee positive returns.

These analytical values are not core
v0.1 event measurements.

They do not represent monetary profit
or financial investment returns.

---

## 38. Cross-Protocol Audit Boundaries

### 38.1 RRAP Integration

RCV Ledger references reasoning resource
accounting records.

It MUST NOT redefine RP formulas.

### 38.2 SAP Integration

RCV Ledger references structural assets
and associated identifiers.

It MUST NOT redefine asset ownership rules.

### 38.3 Structural DNA Integration

RCV Ledger references structural lineage.

It MUST NOT replace external lineage registries.

### 38.4 Royalty OS Integration

RCV Ledger references value distribution
and attribution records.

It MUST NOT execute royalty payments.

### 38.5 GEAN Integration

RCV Ledger references economic circulation
and structural capital activities.

It MUST NOT implement actual settlement.

### 38.6 RZIP Integration

RCV Ledger MAY reference reusable
reasoning artifacts.

It MUST NOT require internal model reasoning
or hidden chain-of-thought disclosure.

### 38.7 Compatibility Status

All integrations described in this section
are architectural targets.

Protocol-specific field mappings,
adapters, and interoperability tests
are outside mandatory v0.1 conformance.

---

## 39. Security Considerations

RCV Ledger records claims about activities.

A valid record does not prove
that an activity occurred.

Implementations SHOULD consider:

- Identifier spoofing
- False attribution
- Fabricated evidence
- Duplicate accounting across collections
- Unauthorized disclosure
- Invalid external references
- Historical record modification
- Resource exhaustion during validation

### 39.1 Resource Limits

Production implementations SHOULD establish
appropriate limits for:

- Event collection size
- String length
- JSON nesting depth
- Parent reference count
- Evidence reference count
- Validation time and memory

The experimental v0.1 reference validator
is not a hardened production security boundary.

### 39.2 Untrusted Content

Event descriptions, question texts,
and external references MUST be treated
as untrusted data.

They MUST NOT be executed as instructions
by a conforming validator.

### 39.3 Financial Boundary

RCV Ledger v0.1 is not a financial
settlement protocol.

It MUST NOT be used as a substitute for:

- Authorized payment systems
- Financial accounting standards
- Legal ownership determinations
- Contractual enforcement mechanisms

---

## 40. Conformance Classes

### 40.1 Event Producer

A conforming event producer MUST generate
events satisfying applicable event-level rules.

### 40.2 Event Validator

A conforming event validator MUST check
the mandatory local event requirements.

### 40.3 Collection Validator

A conforming collection validator MUST check
both event-level and collection-level requirements.

### 40.4 External Adapter

An external adapter claiming compatibility
with another protocol SHOULD document:

- Source protocol version
- Field mappings
- Measurement semantics
- Identifier mappings
- Information loss
- Unsupported features
- Verification boundaries

No external adapter is required
for v0.1 conformance.

---

## 41. Versioning

The event field:

```json
{
  "spec_version": "0.1"
}
```

identifies the protocol specification version.

The GitHub release version:

```text
v0.1.0
```

identifies the initial repository release.

These version identifiers serve
different purposes.

### 41.1 Unsupported Versions

A v0.1 validator MUST reject events
with unsupported specification versions.

### 41.2 Forward Compatibility

Future versions MAY introduce:

- Additional event types
- New measurement dimensions
- Correction events
- External protocol adapters
- Integrity mechanisms

A v0.1 validator MUST NOT silently accept
unknown event semantics.

---

## 42. Implementation Scope

### 42.1 Included in v0.1

- Common event envelope
- Nine core event types
- Five accounting dimensions
- Event-specific payload constraints
- External record references
- Evidence reference requirements
- Multiple-parent causal lineage
- Circulation origin validation
- Cross-circulation return
- Virtual value distribution
- JSON Schema
- Python reference validation
- GitHub Actions tests

### 42.2 Excluded from v0.1

- Actual financial settlement
- Universal knowledge valuation
- Universal SP and EP formulas
- AI inference execution
- Automatic ownership determination
- Blockchain infrastructure
- Cryptographic signatures
- Distributed consensus
- Persistent append-only enforcement
- Automated external synchronization
- Production database infrastructure

---

## 43. Repository Mapping

```text
reasoning-circulation-value-ledger/
|
|-- README.md
|-- CHANGELOG.md
|
|-- specs/
|   `-- rcv-ledger-v0.1.md
|
|-- schemas/
|   `-- circulation-event.schema.json
|
|-- examples/
|   |-- question-origin.json
|   |-- reasoning-consumption.json
|   |-- structure-creation.json
|   |-- attribution.json
|   |-- execution.json
|   |-- structure-reuse.json
|   |-- value-assessment.json
|   |-- virtual-royalty.json
|   |-- full-circulation.json
|   `-- invalid-circulation.json
|
|-- scripts/
|   `-- validate.py
|
`-- .github/
    `-- workflows/
        `-- validate.yml
```

The eight individual event examples
are event-level validation fixtures.

The circulation return event is demonstrated
within `full-circulation.json`.

The full circulation fixture MUST satisfy
collection-level validation.

The invalid circulation fixture MUST be
rejected for an intended validation error.

Additional negative tests SHOULD be generated
within the reference validator.

---

## 44. Future Extensions

Potential future research includes:

### v0.2 Candidate Scope

- RRAP adapters
- SAP asset resolution
- Structural DNA mappings
- Royalty OS interoperability
- GEAN interoperability
- Event correction semantics
- Resource allocation and savings events

### v0.3 Candidate Scope

- Canonical event serialization
- Content hashing
- Signed event receipts
- Append-only persistence
- Cross-repository provenance verification
- Partial collection verification

### Long-Term Research

- Structural capital evaluation
- Reasoning dividend accounting
- Knowledge circulation measurement
- Privacy-preserving attribution
- Distributed intellectual accounting
- Evidence trust frameworks

These extensions are non-normative
research directions.

---

## 45. Normative References

### JSON

RFC 8259 — The JavaScript Object
Notation (JSON) Data Interchange Format

https://www.rfc-editor.org/rfc/rfc8259

### Date and Time

RFC 3339 — Date and Time on the Internet:
Timestamps

https://www.rfc-editor.org/rfc/rfc3339

### JSON Schema

JSON Schema Draft 2020-12

https://json-schema.org/draft/2020-12

---

## 46. Final Design Statement

RCV Ledger defines a minimal accounting
and audit foundation for the circulation
of intellectual activities.

It does not measure intelligence itself.

It records observable activities,
resource consumption, structural formation,
contributions, value assessments,
and circulation relationships.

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
Return
    |
    v
Next Question
```

The circulation may continue.

The causal lineage remains acyclic.

The accounting dimensions remain separate.

The authority of external systems
and human participants remains preserved.

---

**Reasoning-Circulation-Value Ledger**

**Specification Version 0.1**

**Trace intelligence. Preserve lineage. Enable circulation.**

知能を所有せず、その循環を記録する。

問いから価値へ。

価値から次の問いへ。
