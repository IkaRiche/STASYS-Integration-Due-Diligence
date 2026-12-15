# STASYS — Product interface qualification
**G5-ICD · Engineering acceptance register · 30 November 2026**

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
| Morphic Vision | P | P | P | P | P | P | P | P | P | O |
| Morphic Navigation | P | P | P | P | P | O | P | O | P | O |
| Morphic AI | P | P | P | P | O | O | P | O | P | O |
| Guardian Veil | P | P | P | P | O | O | P | O | P | O |
| StasysOS | P | D | P | D | P | O | P | P | D | P |

This register records accessible source-owned records and public evidence. Selected offline profiles now have implementation-level evidence, including merged changes, open reviews and negative findings. See the dated verification register below. The StasysOS profile is unchanged. The portfolio-wide table does not imply broader deployment acceptance. It does not negate prior component experiments or prohibit a separately scoped evaluation of their demonstrated functions. **Production interface qualification remains open for every portfolio line.** No production ICD is released by this register.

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

**15 December 2026 update:** [scoped TRL 4](MORPHIC_VISION_TRL4_20261215.md) for a separate typed-perception module on STM32F411. It admits typed track observations and emits non-actuating proposals. 7,184/7,184 physical comparisons; no production ABI or real-camera qualification. The following earlier synthetic-interface profile remains historical, not equivalent to the new module.

