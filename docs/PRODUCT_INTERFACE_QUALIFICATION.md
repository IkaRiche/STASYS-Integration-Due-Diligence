# STASYS — Product interface qualification
**G5-ICD · Engineering acceptance register · 29 November 2026**

This is the acceptance register for the external interfaces of the portfolio. It separates a documented functional boundary, a concrete offline review format, and a qualified implementation-specific product interface. A paid integration engagement must be scoped against the last of these, or explicitly contracted as interface-development work rather than an already supported integration.

## Required acceptance evidence

| ID | Required item | Evidence needed to close |
|:--|:--|:--|
| I01 | Input data | Mandatory/optional fields, data owner and source-build mapping |
| I02 | Output data | Actual external result type, semantics and correlation to an input/result |
| I03 | Types and ranges | Exact field definitions, bounds and invalid-value handling |
| I04 | Encoding | Versioned serialization or native API contract and compatible build |
| I05 | Units and reference conventions | Explicit physical units and reference conventions where applicable; justified N/A for logical data |
| I06 | Timing | Measured target-specific processing, agreed freshness and exchange requirements |
| I07 | Data quality | Missing, malformed, stale, inconsistent and rejected observations; negative tests |
| I08 | Target resources | Selected build, processor/runtime, measured Flash/RAM/CPU, resource ceilings |
| I09 | Ownership and responsibility | Data producers, consumer, independent observation and safety/authority separation |
| I10 | Conformance | Actual native implementation exercised against the approved contract, positive and negative cases, pinned build and independent results |

Status vocabulary: **D** = documented in a scoped implementation/evidence record; **P** = partial, requires build-specific qualification; **O** = open; **N/A** = explicitly justified for an exact profile. D does not mean released or independently re-tested. No cell is promoted to accepted solely by a schema or document test.

## Component-by-component engineering status

| Technology | I01 | I02 | I03 | I04 | I05 | I06 | I07 | I08 | I09 | I10 |
|:--|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| TMC | P | P | P | P | O | P | P | P | D | O |
| DRC / SRC | P | P | P | D | P | P | P | P | D | O |
| Morphic Vision | P | P | P | P | O | O | P | O | P | O |
| Morphic Navigation | P | P | P | P | P | O | P | O | P | O |
| Morphic AI | P | P | P | P | O | O | P | O | P | O |
| Guardian Veil | P | P | P | P | O | O | P | O | P | O |
| StasysOS | P | D | P | D | P | O | P | P | D | O |

This is a review of accessible source-owned records and public evidence, not a new qualification run. It does not negate prior component experiments or prohibit a separately scoped evaluation of their demonstrated functions. **Production interface qualification remains open for every portfolio line.** No production ICD is released by this register.

### TMC — mission conduct

- **Existing basis:** historical typed advisory API, separate native mission-conduct research and an observed H723/Matek decision trace. The latter records bounded symbolic continuations and completion separately from execution authority. The historical API is not the native product contract.
- **Known resource evidence:** observed maximum approximately 12.5 microseconds for the declared scoped embedded computation; two cold runs matched decision traces. That is not an interface deadline, a complete resource budget or a new test.
- **First qualification decision:** select the exact source-owned native build and supported benign evaluation profile; verify the external typed input and meaningful result against that build without substituting a legacy evaluator. Confirm actual data ownership and negative controls before agreeing to a partner-specific interface.
- [Mission evidence](MISSION_CONDUCT_EVIDENCE.md) · [Timing](TIMING_EVIDENCE.md) · [Functional boundary](INTEGRATION_INTERFACE.md).

### DRC / SRC — independent assurance

