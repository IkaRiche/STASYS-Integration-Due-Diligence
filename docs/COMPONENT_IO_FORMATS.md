# STASYS — Component I/O and data formats
**Engineering review companion · v0.1 · 29 November 2026**

Start here for a concrete answer to the engineering team's questions: which facts a component consumes, which externally observable result it produces, and what format can be used to exchange evaluation records.

The portfolio has two distinct interface levels:

- **Existing evidence:** the actual kinds of input and output established by the corresponding source-owned experiment or hardware bench.
- **Proposed review format:** a common, typed JSON record for exchange of offline evaluation inputs, observations and results. The examples in this document are illustrative, not captured experimental results. They are intended for isolated civilian simulations, read-only monitoring and non-actuating laboratory review.

A production interface control document (ICD), native binary ABI, live transport, exact operational payloads, timing and hardware integration are separate engineering deliverables. Their acceptance requires a specific component version and an agreed platform boundary. This review format does not carry executable commands, steering instructions, operational navigation payloads or inter-device control messages.

## 1. Inputs and outputs by technology

| Component | Information consumed in the documented functional scope | External result | Established representation / review maturity |
|:--|:--|:--|:--|
| **TMC** | Assigned goal and completion criterion; admitted context and availability; independent feedback on consequences | Bounded mission proposal, hold or refusal; observable decision trace | Typed advisory output in research harnesses and scoped embedded trace; proposed JSON review representation below |
| **DRC / SRC** | Incoming command/telemetry stream and validated channel context | Physical forwarding or denial in tested channel; observed recovery/reconnection state | Real UART/MAVLink v2 hardware bench; output capture and decision summary |
| **Morphic Vision** | Bounded local observation descriptors, observation quality and continuity | Local observation/degradation response and deterministic trace | Synthetic digital observations; live image-ingestion format remains a separate qualification |
| **Morphic Navigation** | Initially supplied relative destination relation; sufficient admitted local observations and actual own-action effects | Bounded non-actuating continuation/hold/refusal; independently assessed arrival outcome | Digital experimental fixtures; product ICD and MCU qualification in development |
| **Morphic AI** | Admitted observations and prior lawful interaction | Observable bounded behavior conditioned by acquired experience | Digital research fixtures and matched-observation controls |
| **Guardian Veil** | Locally admitted observations and bounded participant expression | Observable local response and independently measured cooperation outcome | Qualified digital models; proposed review representation of observed behavior |
| **StasysOS** | Recorded ordered events and replay configuration | Reproduced trace, comparison result and divergence status | Scoped replay and trace tooling; common portfolio review representation proposed |

Evidence links: [TMC mission conduct](MISSION_CONDUCT_EVIDENCE.md), [hardware timing](TIMING_EVIDENCE.md), [integrated evidence matrix](INTEGRATED_EVIDENCE_MATRIX.md), [Morphic Navigation evidence](MORPHIC_NAVIGATION_EVIDENCE.md), [related research scope](RELATED_EVIDENCE_SCOPE.md).

## 2. Concrete exchange representation for offline review

**Format:** UTF-8 JSON, one complete object per record. Multiple records may be stored as JSON Lines (one object per line) in the same file. JSON is a review/interchange choice, not a requirement that a microcontroller parse JSON during execution.

Each record has the following mandatory fields. Payload keys are selected by component and record type. Identifiers are opaque review labels, not runtime authorization tokens.

| Field | JSON type | Meaning |
|:--|:--|:--|
| `schema` | string | Exactly `stasys-review/0.1` |
| `component` | string | `tmc`, `drc`, `morphic_vision`, `morphic_navigation`, `morphic_ai`, `guardian_veil`, or `stasysos` |
| `kind` | string | `input`, `output`, or `independent_observation` |
| `case_id` | string | Identifier of the offline test case |
| `seq` | integer | Non-negative record index within the case; unique and increasing |
| `time_ms` | integer | Non-negative elapsed time in milliseconds on the recorded test time base |
| `source_id` | string | Source or observer identifier |
| `validity` | string | `valid`, `degraded`, `stale`, `unavailable`, or `rejected` |
| `data` | object | Component-specific review payload |

