# STASYS — Engineering interface register and offline evidence exchange
**Revision 0.2 · 29 November 2026 · Technical due diligence**

## 1. Integration decision: what crosses each boundary?

The STASYS portfolio contains different technology lines and qualified experimental configurations. The table answers the engineering team's functional I/O questions at the **public external boundary**, with a concrete, machine-readable interchange format for evidence review in section 3. A native interface is only identified where its source-owned status supports that assertion.

| Component | Actual information needed in the established scope | Actual externally observable result | Existing representation / status |
|:--|:--|:--|:--|
| **TMC** | Assigned objective, permitted means, typed admitted context and independently verified execution feedback | Meaningful bounded mission intent; hold/refusal; completion marker and decision trace in the qualified fixture | Source-owned typed research interfaces; physical bench decision trace. Legacy advisory API is a distinct historical implementation |
| **DRC / SRC** | Incoming command/telemetry stream and qualified channel context | Physically observed forwarding/denial, recovery/reconnection state | Actual UART/MAVLink v2 bench capture and separate decision observations |
| **Morphic Vision (15 Dec 2026)** | Typed track observations | Non-actuating proposals | [Scoped TRL 4](MORPHIC_VISION_TRL4_20261215.md); laboratory interface, no production ABI |
| **Morphic Vision (historical descriptor profile)** | Fixed 8×8 synthetic field of 64 categorical local descriptors, input fingerprint and synthetic-source indicator | Descriptor category, dominant role, six dimensionless counters, output fingerprint and metadata-only flags | Implemented typed research interface; 64 host cases and 12 locked hardware-parity cases |
| **Morphic Navigation / MREF-MCU** | Initial relative destination relation; sufficient admitted local observations and own-action effects | Bounded continuation/refusal; independently assessed arrival | Digital fixtures and physical MCU laboratory profiles; production contract pending |
| **Morphic AI** | Admitted observation and actual previous lawful interaction | Bounded externally observable behavior causally affected by acquired experience | Source-owned research fixtures and matched-observation controls |
| **Guardian Veil** | Admitted local observations and bounded expressions of participants | Observable local behavior and independently assessed cooperative consequence | Scoped digital models and evidence traces |
| **StasysOS** | Versioned offline JSON simulation log; matching initial state, policy and event reconstruction for actual library replay | Typed boolean success, counts and optional first mismatch | [Qualified host-only offline replay profile](STASYSOS_OFFLINE_REPLAY_INTERFACE.md), 20/20 conformance tests on main |

Evidence: [mission conduct](MISSION_CONDUCT_EVIDENCE.md) · [embedded timing](TIMING_EVIDENCE.md) · [integrated evidence](INTEGRATED_EVIDENCE_MATRIX.md) · [navigation evidence](MORPHIC_NAVIGATION_EVIDENCE.md) · [related evidence](RELATED_EVIDENCE_SCOPE.md).