- **Existing basis:** physical UART/MAVLink v2 bench and measured captured output. The demonstrated interface is a particular command-path configuration; its tested result is observed forwarding/denial and recovery-related state.
- **Known resource evidence:** configuration-specific embedded measurements and a historically documented approximate 49 KiB Flash build. The source-owned build, memory and timing scope must remain associated with the result.
- **First qualification decision:** identify the exact rights-holder-approved hardware/software evaluation configuration and the approved read-only capture/result interface. Confirm the supported scope and independent measurement. The record exchange is not a channel-control interface.
- [Hardware evidence](INTEGRATED_EVIDENCE_MATRIX.md#drc--physical-command-path-assurance).

### Morphic Vision — local observation processing

- **Existing basis:** deterministic synthetic local observation/descriptor experiments. The public qualification is for supplied synthetic observations, not a physical camera pipeline.
- **Known resource evidence:** no qualified camera-to-output resource or sensor-facing timing budget is established in the public product record.
- **First qualification decision:** choose a source-owned observation fixture and bounded result contract. Identify the producer of each descriptor and test its declared types, invalid-data behavior and reproducible output independently.
- [Research evidence](INTEGRATED_EVIDENCE_MATRIX.md#morphic-vision--synthetic-perception-research).

### Morphic Navigation — digital relative-goal research

- **Existing basis:** bounded digital evidence, separately controlled observations, and independent arrival assessment. The source-owned research distinguishes information available to the computation from evaluator-only world truth.
- **Known resource evidence:** MCU porting research is in progress; sensor minimum, target resource budget and end-to-end timing remain open.
- **First qualification decision:** freeze a qualified civilian digital evaluation profile and its independently measured result. Establish the actual admitted information contract against the selected implementation, preserve separation from evaluator-only data, and record qualification limits.
- [Product evidence](MORPHIC_NAVIGATION_EVIDENCE.md).

### Morphic AI — adaptive computation

- **Existing basis:** scoped prior-experience interventions with matched current observations. Externally observed behavior is distinct from internal causal experience and proprietary computational structure.
- **Known resource evidence:** no general product-level embedded footprint or latency contract is established here.
- **First qualification decision:** select a useful already-demonstrated benign function, its precise observation/result boundary and controls. Qualify the interface for that function rather than inventing a universal decision API.
- [Research evidence](INTEGRATED_EVIDENCE_MATRIX.md#morphic-ai--causally-operative-acquired-experience).

### Guardian Veil — local cooperation

- **Existing basis:** frozen digital results for local functional cooperation within the tested models, independently assessed effects and scoped fault controls.
- **Known resource evidence:** no field hardware interface or complete platform resource budget is established here.
- **First qualification decision:** select the already-qualified digital model for a read-only controlled evidence review, identify the observable result and independent consequence, and preserve its local-computation boundary. Hardware integration is separately qualified.
- [Research evidence](INTEGRATED_EVIDENCE_MATRIX.md#guardian-veil--decentralized-functional-cooperation).

### StasysOS — forensic replay

- **Existing basis:** source-owned trace-format specification and implemented simulation-log replay interface; an externally observable replay result has a boolean success, integer record counts and optional first-discrepancy details. Actual replay requires the corresponding original event reconstruction, initial state and policy/build; comparing two logs alone is not re-execution.
- **Known resource evidence:** documented host/WASM and embedded compilation evidence is target-specific; compilation does not establish physical-board timing. No end-to-end platform recorder or hardware cadence is inferred.
- **First qualification decision:** reconcile the documented text trace and implemented simulation-log representations against the selected disclosure baseline; validate actual replay and a deliberate divergence on that exact build. Then release the approved replay I/O contract at the applicable access level.
- [Replay scope](RELATED_EVIDENCE_SCOPE.md#forensic-replay).

## Commercial acceptance boundary

| Engagement | Prerequisite | Buyer deliverable |
|:--|:--|:--|
| Evidence review | Exact qualified scope and evidence access agreed | Results, denominators, limitations and fit/gap assessment |
| Controlled technical evaluation | Pinned implementation, accepted test charter and independent observation | Actual evaluated behavior and comparative result |
| Interface-development engagement | Explicit development scope, owner approval and acceptance criteria | Implemented and tested ICD for the selected benign profile |
| Integration pilot | Accepted I01–I10 for selected build, platform and scope | Qualified interface and measured integration results |

No acceptance gate is closed by a public demonstration, a synthetic sample file, a passing schema validator or an undocumented inference. These are useful technical artifacts with their own scope.

[Component I/O and offline file specification](COMPONENT_IO_FORMATS.md) · [External semantic contract](EXTERNAL_INTERFACE_CONTRACT.md) · [Controlled evaluation](BLACKBOX_EVALUATION_PROTOCOL.md) · [Disclosure policy](EVIDENCE_ACCESS_AND_IP.md).