Conventions: booleans are JSON true/false; unknown values use JSON null with an explicit validity flag; enumerations are case-sensitive. A recorded external outcome must have its own source and record. An output from the component does not establish an independent consequence.

For exact reproducibility, the owner-controlled evaluation must additionally bind the case to its qualified build, source manifest, time base, test configuration and evidence custody record. See the [controlled evaluation protocol](BLACKBOX_EVALUATION_PROTOCOL.md).

## 3. TMC — mission-conduct review

TMC is the mission-conduct computation. For a technical discussion, distinguish the objective and permitted scope supplied externally, the factual context supplied by the platform, and the independently recorded result of a prior proposal.

| Review input field | Type | Meaning |
|:--|:--|:--|
| `objective_id` | string | Reference to assigned benign test objective |
| `completion_criterion_id` | string | Reference to externally defined criterion |
| `scope_id` | string | Reference to agreed evaluation restrictions |
| `observation_set_id` | string | Reference to qualified recorded context |
| `power_pct` | integer or null | Reported power reserve as percent, 0–100; illustrative health metadata |
| `observation_quality` | string | `valid`, `degraded`, or `unavailable` |
| `feedback_ref` | string or null | Reference to previous independent observation, when available |

The context is typed factual information, not an external host-selected answer. Actual required context and optional fields depend on the specific qualified build and test profile. The example power field is a review convention, not a mandatory input to every native TMC experiment.

Example recorded input:

```json
{"schema":"stasys-review/0.1","component":"tmc","kind":"input","case_id":"TMC-DEMO-01","seq":0,"time_ms":0,"source_id":"fixture","validity":"valid","data":{"objective_id":"inspection-test-01","completion_criterion_id":"criterion-01","scope_id":"offline-review","observation_set_id":"context-01","power_pct":75,"observation_quality":"valid","feedback_ref":null}}
```

Example recorded output:

```json
{"schema":"stasys-review/0.1","component":"tmc","kind":"output","case_id":"TMC-DEMO-01","seq":1,"time_ms":1,"source_id":"tmc-review","validity":"valid","data":{"disposition":"proposal","proposal_ref":"review-01","trace_ref":"trace-01"}}
```

Example independent outcome record:

```json
{"schema":"stasys-review/0.1","component":"tmc","kind":"independent_observation","case_id":"TMC-DEMO-01","seq":2,"time_ms":2,"source_id":"independent-observer","validity":"valid","data":{"proposal_ref":"review-01","assessment":"observed_in_model","evidence_ref":"outcome-01"}}
```

| Review output field | Type | Meaning |
|:--|:--|:--|
| `disposition` | string | `proposal`, `hold`, or `refusal` |
| `proposal_ref` | string or null | Opaque correlation reference, populated for a recorded proposal |
| `trace_ref` | string | Evidence reference for the decision record |

A proposal is a distinct computational result, not permission or proof of physical execution. Its evaluation is separated from the independent platform authority. The timestamps and data in these examples are invented for schema illustration; they are not timing measurements.

## 4. Other components — paired review records

The examples use the same mandatory envelope and show the specific `data` object for each input and output. References denote owner-approved test artifacts; they do not expose internal operators, executable payloads or operational platform data.

### DRC / SRC

The hardware evidence already uses a real serial MAVLink v2 stream and physically captured output. Review input identifies a captured test frame; review output records the gate observation.

```json
{"input":{"capture_ref":"capture-01","frame_ref":"frame-01","transport":"UART/MAVLink-v2"},"output":{"disposition":"denied","output_observation":"absent","capture_ref":"capture-02"}}
```