**Fresh implementation checks (30 November):** the [offline interface verification register](PRODUCT_INTERFACE_QUALIFICATION.md#offline-interface-verification--30-november-2026) identifies exact source-owned helper profiles, synthetic metadata types, archive/record integrity tests and open findings. The checks do not certify the operational I/O table above or convert the generic evidence-exchange JSON into a native ABI. The [second-cycle results](PRODUCT_INTERFACE_QUALIFICATION.md#second-cycle-offline-verification--30-november-2026) distinguish the actual historical file-writer and reader profiles, non-equivalent archived formats and unresolved admission requirements. [Third-cycle results](PRODUCT_INTERFACE_QUALIFICATION.md#third-cycle-offline-verification--30-november-2026) records additional qualified passive formats and their exact integration gates.

## 2. TMC: a direct answer to the chief programmer

**TMC is a mission-conduct computation, not simply a permission classifier.** Its meaningful mission proposals and completion markers are observable separately from execution permission and independently observed consequences.

| Question | Engineering answer |
|:--|:--|
| Does a working typed interface exist? | Yes, in specific source-owned research configurations. The historical advisory evaluator has typed input and decision/trace return values; its source status explicitly distinguishes it from the newer native mission-conduct architecture. |
| What does the native mission-conduct evidence show? | In the scoped physical bench, the recorded decision trace contains ordered symbolic continuation identifiers and a completion marker. Separate cold runs produced matching decision traces. |
| Does the completion marker prove physical completion? | Completion of the actual task requires an independent outcome record. |
| Does a mission proposal authorize an actuator? | Execution authority stays with the independent platform authority. |
| How can our programmers inspect and parse data now? | The versioned offline review record in section 3 gives a strict type contract and complete parseable examples for every portfolio component. |
| Which native ABI is committed for our platform? | None is asserted by this public package. An implementation-specific ICD must be approved against the selected build, actual platform, independent safety authority and disclosure scope. |

This distinction is based on the source-owner readiness and claim-boundary documents and the qualified physical trace, not on a proposed uniform runtime. The private source code, native layouts and raw records remain in owner custody.

## 3. Concrete, versioned interchange

**Scope:** post-hoc exchange of records from isolated civilian test fixtures and read-only laboratory observations. This is a specification for an offline evidence file, not a live control transport or a declaration of native input fields. The sample values are synthetic and do not reproduce private traces or measured results.

- [Normative JSON Schema, Draft 2020-12](../schemas/review-0.2.schema.json)
- [Complete JSON Lines fixture — 21 records, seven components](../examples/review-0.2.jsonl)
- [Conformance check](../tools/validate_review.py)

Each line is one UTF-8 JSON object with the following required fields. Extra fields are rejected by the schema. The component and record kind select one exact typed data object.

| Key | Type | Meaning |
|:--|:--|:--|
| `schema` | string constant | `stasys-review/0.2` |
| `component` | enum string | `tmc`, `drc`, `morphic_vision`, `morphic_navigation`, `morphic_ai`, `guardian_veil`, `stasysos` |
| `kind` | enum string | `input`, `output`, `independent_observation` |
| `case_id`, `source_id` | string identifier | Test case and independent record provenance |
| `seq` | non-negative integer | Ordered record index in case |
| `time_ms` | non-negative integer | Elapsed time on the recorded review time base; not a runtime cadence |
| `validity` | enum string | `valid`, `degraded`, `stale`, `unavailable`, `rejected` |
| `data` | strict object | Component- and kind-specific fields from the schema |

Identifiers have 1–96 ASCII characters as defined by the schema. Integer values are bounded at 2,147,483,647 for this review revision. Null is admitted only for explicitly nullable fields. Case-level sequencing, source separation and version/build custody are separate from record validation.

### TMC example — meaningful recorded result

The following three complete records describe a synthetic stationary laboratory fixture. The two labels are arbitrary non-executable test result identifiers. The record is not an instruction to a controller, a route or an action list; it records the symbolic form of a result for audit.

```json
{
  "schema": "stasys-review/0.2",
  "component": "tmc",
  "kind": "input",
  "case_id": "tmc-fixture-01",
  "seq": 0,
  "time_ms": 0,
  "source_id": "fixture-recorder",
  "validity": "valid",
  "data": {
    "fixture_objective_id": "LAB-OBJECTIVE-01",
    "completion_criterion": "independently_recorded_fixture_completion",
    "observation_quality": "valid",
    "fixture_observation_count": 2,
    "previous_outcome": null
  }
}
```

```json
{
  "schema": "stasys-review/0.2",
  "component": "tmc",
  "kind": "output",
  "case_id": "tmc-fixture-01",
  "seq": 1,
  "time_ms": 1,
  "source_id": "component-recorder",
  "validity": "valid",
  "data": {
    "disposition": "proposal",
    "recorded_proposal_labels": [
      "FIXTURE-A",
      "FIXTURE-B"
    ],
    "trace_ref": "TRACE-01"
  }
}
```

```json
{
  "schema": "stasys-review/0.2",
  "component": "tmc",
  "kind": "independent_observation",
  "case_id": "tmc-fixture-01",
  "seq": 2,
  "time_ms": 2,
  "source_id": "independent-observer",
  "validity": "valid",
  "data": {
    "result": "observed",
    "criterion_met": true,
    "evidence_ref": "OBS-01"
  }
}
```

The external observer's record is distinct from the proposal. A hold or refusal is recorded as such, not interpreted as an executed action. The fixture output labels describe an observed test result only.

### Other technologies — exact review payload examples

The complete JSON Lines file supplies the envelope and an independent observation for every component. The table summarizes the input and output data objects from that file.

| Component | Input record data | Output record data |
|:--|:--|:--|
| drc | `{"capture_ref":"CAPTURE-01","recorded_frame_count":1,"recorded_transport":"uart_mavlink_v2"}` | `{"capture_ref":"CAPTURE-02","recorded_disposition":"denied","observed_output":"absent"}` |
| morphic_vision | `{"sample_ref":"SYNTHETIC-01","observation_origin":"synthetic_fixture","quality":"degraded"}` | `{"descriptor_ref":"DESC-01","descriptor_status":"degraded","trace_ref":"TRACE-03"}` |
| morphic_navigation | `{"fixture_ref":"MODEL-01","model_domain":"planar","initial_relation_present":true,"qualified_observations_present":true}` | `{"disposition":"proposal","trace_ref":"TRACE-04"}` |
| morphic_ai | `{"observation_ref":"MATCHED-01","prior_episode_ref":"EPISODE-01","observation_quality":"valid"}` | `{"behavior_label":"FIXTURE-RESULT-A","trace_ref":"TRACE-05"}` |
| guardian_veil | `{"fixture_ref":"MODEL-02","local_observation_ref":"LOCAL-01","observation_quality":"valid"}` | `{"recorded_behavior_label":"FIXTURE-RESULT-B","trace_ref":"TRACE-06"}` |
| stasysos | `{"event_log_ref":"LOG-01","reference_trace_ref":"REFERENCE-01","recorded_event_count":4}` | `{"comparison":"match","compared_record_count":4,"trace_ref":"TRACE-07"}` |

These are strict **review fields**, not proprietary native field names. References to protected raw records remain opaque by design. For example, the DRC review records physical observation of a captured message, rather than providing a command frame, and the navigation review records the status of a digital fixture rather than a movement payload.

## 4. Interface maturity and acceptance

The StasysOS native offline file/result format is now specified separately in [the qualified replay interface](STASYSOS_OFFLINE_REPLAY_INTERFACE.md). Its actual fields and tests must not be confused with the generic evidence-exchange examples above.

The [product interface qualification register](PRODUCT_INTERFACE_QUALIFICATION.md) maps ten acceptance requirements to each technology, distinguishes documented evidence from open build-specific requirements, and defines the commercial gate.

| Deliverable | Standing |
|:--|:--|
| Functional I/O map of seven technologies | Documented; based on the public evidence and reviewed source boundaries |
| Versioned offline file contract | Defined in this revision, with machine-readable schema and complete positive examples |
| Parser conformance and negative tests | Repository validation workflow checks the examples and deliberately invalid records |
| Native build-specific production ICD | Separate release/qualification deliverable for each technology |
| Combined platform integration | Separate technical-fit assessment, with independent authority and agreed acceptance scope |

The review schema enables both teams to exchange and validate data without distributing the underlying implementation. A reviewer can check the examples immediately with a standard Draft 2020-12 JSON Schema validator. It is not evidence of a live native integration or an independently executed component test.

### Acceptance packet for the engineering discussion

Record the requested technology and intended civilian use, the exact source-owned build and qualified scope, the permitted evidence-access level, available read-only observation/capture sources, outcome observer, baseline and evaluation criterion. A build-specific interface may then be released only under a separate approved integration and safety review.

For reproducibility, preserve the source-owned build identity, test configuration, original recorded inputs, independent output observations and applicable evidence hashes in controlled custody. The public sample file does not establish those facts for a real run.

[Semantic contract](EXTERNAL_INTERFACE_CONTRACT.md) · [Engineering FAQ](ENGINEERING_FAQ.md) · [Qualification status](STATUS_AND_DISCLOSURE.md) · [Evidence access and rights](EVIDENCE_ACCESS_AND_IP.md).


## 5. Verified passive profile contracts

These are actual source-bound offline review interfaces, not the generic
exchange envelope in section 3 and not native operational ICDs. See the
[fourth-cycle qualification register](PRODUCT_INTERFACE_QUALIFICATION.md#fourth-cycle-offline-verification--30-november-2026)
for precise source pins, CI and integration standing.

| Profile | Actual input | Actual output / result | Checked boundary |
|:--|:--|:--|:--|
| DRC historical report readers | UTF-8 JSON object; separate original 13-field and refactored 10-field Rust data declarations | Typed passive report object; semantic JSON reserialization | Legacy declaration: 8 u32, 4 f64, 1 String. Later declaration: 3 u32, 2 optional u32, 4 optional f64, 1 String. Missing/null required fields, invalid unsigned values, duplicate recognized keys, malformed/trailing data and unrelated generations reject. Missing/null optional values serialize as null. Unknown fields are ignored by the derived reader. |
| TMC archive identity reader | Path to preserved UTF-8 JSON manifest, at most 64 KiB; exactly one complete recorded identity key layout | Immutable review record: layout, recorded execution commit, run/job/artifact identifiers, recorded artifact digest, recorded toolchain string | Uses actual `run_id`/`job_id` or `workflow_run`/`job` metadata layouts. Positive exact integer IDs, recorded lowercase hex identifiers, nonempty recorded toolchain text. Mixed/incomplete layout, duplicates, malformed JSON and invalid representations reject. Not authenticity, replay or native input admission. |
| Guardian Veil saved-record profiles | Existing pinned viewer index (v1), separate saved full-stack V2 record, Rust contract version 5 | Existing format-specific parsing/record checks | Viewer accepts own index; rejects wrong/missing version and unrelated summary. Full-stack generic JSON loader does not validate the version by itself. Existing historical record checks reject mismatched evidence. No interchange adapter or common ABI is implied. |
| Morphic AI trace helper | Existing typed trace record or byte/integer input to its fingerprint helper | Finalized record or 32-byte deterministic fingerprint | Host tests preserve fields and check deterministic representation, not cryptographic authentication. Merged; final general main regression pending in the dated snapshot. |
| Morphic Navigation archived-object reader | Preserved marked-object log, marker and independent expected count | Ordered JSON objects, or explicit error | 16 MiB / 100,000 record review limit; strict UTF-8, no duplicate keys or nonfinite numbers, malformed selected record/count mismatch rejects. Tested on the preserved 207 and 688 object sequences. Original historical incomplete reader unchanged. Pending integration. |
| Morphic Vision synthetic type boundary | Existing Rust metadata record with fixed 64-element typed array and typed fingerprint/source annotation | Compile-time acceptance or expected diagnostic | 2 valid type examples, 7 compiler rejections. Not a data codec, proof of origin, sensor interface or stable memory/wire representation. |
| StasysOS Offline Replay | Existing separately documented host-only input | Existing qualified host replay result | [Unchanged qualified profile](STASYSOS_OFFLINE_REPLAY_INTERFACE.md). |

For an evidence-review engagement, the exact source-owned implementation and
reproducible tests are the acceptance basis. Private raw records and source
remain controlled; these descriptions are sanitized contract summaries only.