- **Existing basis:** deterministic synthetic local observation/descriptor experiments. The public qualification is for supplied synthetic observations, not a physical camera pipeline.
- **Known resource evidence:** 64/64 host synthetic cases; host/STM32H723 parity across 12 locked synthetic cases; maximum observed descriptor computation 10,036 cycles at 400 MHz in that profile. Stack usage was not measured. The sensor-facing processing budget remains a separate qualification.
- **Next qualification decision:** reuse the existing fixed 64-cell typed synthetic input and metadata output. Qualify an explicit external admission/encoding boundary, including malformed inputs and provenance. The source-owned integration-test files are distinct from the ordinary library-only CI check; a fresh run must be recorded before promoting the new interface profile.
- [Research evidence](INTEGRATED_EVIDENCE_MATRIX.md#morphic-vision--synthetic-perception-research).

### Morphic Navigation / MREF-MCU — relative-goal research and embedded prototype

- **Existing basis:** bounded digital evidence, separately controlled observations, and independent arrival assessment. The source-owned research distinguishes information available to the computation from evaluator-only world truth.
- **Known resource evidence (3 December 2026 update):** 19,655 loaded bytes and 4,608 bytes observed stack watermark on a physical STM32F411 in the integrated laboratory profile; 1,496 recorded exchanges with no observed 5 ms deadline misses. This updates the earlier porting status without promoting the production ICD or the historical offline verification statuses.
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

- **Qualified scope:** `simulation-log/1`, host-only offline replay. The actual input JSON fields, types and return result are documented in the [offline replay interface](STASYSOS_OFFLINE_REPLAY_INTERFACE.md).
- **Verified implementation:** 20/20 new interface tests and 158/158 total TypeScript tests on both the reviewed change and merged main. Actual simulator output and deliberate divergence checks are part of the test suite. Main CI 46425791360 completed successfully.
- **Scope of closure:** record admission and the existing replay-result contract in the selected Node.js host profile. No field-recorder, real-time target or independent customer-platform acceptance is claimed.
- **Remaining acceptance:** exact customer evaluation configuration, provenance custody, measured CPU/RAM and any requested platform-specific interface.

| Scoped profile | I01 | I02 | I03 | I04 | I05 | I06 | I07 | I08 | I09 | I10 |
|:--|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| StasysOS offline simulation-log/1 | D | D | D | D | D | N/A | D | P | D | D |

I06 is N/A for a file-based profile with no real-time exchange requirement. I08 remains partial because runtime/resource measurements for a customer target are not established. I10 records implementation-level CI conformance, not an external laboratory replication or customer acceptance.

## Offline interface verification — 30 November 2026

First-cycle snapshot. See the [second-cycle follow-up](#second-cycle-offline-verification--30-november-2026) for the later source-bound checks and integration standing.

The new engineering work is **limited to non-executing records, metadata, trace and archive integrity, and synthetic descriptor fixtures**. It does not change or requalify operational computation, motion, coordination, execution authority or the underlying scientific results. The source-owned repositories and CI records below are custody references; private links require authorized access. Tests are owner-side engineering checks, not independent buyer replication.

| Line / exact scope | Fresh verification | Source / integration status | Remaining boundary |
|:--|:--|:--|:--|
| TMC — offline record metadata and file/text digest helpers | 1 existing and 9 new tests passed; the 9 new tests also passed post-merge CI. | [PR #60](https://github.com/IkaRiche/stasys-tmc-core/pull/60), merged `32919c8d335cf2c09f3d1b5b577d98364c04e4f4`; [main CI](https://github.com/IkaRiche/stasys-tmc-core/actions/runs/46449809330). | Scoped offline helpers only. The historical advisory API, newer native research and later experimental branch are separate generations. No native mission-runtime qualification. |
| DRC / SRC — historical report custody | 5 diagnostic tests passed. Actual archive/producer field-set comparison failed: 13 archived fields versus 10 declared fields, 1 common name. | [PR #10](https://github.com/IkaRiche/DRC_Core/pull/10), merged `57e53e722596ecceab571de7fbbf66f082f66631`; [diagnostic CI](https://github.com/IkaRiche/DRC_Core/actions/runs/46450206247), [regression CI](https://github.com/IkaRiche/DRC_Core/actions/runs/46450206406) passed. | Negative result retained. Exact producing build or documented transformation is not established; separate historical bench observations are not re-adjudicated by this test. |
| Morphic Vision — existing typed synthetic metadata | 75 host test entries completed (17 + 30 + 25 + 3), including 24 historical trivial placeholders; 51 other entries, including 3 new interface tests. Core-only embedded compilation passed. | [PR #274](https://github.com/IkaRiche/STASYS_ORGANISM/pull/274), merged `407eb9a6ccbbf5eda9e9ab137b82f21838adc11f`; [PR integration CI](https://github.com/IkaRiche/STASYS_ORGANISM/actions/runs/46450812216) and context gate passed; [post-merge CI](https://github.com/IkaRiche/STASYS_ORGANISM/actions/runs/46451166083) passed; branch retired with repository-state verification at `99b6890614d70f80d8bf53563314cd0229d2f02c`. | Host checks are not new physical tests. Source annotation is propagated, not authenticated. External encoding/admission and camera-facing ICD remain open. |
| Morphic AI — existing offline trace-record helper | 8/8 host tests (3 existing + 5 new), targeted lint passed; 32-byte deterministic, non-cryptographic fingerprint and record preservation. | [PR #90](https://github.com/IkaRiche/MORPHIC_AI_1_0/pull/90), reviewed head `8b3d410f01e2988ba8cbfc4badef41d048900fb6`; local result, full CI and merge pending at this snapshot. | No inference about decision computation, collision resistance, stable wire format or native product interface. Embedded check was blocked by the missing target for the pinned Rust toolchain. |
| Morphic Navigation — frozen evidence archives | 49/49 original files restored and verified (22 + 27); 4 synthetic archive-reader positive/corrupt-part controls passed. | Same [PR #90](https://github.com/IkaRiche/MORPHIC_AI_1_0/pull/90); [PR Python CI](https://github.com/IkaRiche/MORPHIC_AI_1_0/actions/runs/46449645644) Python job passed; full review pending. | Archive custody only; no new navigation execution, sensor qualification or physical result. |
| Guardian Veil — inert evidence records | 3 record-binding tests passed locally and in dedicated CI; 2 additional existing replay/re-encoding tests passed locally. | [PR #203](https://github.com/IkaRiche/guardian-veil/pull/203), head `63ebe95076752fbc3bb1ed9a67b5ac21478e326d`; [record CI](https://github.com/IkaRiche/guardian-veil/actions/runs/46450654124) passed; [general CI](https://github.com/IkaRiche/guardian-veil/actions/runs/46450655122) failed on a separate test lint; not merged. | Evidence-only profile; broader repository qualification and related implementation-version reconciliation remain open. |
| StasysOS — offline replay | Prior verified 20/20 interface and 158/158 TypeScript tests unchanged; no new modification or repeat run required for this record. | [Existing scoped replay interface](STASYSOS_OFFLINE_REPLAY_INTERFACE.md), `dbcce10b979e6ac078e273ad901bd432c53ceb44`, main CI 46425791360. | No expansion of the qualified host profile. |

### Interpretation and next acceptance decisions

The actual interfaces exercised here are existing implementation helpers or existing synthetic metadata types, not newly designed native input/output schemas. For TMC, input-record serialization and SHA-256 helpers were tested on benign fixtures; metadata flags are descriptive and Python record construction does not enforce a strict runtime type contract. For Morphic Vision, existing typed input/output fields are bound by the new tests, but no stable native memory layout or wire format is asserted. For Morphic AI and Veil, fingerprint or record equality is evidence preservation, not proof of causal behavior or cryptographic authentication. Archive restoration verifies preserved bytes, not the execution that originally produced them.

These results do not raise any product-wide I01–I10 cell to accepted. Each remaining production acceptance item still needs the applicable implementation-specific evidence and a separately agreed scope. **G5-ICD remains OPEN.**

## Second-cycle offline verification — 30 November 2026

The second engineering cycle exercises actual existing file writers, archive/report readers and non-executing record checks. The first-cycle snapshot above is retained for provenance. Results below supersede its integration status where noted; none supersedes the historical scientific or hardware evidence.

| Line / exact passive profile | New digital engineering evidence | Integration and pinned source | Hardware / production ceiling |
|:--|:--|:--|:--|
| DRC / SRC — historical report primitive shape | Both archived revisions match the initial 13-field declaration, not the later ten-field declaration; 8 new + 5 existing diagnostic tests pass. Historical manual merge is documented. | [PR #11](https://github.com/IkaRiche/DRC_Core/pull/11), merged `d33226761888b939908ad2eccc5dfa79ed7fa17b`; [main diagnostic CI](https://github.com/IkaRiche/DRC_Core/actions/runs/46454300659) and [regression CI](https://github.com/IkaRiche/DRC_Core/actions/runs/46454300543) passed. Historical declaration `dfa46b6d812f5ee143f5ca249a7d2b944e77e5f0` (package 0.1.0); refactored `bf1ab11ce6dbbbd398e179fd87112e2cdeef956d`. | Original negative binding finding retained for later declaration. Exact producing binary and reproducible transformation still not established. Separate historical physical profiles; no new run or industrial qualification. |
| TMC — historical offline file/report writer | 8 new checks and 17/17 combined offline suite pass. Existing file writers preserve the supplied inert record data; digest sidecar writes supplied values, not authentication. | [PR #61](https://github.com/IkaRiche/stasys-tmc-core/pull/61), merged `fce60e3b86e6224f1c243891574585d1a6644b0c`; [main CI](https://github.com/IkaRiche/stasys-tmc-core/actions/runs/46453969046) passed. Python reporting source introduced at `4a49709e68c634638f7cbaac145818c5cb95c01d`. | No native mission evaluator or replay execution. Historical physical traces and later native implementations remain separate; no new physical or industrial acceptance. |
| Morphic AI — passive research readers and generic conversion | 15 new reader controls across AI/Navigation pass locally and in dedicated CI. Existing trace library compiles for both declared ARM compile-only targets on pinned Rust 1.85.0. | [PR #91](https://github.com/IkaRiche/MORPHIC_AI_1_0/pull/91), head `b889d6cbc1cbc1e3f065764421500f81aa045bd8`; [dedicated CI](https://github.com/IkaRiche/MORPHIC_AI_1_0/actions/runs/46454924003) passed. Full Rust CI and earlier [PR #90](https://github.com/IkaRiche/MORPHIC_AI_1_0/pull/90) remain open at this snapshot. | Generic data conversion/reader semantics, not the native decision computation. Compilation is not physical testing. No new resource or production qualification. |
| Morphic Navigation — stored research records | Actual preserved record reader checks: planar 207 stored objects versus 206 raw-log objects (leading record omitted); volume 688/688 equal ordered objects. Negative raw-log equivalence result retained. | Same [PR #91](https://github.com/IkaRiche/MORPHIC_AI_1_0/pull/91); archived source and restorer unchanged. [Dedicated CI](https://github.com/IkaRiche/MORPHIC_AI_1_0/actions/runs/46454924003) passed; integration pending full CI. | No scientific rerun or navigation/sensor performance measurement. Use verified restored records for complete historical planar evidence; no new physical or production qualification. |
| Guardian Veil — passive record boundaries | Existing record CI passes; test-only lint corrected without removing assertions. Ten local cross-repository stored-reader controls pass. Distinct format versions are not mutually compatible contracts. | [PR #203](https://github.com/IkaRiche/guardian-veil/pull/203), head `f9312bbcfcbf320b4b5a8d2313e6f3d6e5fbc0bc`; [record CI](https://github.com/IkaRiche/guardian-veil/actions/runs/46454051153) passed, [general CI](https://github.com/IkaRiche/guardian-veil/actions/runs/46454051198) remains a separate pending gate at this snapshot. Local cross-repository checks used source pins [viewer](https://github.com/IkaRiche/stasys-guardian-veil/tree/b8f85075ec989beee9631cfd5fee6bce87e17069) and [full stack](https://github.com/IkaRiche/stasys-full-stack/tree/6d7135c6399d5cb2cbfcbaf18ddf81e57d14eb5f). | No common executable ICD, no cross-repository CI or operational integration qualified. No new physical or industrial acceptance. |
| Morphic Vision — existing synthetic metadata | No repeat qualification; prior 75 entries include 24 trivial historical placeholders and 3 new substantive interface tests. | Prior [PR #274](https://github.com/IkaRiche/STASYS_ORGANISM/pull/274), retained main `99b6890614d70f80d8bf53563314cd0229d2f02c`, [CI](https://github.com/IkaRiche/STASYS_ORGANISM/actions/runs/46451646472) passed. | Source admission/authentication and external encoding remain open; historical hardware parity unchanged. No new physical or production acceptance. |
| StasysOS — offline replay | Prior verified host profile unchanged. | [Existing implementation record](STASYSOS_OFFLINE_REPLAY_INTERFACE.md); no modification. | Host-only scoped acceptance; customer resources and deployment acceptance remain open. |

The local cross-repository checks used existing archived readers and exact source revisions. They exercised original saved artifacts and wrong/missing version or unrelated-format controls, without regenerating replay or invoking operational computation. The viewer rejected an unrelated saved summary; the full-stack generic loader alone does not enforce the version marker. No transport adapter or equivalence claim is introduced.

No product-wide I01–I10 cell is promoted. The remaining barriers are exact historical producing-build provenance, strict admission/encoding and build-specific native contracts, complete pending CI, verified cross-repository compatibility where genuinely applicable, and independently measured target/platform acceptance. **G5-ICD remains OPEN.**

## Third-cycle offline verification — 30 November 2026

The third engineering cycle qualifies additional source-bound passive serialization, metadata preservation and archive-reader profiles. Earlier dated snapshots and negative findings are retained. The status below distinguishes a passed dedicated profile, integration, and the final post-merge regression gate. No native runtime, operational adapter, scientific rerun or new physical evidence is introduced.

| Line / exact offline profile | New digital engineering evidence | Pinned source and integration | Remaining boundary |
|:--|:--|:--|:--|
| DRC / SRC — historical report serialization | 10/10 isolated Serde tests passed on actual extracted historical passive declarations and saved reports. Root 13-field profile and nested 10-field profile round-trip with their respective type; cross-generation inputs fail. Missing/wrong required fields fail; unknown fields are ignored by the derived reader. | [PR #12](https://github.com/IkaRiche/DRC_Core/pull/12), merged `5825c7547ba0c66189a1c4848039d9022bc2f795`; [main serialization CI](https://github.com/IkaRiche/DRC_Core/actions/runs/46457746615) PASS. [General main regression](https://github.com/IkaRiche/DRC_Core/actions/runs/46457746676) PASS. Host Rust 1.98.1; historical direct dependencies pinned in separate test locks. | PASS_SCOPED_HISTORICAL_REPORT_SERIALIZATION. Historical producing executable, original merge inputs and exact transformation remain unbound. Original negative result retained; no new hardware/production acceptance. |
| TMC — historical manifest preservation | 6 new checks, 23/23 combined offline tests. Existing writer preserves 5 actual saved manifest objects without normalizing key generations. Source/run/job/artifact metadata matches the dated remote observation for all five; one historical failed run retained. | [PR #62](https://github.com/IkaRiche/stasys-tmc-core/pull/62), merged `e4e18437621ab26c47970b5bf6cbb1b210a41ef7`; [post-merge CI](https://github.com/IkaRiche/stasys-tmc-core/actions/runs/46457762167) PASS. Python 3.12 CI, standard-library file writer introduced at `4a49709e68c634638f7cbaac145818c5cb95c01d`. | PASS_SCOPED_OFFLINE_REPORT_WRITER. The writer does not authenticate metadata; artifact contents were not verified or executed. Historical native sources are not this Python producer. No new physical or native qualification. |
| Guardian Veil — passive record contract | Previously qualified isolated record tests and corrected test lint now integrated; full PR CI passed. | [PR #203](https://github.com/IkaRiche/guardian-veil/pull/203), merged `a682e1f722b6c9ca726dcba280368f69003916ff`; [main record CI](https://github.com/IkaRiche/guardian-veil/actions/runs/46456573102) and [canon CI](https://github.com/IkaRiche/guardian-veil/actions/runs/46456572961) PASS; [general main CI](https://github.com/IkaRiche/guardian-veil/actions/runs/46456573015) pending at snapshot. | Scoped stored-record tests passed; not operational or production acceptance. |
| Guardian Veil — cross-repository stored format boundaries | 12 reader controls plus 2 isolated Rust checks passed locally and in dedicated CI. Actual pinned saved-index and replay-record readers exercise accepted own records, wrong/missing version, unrelated formats and historical record checks. | [PR #204](https://github.com/IkaRiche/guardian-veil/pull/204), head `3a145a03b228611d7de78b7532bc37c887b0eb54`; [dedicated CI](https://github.com/IkaRiche/guardian-veil/actions/runs/46457136001) PASS. Pins: [viewer](https://github.com/IkaRiche/stasys-guardian-veil/tree/b8f85075ec989beee9631cfd5fee6bce87e17069), [full stack](https://github.com/IkaRiche/stasys-full-stack/tree/6d7135c6399d5cb2cbfcbaf18ddf81e57d14eb5f). | PASS for dedicated stored-format checks; integration pending full CI. No common executable ICD or interchangeable formats. Old legacy workflow failure details unavailable; no legacy full-CI repair claimed. |
| Morphic AI / Navigation — bounded archival marked-object reader | 7 new checks, 22/22 combined reader tests. Independent read-only reader returns all 207 and 688 ordered objects from preserved logs, checks malformed selected records, UTF-8, duplicates, expected count and byte limit. Historical planar reader still omits one record; its negative result remains. | [PR #92](https://github.com/IkaRiche/MORPHIC_AI_1_0/pull/92), head `f54cad62db94cf2c8f5bc1d6c7e3aadfbe8a1115`, dependent on [PR #91](https://github.com/IkaRiche/MORPHIC_AI_1_0/pull/91); [dedicated reader and compile CI](https://github.com/IkaRiche/MORPHIC_AI_1_0/actions/runs/46457689412) PASS. Rust 1.85.0 compile-only targets previously confirmed. | PASS for tested offline reader on pinned PR; full Rust CI of #90/#91/#92 and integration remain open. No scientific rerun, sensor or physical qualification. Count and parsing checks do not authenticate content. |
| Morphic Vision — existing synthetic metadata | No new tests counted. Existing declared type profile inspected; no stable external serialized format established; source annotation is not authentication. | Prior [PR #274](https://github.com/IkaRiche/STASYS_ORGANISM/pull/274), retained main `99b6890614d70f80d8bf53563314cd0229d2f02c`; read-only repository-state verification PASS. | External encoding and admission remain open. 24 historical placeholders are excluded. Existing hardware evidence unchanged. |
| StasysOS — offline replay | Prior verified host profile unchanged. | [Existing implementation record](STASYSOS_OFFLINE_REPLAY_INTERFACE.md). | Previously qualified host profile; no new target acceptance. |

For DRC, the two archived report objects coexist at historical commit `2af9a7c8e3b65e1272549ac196b5e8483ec53595`. The initial declaration is pinned at `dfa46b6d812f5ee143f5ca249a7d2b944e77e5f0`. The test crates reproduce only the passive derived data type with the historical direct dependencies (serde 1.0.228 / serde_json 1.0.149 and serde 1.0.218 / serde_json 1.0.138), not the historic executable. The release has no assets and the available CI ELF artifacts are later builds; no exact May producing binary or complete original merge inputs were established.

For TMC, historical build metadata is dated source custody, not an engineering or scientific promotion of a native generation. For the other lines the new archive readers and cross-repository CI are evidence-only profiles. No product-wide I01–I10 promotion is made. **G5-ICD remains OPEN.**

## Fourth-cycle offline verification — 30 November 2026

The completed scope below is deliberately narrower than a production ICD. A
closed offline profile means its exact implementation-level controls passed,
the reviewed change is on main, and the post-merge checks passed. Earlier
negative findings and historical snapshots remain intact. See the [actual
passive profile contracts](COMPONENT_IO_FORMATS.md#5-verified-passive-profile-contracts)
for inputs, outputs, failure behavior and scope.

| Line / exact passive profile | Digital result | Source, integration and CI | Physical / production standing |
|:--|:--|:--|:--|
| DRC / SRC — historical report reader | **CLOSED, scoped serialization.** 20/20 tests across the exact two historical Rust declarations, including 10 new raw-reader/type-boundary checks. Actual raw archived values decode, required/optional and unsigned representations are checked, duplicate recognized keys and malformed/trailing data are rejected. | [PR #13](https://github.com/IkaRiche/DRC_Core/pull/13), merged `ffb5493386599a31fb2a9a0a8c30fa09bca3d67a`; [main serialization CI](https://github.com/IkaRiche/DRC_Core/actions/runs/46465816510) and [main general CI](https://github.com/IkaRiche/DRC_Core/actions/runs/46465816493) PASS. Historical type pins and dependency locks remain those in the third-cycle record. | Historical physical evidence unchanged. Original later-producer binding FAIL retained. Exact historic executable and complete original manual transformation inputs remain missing; no native or industrial acceptance. |
| TMC — archive identity and report metadata | **CLOSED, scoped offline metadata.** 32/32 combined tests; nine new checks on actual five saved manifests and copies through the existing writer. Two observed metadata layouts read into a bounded immutable identity record. | [PR #63](https://github.com/IkaRiche/stasys-tmc-core/pull/63), merged `b8c2fdb509593de3aa989fc1b7477a57442bf87c`; [main CI](https://github.com/IkaRiche/stasys-tmc-core/actions/runs/46465832693) PASS; Python 3.12 CI, standard library. The reader is new review tooling, not the historical native producer. | No replay execution or native runtime qualification. Identity syntax and a dated remote metadata match are not artifact authenticity or producing-binary proof. Historical physical profiles unchanged. |
| Guardian Veil — passive record boundaries across repositories | **CLOSED, scoped pinned format checks.** 12 saved-reader controls and 2 isolated Rust checks passed in the reviewed cross-repository workflow. Distinct existing formats and explicit incompatibility retained. | [PR #204](https://github.com/IkaRiche/guardian-veil/pull/204), merged `b7f9422357684b282b67bdabf59c18d46ccf101d`; [main cross-repository CI](https://github.com/IkaRiche/guardian-veil/actions/runs/46464841258), [canon](https://github.com/IkaRiche/guardian-veil/actions/runs/46464841394) and [general contracts](https://github.com/IkaRiche/guardian-veil/actions/runs/46464841669) PASS. Viewer and full-stack pins unchanged from cycle 3. Prior PR #203 also passed its complete main CI. | No shared external ABI or operational adapter. Legacy workflow repair not established: old failed logs have no returned content; later full-stack startup failures had no jobs. No new physical or industrial acceptance. |
| Morphic AI — existing trace helper | **MERGED; final regression pending at snapshot.** Earlier 8/8 host trace tests and archival controls retained; all PR checks passed. | [PR #90](https://github.com/IkaRiche/MORPHIC_AI_1_0/pull/90), merge `238cfe0a12dc3a30de7c5e71b1a4fdaaa461a64a`; [main CI](https://github.com/IkaRiche/MORPHIC_AI_1_0/actions/runs/46464856201) pending. | Offline evidence helper only; not decision computation or authentication. No new physical or industrial qualification. |
| Morphic AI / Navigation — passive readers and bounded archive reader | **PASS scoped dedicated checks; integration OPEN.** Existing reader checks and bounded marked-object reader 22/22, complete ordered 207/688 records, rejection controls and both pinned Rust compile-only targets. Original planar historical reader remains incomplete (206/207). | [PR #91](https://github.com/IkaRiche/MORPHIC_AI_1_0/pull/91) `b889d6cbc1cbc1e3f065764421500f81aa045bd8`, dependent [PR #92](https://github.com/IkaRiche/MORPHIC_AI_1_0/pull/92) `f54cad62db94cf2c8f5bc1d6c7e3aadfbe8a1115`; [reader/compile CI #91](https://github.com/IkaRiche/MORPHIC_AI_1_0/actions/runs/46454924003), [reader/compile CI #92](https://github.com/IkaRiche/MORPHIC_AI_1_0/actions/runs/46457689412) PASS. Full Rust checks remain pending at snapshot. | No scientific rerun, navigation computation or hardware run. Do not equate complete archival parsing with scientific or product validation. |
| Morphic Vision — typed synthetic metadata | **CLOSED, scoped compile-only type boundary.** Nine new controls, two accepted declarations and seven expected compiler rejections. Fresh context and repository-state checks passed. | [PR #275](https://github.com/IkaRiche/STASYS_ORGANISM/pull/275), merge `e8f24a66265b08067fdd3c4264c0c2b2e4e026b4`; [post-merge CI](https://github.com/IkaRiche/STASYS_ORGANISM/actions/runs/46465947402) PASS. Branch retired and repository-state check PASS at `760fbf2d395b28214b0b39daa2f3f73127abf9a2`. Host package 0.1.0, Rust edition 2021, no default features. | External encoding and origin authentication are not established. Prior 24 trivial placeholders excluded; historical embedded parity unchanged. No new physical measurement or industrial acceptance. |
| StasysOS — offline replay | **Previously closed, scoped host profile.** Unchanged. | [Existing scoped record](STASYSOS_OFFLINE_REPLAY_INTERFACE.md). | No expansion of target or production qualification. |

The full-stack [two later startup failures](https://github.com/IkaRiche/stasys-full-stack/actions/runs/45406542870) (also run 45406528424) report `BuildFailed` and zero jobs; no code-level cause is established. The earlier saved-evidence workflow failure 43278188892 has a later successful run 43278314124 on the same branch at a different head. The older viewer runs 34894664886 and 34894664882 returned empty failed logs. These are CI custody observations, not grounds for weakening checks or claiming the legacy repositories are fixed. The successful new pinned cross-repository stored-reader workflow is a separate profile.

All newly closed profiles are evidence-only or compile-only. The portfolio-wide G5-ICD and production acceptance cells remain OPEN. The exact missing artefacts, current native ICD and deployment acceptance must be handled under separate authorized scopes; no historical or scientific result is promoted here.

## Commercial acceptance boundary

| Engagement | Prerequisite | Buyer deliverable |
|:--|:--|:--|
| Evidence review | Exact qualified scope and evidence access agreed | Results, denominators, limitations and fit/gap assessment |
| Controlled technical evaluation | Pinned implementation, accepted test charter and independent observation | Actual evaluated behavior and comparative result |
| Interface-development engagement | Explicit development scope, owner approval and acceptance criteria | Implemented and tested ICD for the selected benign profile |
| Integration pilot | Accepted I01–I10 for selected build, platform and scope | Qualified interface and measured integration results |

No acceptance gate is closed by a public demonstration, a synthetic sample file, a passing schema validator or an undocumented inference. These are useful technical artifacts with their own scope.

[Component I/O and offline file specification](COMPONENT_IO_FORMATS.md) · [External semantic contract](EXTERNAL_INTERFACE_CONTRACT.md) · [Controlled evaluation](BLACKBOX_EVALUATION_PROTOCOL.md) · [Disclosure policy](EVIDENCE_ACCESS_AND_IP.md).
