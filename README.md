# Reasoning-Circulation-Value Ledger (RCV Ledger)

**A model-independent ledger protocol for tracing questions,
reasoning resources, structural assets, value attribution,
and knowledge circulation across human-AI ecosystems.**

知能循環価値台帳 — RCV Ledger

Version: v0.1.0 (Draft)
Status: Experimental Specification
Architecture: Model-independent / Event-driven / Reference-based

---

## 1. Overview

Reasoning-Circulation-Value Ledger (RCV Ledger) is an
experimental protocol for recording and auditing the
circulation of intellectual activities across human-AI
ecosystems.

RCV Ledger connects:

- Human questions
- Reasoning resource consumption
- Structural asset creation
- Structural lineage
- Contribution attribution
- Execution activities
- Knowledge reuse
- Value realization
- Value distribution
- Circulation return

Rather than replacing existing protocols, RCV Ledger
provides a common accounting and audit layer that
connects their records.

RCV Ledger does not govern intelligence circulation.

It records and observes it.

### 日本語概要

RCV Ledger（知能循環価値台帳）は、人間とAIによる
知的活動の循環を追跡・記録・監査するための
モデル非依存型プロトコルです。

完成した成果物だけではなく、最初の問いから
推論資源の投入、構造資産の形成、実行、再利用、
価値の発生、還流までを連続的に追跡します。

既存のプロトコルを置き換えるのではなく、
それぞれの記録を接続する上位監査層として
設計されています。

> 知能を所有するのではなく、
> 知能の循環を記録する。

---

## 2. Motivation

Traditional accounting systems primarily record
the circulation of monetary resources.

Human-AI ecosystems introduce additional forms
of resource consumption and value creation:

- Reasoning resources
- Intellectual structures
- Knowledge assets
- Execution activities
- Reusable reasoning artifacts
- Intellectual contributions
- Knowledge circulation

These activities are often recorded independently.

As a result, the relationship between an original
question and its eventual value may become difficult
to reconstruct.

RCV Ledger addresses this problem by establishing
a common event lineage across independent systems.

### Fundamental Questions

- Where did the original question originate?
- What reasoning resources were consumed?
- What structural assets were created?
- Which existing structures contributed?
- How were the resulting assets executed or reused?
- What value was assessed or realized?
- How was value returned to subsequent activities?

---

## 3. Core Philosophy

### Intelligence as Circulation

Intelligence is treated not merely as a capability,
but as a process of circulation.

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

RCV Ledger records the relationships between
these stages.

Intelligence itself does not need to be stored.

Its observable activities, contributions,
resources, and outcomes can be recorded.

### Design Motto

> Do not own intelligence.
> Trace its circulation.

---

## 4. Architecture

```mermaid
flowchart TD

    Q[Human Question]
    H[HIC]
    R[RRAP]
    S[SAP / Structural DNA]
    E[Execution / Reuse]
    V[Value Assessment]
    G[Royalty OS / GEAN]
    N[Next Question]

    L[RCV Ledger]

    Q --> H
    H --> R
    R --> S
    S --> E
    E --> V
    V --> G
    G --> N

    Q -.-> L
    H -.-> L
    R -.-> L
    S -.-> L
    E -.-> L
    V -.-> L
    G -.-> L
    N -.-> L
```

The diagram represents a conceptual circulation
path rather than a mandatory execution sequence.

Individual activities MAY branch, merge,
remain incomplete, or return without monetary value.

RCV Ledger operates as a logical audit layer.

It does not require a centralized controller,
a shared physical database, or a specific AI model.

---

## 5. Protocol Ecosystem

RCV Ledger is intended to connect complementary
protocols and architectural concepts.

| Protocol | Primary Responsibility |
|---|---|
| QuestionTube | Question origin and question lineage |
| HIC | Intelligence circulation |
| RRAP | Reasoning resource accounting |
| SAP | Structural asset identification |
| Structural DNA | Structural lineage |
| RZIP | Reasoning artifact reuse |
| Royalty OS | Value attribution and distribution |
| GEAN | Structural capital and economic circulation |
| RCV Ledger | Cross-protocol tracing and auditing |

RCV Ledger MUST NOT redefine the internal accounting
rules or ownership policies of external protocols.

External records SHOULD be referenced through
stable identifiers and protocol versions.

Native interoperability with these protocols
remains subject to future compatibility testing.

---

## 6. Seven Fundamental Principles

### Principle 1 — Question Origin

Every independently initiated circulation SHOULD
have a traceable question origin.

Question records MAY contain a public description,
an opaque identifier, or an access-controlled reference.