Types: capture/frame references and transport are strings; disposition is a string (`forwarded`, `denied`, `dropped`, `recovery_state`, or `unknown`); output observation is a string (`present`, `absent`, or `not_observed`). These are capture-review labels, separate from native command semantics. [Hardware evidence](INTEGRATED_EVIDENCE_MATRIX.md#drc--physical-command-path-assurance).

### Morphic Vision

The demonstrated source is a synthetic local observation, rather than a qualified camera feed.

```json
{"input":{"sample_ref":"sample-01","descriptor_ref":"descriptor-01","quality":"degraded"},"output":{"perception_status":"degraded","trace_ref":"trace-02"}}
```

Types: sample/descriptor/trace references are strings; quality and perception status are strings (`valid`, `degraded`, `unavailable`, or `rejected`). The format of the actual camera-facing descriptor and its producer must be qualified separately. [Perception evidence](INTEGRATED_EVIDENCE_MATRIX.md#morphic-vision--synthetic-perception-research).

### Morphic Navigation

The existing digital evidence uses a specified relative destination and admitted local observations. For review, the fixture references identify these inputs and the independently measured result without carrying a route or a movement instruction.

```json
{"input":{"scenario_ref":"scenario-01","initial_relation_ref":"relation-01","observation_set_ref":"observations-01"},"output":{"disposition":"proposal","trace_ref":"trace-03"},"independent_observation":{"arrival_status":"observed","evidence_ref":"arrival-01"}}
```

Types: references are strings; disposition uses the TMC review enumeration; arrival status is a string (`observed`, `not_observed`, or `inconclusive`). The product evidence describes the tested information requirements. [Navigation evidence and qualification](MORPHIC_NAVIGATION_EVIDENCE.md).

### Morphic AI

The input records identify the matched current observation and the prior experimental episode; outputs summarize the separately observed behavior.

```json
{"input":{"observation_ref":"matched-observation-01","episode_ref":"prior-episode-01"},"output":{"behavior_ref":"behavior-01","trace_ref":"trace-04"}}
```

Types: all references are strings. A controlled comparison may use the same current observation with different prior episodes. The behavior record is external evidence, not an internal memory representation. [Research evidence](INTEGRATED_EVIDENCE_MATRIX.md#morphic-ai--causally-operative-acquired-experience).

### Guardian Veil

Review inputs identify recorded local observation fixtures; outputs refer to measured local behavior and its separately assessed consequence.

```json
{"input":{"fixture_ref":"fixture-01","local_observation_ref":"local-observation-01"},"output":{"behavior_ref":"local-result-01","trace_ref":"trace-05"},"independent_observation":{"assessment":"observed_in_model","evidence_ref":"cooperation-result-01"}}
```

Types: references are strings; assessment is a string (`observed_in_model`, `not_observed`, or `inconclusive`). This is an evidence format, not a distributed control or signaling protocol. [Cooperation evidence](INTEGRATED_EVIDENCE_MATRIX.md#guardian-veil--decentralized-functional-cooperation).

### StasysOS

Replay review identifies an ordered recorded input and reference trace; output reports its comparison against the reference.

```json
{"input":{"event_log_ref":"log-01","reference_trace_ref":"reference-01"},"output":{"comparison":"match","trace_ref":"replay-01"}}
```

Types: references are strings; comparison is a string (`match`, `divergence`, or `inconclusive`). The replay result applies to the given recorded scope and build. [Replay scope](RELATED_EVIDENCE_SCOPE.md#forensic-replay).

## 5. Interface readiness and next engineering deliverable

The examples above make the **evaluation record format** concrete. They provide a shared vocabulary for a partner to prepare recorded samples and interpret externally observable results. They do not establish that every component implements these JSON keys or a single shared transport.

For each requested product, the engineering team and rights holder should confirm the exact qualified source/build, the applicable evaluation mode, which factual data is available, which result can be independently measured and the expected review artifacts. A separate, versioned production ICD is then a project deliverable, subject to appropriate safety, IP, contractual and platform acceptance review.

See [semantic contract](EXTERNAL_INTERFACE_CONTRACT.md), [engineering FAQ](ENGINEERING_FAQ.md), [qualification status](STATUS_AND_DISCLOSURE.md) and [evidence access](EVIDENCE_ACCESS_AND_IP.md).