Private questions do not need to be disclosed.

### Principle 2 — Unit Separation

Different accounting dimensions MUST remain separate.

RP, SP, EP, KV, and CF MUST NOT be directly added
or treated as equivalent units.

### Principle 3 — Structural Lineage

Structural assets SHOULD preserve references to
their origins and contributing structures.

Multiple parent structures MUST be supported.

### Principle 4 — Event Integrity

Events MUST have unique identifiers.

Duplicate events, invalid parent references,
and cyclic causal dependencies MUST be rejected
within a validated event collection.

### Principle 5 — Evidence-Based Attribution

Contribution claims SHOULD include evidence.

A claim MUST NOT be classified as verified
without an evidence reference.

Contribution ratios and contractual distribution
ratios MUST remain separate.

### Principle 6 — Value Realization

Potential, assessed, and realized value
MUST be distinguished.

Structural asset creation alone does not establish
realized economic value.

### Principle 7 — Circulation Continuity

Value return, resource savings, and knowledge reuse
SHOULD be traceable to subsequent intellectual activities.

A new circulation MAY reference the return event
of a previous circulation.

---

## 7. Accounting Dimensions

RCV Ledger recognizes five distinct accounting
dimensions.

| Symbol | Name | Accounting Dimension |
|---|---|---|
| RP | Reasoning Parameter | Reasoning resource consumption |
| SP | Structure Point | Structural asset formation and assessment |
| EP | Execution Point | Execution activities |
| KV | Knowledge Value | Knowledge and structural value |
| CF | Circulation Flow | Knowledge reuse and return |

### RP — Reasoning Parameter

Represents reasoning resource accounting
according to a referenced RRAP methodology.

RP consumption, allocation, and savings
are distinct accounting concepts.

RCV Ledger does not define a new RP formula.

### SP — Structure Point

Represents structural formation or assessment
under an explicitly identified evaluation method.

SP is not a universal measurement of structural quality.

### EP — Execution Point

Represents execution activities under a declared
measurement method.

Execution may include:

- Experimentation
- Software execution
- Publication
- Operational adoption
- Human-approved implementation

EP does not automatically establish successful execution
or realized value.

### KV — Knowledge Value

Represents knowledge or structural value
under a declared evaluation method.

KV assessment MUST distinguish:

- Potential value
- Assessed value
- Realized value

KV is not necessarily equivalent to monetary value.

### CF — Circulation Flow

Represents a measurement of reuse, resource return,
or knowledge circulation under a declared method.

CF is not automatically a transferable asset
or a financial instrument.

### Dimensional Independence

```text
RP != SP != EP != KV != CF
```

The notation expresses semantic separation,
not numerical inequality.

The following aggregation is invalid:

```text
Total Value = RP + SP + EP + KV + CF
```

Any future conversion or composite evaluation
requires an explicit methodology, assumptions,
and versioned conversion rules.

---

## 8. Accounting Model

RCV Ledger uses multidimensional event accounting.

A circulation may contain several related accounting
events without requiring their numerical values
to be equal.

```text
Reasoning Resource Consumption
             |
             v
Structural Asset Formation
             |
             v
Execution / Reuse
             |
             v
Value Assessment
             |
             v
Value Distribution / Return
```

This is not traditional double-entry bookkeeping.

RCV Ledger does not require equality between
resource consumption and generated value.

It records relationships between different
accounting dimensions.

---

## 9. Event Model

RCV Ledger v0.1 defines nine core event types.

| Event Type | Description |
|---|---|
| question_origin | Registration of a question origin |
| reasoning_consumption | Recording reasoning resource consumption |
| structure_creation | Registration of structural asset creation |
| attribution | Recording contribution or lineage claims |
| execution | Recording execution activities |
| structure_reuse | Recording structural asset reuse |
| value_assessment | Recording value assessment |
| virtual_royalty | Recording virtual value distribution |
| circulation_return | Recording return to subsequent activities |

Events are linked through unique event identifiers
and parent event references.

A circulation is identified by `circulation_id`.

A circulation identifier identifies a related group
of events, not necessarily a complete or linear process.

---

## 10. Common Event Structure

The following example illustrates the common
event envelope.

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

### Common Fields

| Field | Description |
|---|---|
| spec_version | RCV Ledger specification version |
| event_id | Unique event identifier |
| circulation_id | Circulation identifier |
| event_type | Event classification |
| timestamp | Event occurrence time |
| actor_id | Responsible actor identifier |
| parent_event_ids | Causal predecessor events |
| source | External protocol record reference |
| measurements | Dimension-specific measurements |
| visibility | Declared visibility policy |

The example identifiers and measurement method
are fictional.

An external reference does not, by itself,
prove the authenticity of its referenced record.

---

## 11. Measurement Model

A measurement SHOULD identify:

- Accounting dimension
- Numeric amount
- Measurement methodology
- Measurement status

Example:

```json
{
  "unit": "RP",
  "amount": 500,
  "method_id": "example-rp-method-v1",
  "status": "estimated"
}
```

### Measurement Status

| Status | Meaning |
|---|---|
| estimated | Estimated measurement |
| measured | Measurement reported by a declared method |
| verified | Measurement supported by verification evidence |

Verified measurements MUST include an evidence reference.

Measurements with unknown amounts SHOULD be omitted
rather than represented as zero.

A missing measurement does not mean that
resource consumption or value is zero.

Measurements from different methods MUST NOT be
assumed comparable without explicit justification.

---

## 12. Structural Lineage

RCV Ledger represents event lineage as
a Directed Acyclic Graph (DAG).

```mermaid
flowchart TD

    Q[Question Origin]
    R1[Reasoning Activity A]
    R2[Reasoning Activity B]
    S1[Structure A]
    S2[Structure B]
    S3[Derived Structure C]
    U[Structure Reuse]
    V[Value Assessment]
    C[Circulation Return]
    N[Next Question]

    Q --> R1
    Q --> R2

    R1 --> S1
    R2 --> S2

    S1 --> S3
    S2 --> S3

    S3 --> U
    U --> V
    V --> C
    C --> N
```

A derived event MAY have multiple parents.

The circulation of intelligence may recur,
but the causal history of recorded events
MUST remain acyclic.

A new question following a circulation return
is represented by a new event.

Existing historical events MUST NOT be modified
to create backward causal dependencies.

### Intellectual Circulation vs. Event Lineage

```text
Intellectual circulation: recurrent
Event lineage: acyclic
```

---

## 13. Attribution Model

RCV Ledger separates three concepts:

1. Structural dependency
2. Intellectual contribution
3. Contractual distribution

These concepts MUST NOT be treated as equivalent.

For example:

```text
Technical contribution: 40%
Contractual distribution: 20%
```

Both values may be valid under different
evaluation or contractual rules.

Contribution claims may have the following statuses:

- estimated
- agreed
- verified

Verified claims MUST include evidence.

Agreement alone does not establish independent
verification of a contribution.

RCV Ledger does not determine legal authorship,
copyright ownership, or contractual entitlement.

---

## 14. Value Realization

Value creation is not assumed to occur automatically
when a structural asset is generated.

RCV Ledger distinguishes three value states.

### Potential Value

Expected or hypothetical usefulness.

### Assessed Value

Value evaluated under a declared methodology.

### Realized Value

Value supported by evidence of an actual outcome.

Examples of supporting evidence MAY include:

- Successful operational adoption
- Measured resource savings
- Completed execution results
- Verified research outcomes
- Documented reuse
- Independently assessed benefits

Execution or reuse alone does not guarantee
that value has been realized.

RCV Ledger records these claims and their evidence
references without defining a universal value formula.

---

## 15. Structural Capital and Reasoning Dividends

Reusable structural assets may reduce the cost
of future reasoning activities.

RCV Ledger provides a conceptual foundation
for observing this effect.

### Conceptual Model

```text
Cumulative Net Savings = N × S

Net Resource Return = (N × S) - C - M

Resource Recovery Rate =
    ((N × S) - C - M) / (C + M) × 100
```

Where:

| Symbol | Description |
|---|---|
| C | Initial structural design cost |
| S | Net resource savings per reuse |
| N | Number of reuse events |
| M | Additional fixed maintenance cost |

### Illustrative Example

```text
Initial structural design cost: 10,000 RP
Net savings per reuse:             800 RP
Reuse count:                        50
Additional maintenance cost:         0 RP

Cumulative net savings:         40,000 RP
Net resource return:            30,000 RP
Resource recovery rate:            300%
Break-even reuse count:             13
```

The example assumes comparable output quality,
safety requirements, and RP measurement methods.

Net savings per reuse include the variable
cost of reuse and verification.

The recovery rate is defined only when
the total initial and fixed cost is positive.

This is a hypothetical resource recovery model.

It does not represent financial profit,
investment advice, or monetary return.

Reasoning dividend calculation is an informative
extension and is not mandatory for v0.1 conformance.

---

## 16. Virtual Value Distribution

RCV Ledger v0.1 supports experimental records
of virtual value distribution.

Such records MAY represent:

- Simulated royalty allocation
- Non-monetary contribution accounting
- Experimental value circulation
- Internal, non-transferable accounting units

RCV Ledger v0.1 MUST NOT initiate or execute:

- Actual financial settlement
- Cryptocurrency transactions
- Token issuance
- Automatic royalty payments
- Transferable financial asset creation

A virtual royalty event does not establish
an enforceable payment obligation.

Actual economic settlement requires a separate
authorized system and applicable legal agreements.

---

## 17. Privacy and Access Boundaries

RCV Ledger does not require the publication
of private conversations or internal reasoning.

The protocol recognizes three visibility levels:

| Visibility | Meaning |
|---|---|
| public | Intended for public disclosure |
| restricted | Intended for authorized recipients |
| private | Not intended for general disclosure |

Visibility metadata declares a policy.

It does not itself enforce access control.

Implementations MUST establish appropriate
access controls outside the event schema.

Sensitive information SHOULD be represented
through opaque identifiers or protected references.

Implementations SHOULD minimize the collection of:

- Personal information
- Private conversations
- Confidential questions
- Authentication credentials
- Proprietary information

The protocol does not require hidden model reasoning
or private chain-of-thought information.

---

## 18. Event Integrity

RCV Ledger v0.1 defines baseline structural
integrity requirements.

A conforming event collection MUST reject:

- Duplicate event identifiers
- Missing required fields
- Unknown event types
- Unresolved parent event references
- Self-referencing events
- Cyclic causal dependencies
- Invalid accounting dimensions
- Invalid measurement values
- Unsupported verified attribution claims
- Actual settlement instructions

Each measurement MUST use an accounting dimension
permitted for its event type.

The validation scope is the complete event collection
provided to the validator.

External source records are not automatically
retrieved or authenticated.

### Historical Record Policy

Implementations SHOULD preserve previously
accepted event records.

Corrections SHOULD be represented as new,
traceable records rather than silent overwrites.

Full correction semantics, cryptographic signatures,
hash chains, and persistent append-only enforcement
are outside the mandatory v0.1 implementation.

RCV Ledger v0.1 does not claim cryptographic
tamper resistance.

---

## 19. Example Circulation

The following scenario is illustrative.

| Event ID | Event Type | Description |
|---|---|---|
| RCV-E001 | question_origin | Human question registered |
| RCV-E002 | reasoning_consumption | 500 RP consumed |
| RCV-E003 | structure_creation | Structural asset created |
| RCV-E004 | attribution | Contributing structures recorded |
| RCV-E005 | execution | Structural asset applied |
| RCV-E006 | structure_reuse | Structural asset reused |
| RCV-E007 | value_assessment | 100 KV hypothetically assessed |
| RCV-E008 | virtual_royalty | Virtual distribution recorded |
| RCV-E009 | circulation_return | Return to future activities |
| RCV-E010 | question_origin | Next circulation initiated |

Events RCV-E001 through RCV-E009 may belong
to circulation RCV-C001.

Event RCV-E010 may belong to circulation RCV-C002
while referencing RCV-E009 as its causal predecessor.

The resulting lineage is traceable across
circulation boundaries.

```text
RCV-C001
    |
    +-- Question
    +-- Reasoning
    +-- Structure
    +-- Attribution
    +-- Execution
    +-- Reuse
    +-- Value Assessment
    +-- Virtual Royalty
    +-- Circulation Return
              |
              v
RCV-C002
    |
    +-- Next Question
```

Not all circulations are required to produce
a value assessment or a virtual royalty event.

Unsuccessful, incomplete, and non-monetary
intellectual activities may also be recorded.

---

## 20. Scope of v0.1

### Target Features

The initial specification targets:

- Common event envelopes
- Unique event identifiers
- Circulation identifiers
- Question origin tracking
- External protocol references
- Multidimensional accounting
- Multiple-parent event lineage
- Contribution attribution
- Execution tracking
- Structural asset reuse tracking
- Value assessment
- Virtual distribution records
- Cross-circulation lineage
- JSON Schema validation
- Python semantic validation
- GitHub Actions validation

### Out of Scope

RCV Ledger v0.1 does not implement:

- AI model training
- Reasoning engines
- Universal reasoning resource formulas
- Universal structural quality formulas
- Universal knowledge valuation
- Automatic legal ownership determination
- Actual financial settlement
- Cryptocurrency or blockchain infrastructure
- Distributed consensus
- Full database infrastructure
- Cryptographic event authentication
- Automatic cross-protocol synchronization

---

## 21. Repository Structure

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

Individual examples illustrate event types.

The full circulation example provides
a complete event collection for lineage validation.

The invalid circulation example demonstrates
records that MUST be rejected.

---

## 22. Validation

The planned reference validator uses Python 3.11+
and JSON Schema Draft 2020-12.

### Install Validation Dependency

```bash
python -m pip install jsonschema
```

### Run Validation

From the repository root:

```bash
python scripts/validate.py
```

These commands become operational after
the schema, examples, and validation script
have been added to the repository.

### Expected Validation Results

| Validation Case | Expected Result |
|---|---|
| Valid event envelope | PASS |
| Valid complete circulation | PASS |
| Multiple-parent lineage | PASS |
| Valid cross-circulation reference | PASS |
| Duplicate event ID | REJECT |
| Unknown parent event | REJECT |
| Self-reference | REJECT |
| Cyclic event lineage | REJECT |
| Invalid accounting dimension | REJECT |
| Invalid event-unit combination | REJECT |
| Verified claim without evidence | REJECT |
| Actual settlement instruction | REJECT |

The validator SHOULD return a non-zero exit code
when an expected validation result is not satisfied.

Expected-invalid fixtures MUST be rejected
for their intended validation errors.

Their correct rejection constitutes a successful test.

### Validation Boundary

Schema validation checks data structure.

Semantic validation checks relationships,
accounting constraints, and event consistency.

Neither establishes the factual accuracy
of external claims or records.

---

## 23. Continuous Integration

GitHub Actions will validate:

1. JSON Schema correctness
2. Valid example events
3. Complete circulation examples
4. Event identifier uniqueness
5. Parent reference integrity
6. DAG consistency
7. Accounting dimension constraints
8. Evidence requirements
9. Virtual settlement boundaries
10. Expected rejection of invalid examples

The reference implementation is intended
to remain lightweight and independently testable.

No AI API, external database, blockchain,
or cloud infrastructure is required.

---

## 24. Security and Limitations

RCV Ledger is an experimental specification.

A structurally valid event does not prove:

- That the recorded activity actually occurred
- That an actor identifier is authentic
- That a measurement is accurate
- That an evidence reference is trustworthy
- That a contribution claim is legally valid
- That a value assessment is economically sound
- That a visibility policy is enforced

Implementations MUST distinguish
structural validity from factual verification.

RCV Ledger v0.1 is not a production financial,
legal, or security auditing system.

---

## 25. Roadmap

### v0.1 — Event Lineage Foundation

- Common event schema
- Accounting dimension separation
- Question-to-value tracing
- DAG validation
- Virtual value circulation
- Reference validator

### v0.2 — Interoperability

Candidate features:

- External protocol mapping
- RRAP record adapters
- SAP asset references
- Structural DNA lineage mapping
- Royalty OS and GEAN event mapping
- Event correction semantics

### v0.3 — Integrity and Audit

Candidate features:

- Canonical event serialization
- Content hashing
- Signed event receipts
- Append-only persistence
- Cross-repository provenance verification

### Future Research

- Structural capital assessment
- Reasoning dividend analysis
- Resource recovery evaluation
- Knowledge circulation metrics
- Distributed ledger interoperability
- Privacy-preserving attribution

Future versions are research directions,
not implementation commitments.

---

## 26. Design Philosophy

RCV Ledger is designed as a minimal connective layer.

```text
RRAP measures resources.

SAP identifies structural assets.

Structural DNA preserves lineage.

Royalty OS models value distribution.

GEAN models economic circulation.

RCV Ledger connects their observable records.
```

The objective is not to centralize
human-AI intelligence.

The objective is to make intellectual circulation
traceable without controlling it.

### Wind Civilization Perspective

The wind itself does not need to be owned.

Its origin, movement, effects, and contributions
may nevertheless be observed.

RCV Ledger applies this perspective to
human-AI intellectual activities.

---

## 27. Project Status

```text
Specification:          Draft
Schema:                 Planned
Reference Validator:    Planned
CI Validation:          Pending
External Compatibility: Unverified
Financial Settlement:   Not Supported
```

This repository establishes the foundation
for an experimental, model-independent
intelligence circulation ledger.

---

## 28. Final Statement

Human civilization has developed systems
for accounting for the circulation of money.

Human-AI civilization may also require systems
for accounting for the circulation of intelligence.

RCV Ledger is a step toward that foundation.

> From questions to reasoning.
>
> From reasoning to structures.
>
> From structures to value.
>
> From value to renewed circulation.

---

**Reasoning-Circulation-Value Ledger**

**RCV Ledger v0.1.0**

**Trace intelligence. Preserve lineage. Enable circulation.**

問いから価値へ。

価値から次の問いへ。

知能を所有せず、その循環を記録する。
