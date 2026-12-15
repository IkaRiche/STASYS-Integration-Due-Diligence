<p align="center"><img src="assets/stasysos-logo-official.png" alt="STASYSOS — official logo" width="500"></p>

<h1 align="center">STASYS · Technology Portfolio</h1>
<p align="center"><strong>Dependable autonomy. Deterministic computing. Verifiable decisions.</strong></p>
<p align="center">Product development · Experimental evidence · Integration due diligence</p>

<p align="center"><a href="README_RU.md">Русская версия</a> · <a href="#technology-portfolio">Technology portfolio</a> · <a href="docs/COMPONENT_IO_FORMATS.md">Inputs / outputs</a> · <a href="docs/INTEGRATOR_DECISION_BRIEF.md">Engineering brief</a> · <a href="docs/INTEGRATED_EVIDENCE_MATRIX.md">Evidence</a> · <a href="docs/LMA_LEAN_VERIFICATION.md">LMA Lean verification</a> · <a href="docs/EMBEDDED_STACK_EVIDENCE_20261214.md">Embedded stack evidence</a></p>
<p align="center"><a href="https://github.com/IkaRiche/STASYS-Integration-Due-Diligence/actions/workflows/validate.yml"><img src="https://github.com/IkaRiche/STASYS-Integration-Due-Diligence/actions/workflows/validate.yml/badge.svg" alt="Documentation integrity workflow"></a></p>

STASYS develops proprietary computing technologies for dependable civilian automation and autonomous systems. Its portfolio brings together reproducible decision-making, independent safety boundaries, perception, adaptive computation, navigation and decentralized cooperation.

The commercial proposition is technology that can be evaluated against a customer's actual requirements, with clear experimental evidence and a defined integration path. Customers can explore individual technology lines or assess a combined system configuration.

## Mathematical foundation — LMA verified in Lean

**2,727 Lean declarations across Stages 001–048 · latest integration audit PASS · 3,156 total listed audited declarations including separately tracked research candidates.**

As of 14 December 2026, the owner-operated formal verification programme for Lomidze Morphological Algebra (LMA) records 2,727 declarations in the frozen Stage 001–048 archive (2,614 exactly reused from the audited baseline and 113 freshly checked in Stages 045–048), with further separately tracked candidate declarations bringing the total listed audited count to 3,156. Checks run under Lean 4.14.0 with standard-axiom-only dependency auditing.

This is mathematical verification evidence, separate from experimental product qualification. The theory remains under development; the result is not an independent scientific review or a certification of the entire STASYS portfolio.

[**Full verification scorecard, methodology and proposed independent review**](docs/LMA_LEAN_VERIFICATION.md) — aggregate evidence only; proprietary mathematics, proofs, source code and internal architecture remain confidential.

## Combined embedded stack — one chip, three components

**TMC + MREF + DRC running together on a single STM32F411:** 195/195 diagnostic reactions and 1,062/1,062 navigation-mission reactions (bypass and return in a simulated world), **0 divergence** from the host reference across flash, debugger-reset and physical power-cycle runs. Combined state **3,372 bytes** (2.57% of SRAM), median reaction **1.253 ms**. Causal cut/sham checks confirm each component's role, and 103,802 foreign UART bytes produced no effect on the computation. DRC alone: 630/630 reactions across three runs and a 300,000/300,000-frame streaming soak with zero loss. Scoped TRL 4 laboratory HIL evidence; `exec_authority=0`.

[**Embedded stack evidence — 14 December 2026**](docs/EMBEDDED_STACK_EVIDENCE_20261214.md)


## Technology portfolio

<table>
<tr>
<td width="50%" valign="top">

### STASYS TMC
**Mission conduct and continuity**

Designed to preserve the assigned objective and produce bounded mission decisions as observations change. Selected computations have been demonstrated on microcontroller hardware, with repeatable decision traces.

[Mission evidence](docs/MISSION_CONDUCT_EVIDENCE.md) · [Embedded timing](docs/TIMING_EVIDENCE.md) · [Digital demonstration](https://tmc.stasysos.eu/lab)

</td>
<td width="50%" valign="top">

### DRC / SRC
**Independent command assurance**

A separate embedded boundary for command validation, controlled forwarding and recovery-state handling. Physical bench observations establish command denial and supervised reconnection in the tested configurations.

[Hardware evidence](docs/INTEGRATED_EVIDENCE_MATRIX.md#drc--physical-command-path-assurance)

</td>
</tr>
<tr>
<td valign="top">

### Morphic Vision
**Local perception**

**TRL 4 achieved (scoped internal assessment).** Standalone embedded typed-perception module: 6,891 ground-truth-derived MOT17 ticks, 7,184/7,184 physical host/STM32F411 comparisons with zero divergence, and 7/7 frozen criteria passed. Live camera/tracker and integrated-system qualification remain open.

[TRL 4 evidence — 15 December 2026](docs/MORPHIC_VISION_TRL4_20261215.md) · [Earlier research](docs/INTEGRATED_EVIDENCE_MATRIX.md#morphic-vision--synthetic-perception-research)

</td>
<td valign="top">

### Morphic Navigation
**MREF-MCU · compact autonomous 3D navigation core (development)**

Designed for civilian mobile robotics without satellite positioning input or a preloaded map. MREF-MCU is the dedicated embedded generation of Morphic Navigation: physical STM32F411 bench execution, an integrated experimental image of approximately **19.2 KiB**, and closed-loop hardware-in-the-loop (HIL) evidence. Earlier 3D digital research is retained separately from MCU qualification.

[Product development & evidence](docs/MORPHIC_NAVIGATION_EVIDENCE.md)

</td>
</tr>
<tr>
<td valign="top">

### Morphic AI
**Morphology-based adaptive computation**

An original research approach in which operative computational structure and acquired experience can influence subsequent behavior. Controlled digital experiments establish a causal role for prior experience under matched current observations.

[Computational principles](docs/COMPUTATIONAL_PRINCIPLES.md) · [Research evidence](docs/INTEGRATED_EVIDENCE_MATRIX.md#morphic-ai--causally-operative-acquired-experience)

</td>
<td valign="top">

### Guardian Veil
**Decentralized cooperation**

A research line for cooperation between locally autonomous participants. Controlled digital experiments establish functional local cooperation within the tested models.

[Research evidence](docs/INTEGRATED_EVIDENCE_MATRIX.md#guardian-veil--decentralized-functional-cooperation)

</td>
</tr>
</table>

**Supporting infrastructure — StasysOS:** deterministic runtime, trace integrity and offline replay. [Qualified offline replay interface — actual JSON and results](docs/STASYSOS_OFFLINE_REPLAY_INTERFACE.md).

## Evidence at a glance

| Technology | Selected observed result | Evidence |
|:--|:--|:--|
| TMC | **≈12.5 µs** maximum observed for a defined embedded computation; identical decision traces in two cold runs | [Timing report](docs/TIMING_EVIDENCE.md) |
| TMC | **1,501 sequential records** in one continuous digital session, with an independently observed model consequence | [Mission report](docs/MISSION_CONDUCT_EVIDENCE.md) |
| DRC / SRC | **11/11** test-denied messages absent from physically captured output | [Hardware results](docs/INTEGRATED_EVIDENCE_MATRIX.md#drc--physical-command-path-assurance) |
| Morphic Navigation / MREF-MCU | **19,655 bytes** loaded image; **1,496** recorded input/output exchanges in one integrated F411 benchmark session, with no observed 5 ms deadline misses | [Embedded navigation evidence](docs/MORPHIC_NAVIGATION_EVIDENCE.md) |
| Combined embedded stack (TMC + MREF + DRC) | **195/195** diagnostic reactions and **1,062/1,062** navigation-mission reactions on one STM32F411, **0 divergence** from host across three runs; **3,372 bytes** of state | [Embedded stack evidence](docs/EMBEDDED_STACK_EVIDENCE_20261214.md) |
| DRC / SRC | **630/630** reactions across flash, reset and physical power cycle; **300,000/300,000** frames in a 10-minute streaming soak with zero loss | [Embedded stack evidence](docs/EMBEDDED_STACK_EVIDENCE_20261214.md) |
| Morphic AI | Prior acquired experience causally affects subsequent behavior in controlled matched-observation experiments | [Research results](docs/INTEGRATED_EVIDENCE_MATRIX.md#morphic-ai--causally-operative-acquired-experience) |

Each observation belongs to its stated experimental configuration. The timing refers to local computation; the 1,501 records belong to one digital session. Detailed denominators, controls and qualification scope are maintained in the [evidence matrix](docs/INTEGRATED_EVIDENCE_MATRIX.md).

## Why evaluate STASYS

| Customer objective | Value proposition |
|:--|:--|
| Predictability | Reproducible computation and traceable decisions |
| Safety architecture | Separation of decision proposals, permission and physical execution |
| Computing efficiency | Evaluate compact hardware against the incumbent computing footprint at comparable useful functionality |
| Accountability | Trace reproduction and independently observed outcomes |
| Flexible adoption | Assess the relevant technology line or a combined integration scope |

The integrated-system development objective is a compact configuration, potentially one or two modules. Comparative mass, power, memory, cost and system-level response are measured as part of platform qualification.

## Integration example — TMC

<img src="assets/integration-boundary.svg" width="100%" alt="Proposed TMC integration boundary with existing observations, mission conduct, independent safety authority, controller and verified feedback">

The proposed responsibility model preserves the existing controller's physical execution role and the independent safety authority. STASYS TMC supplies bounded mission proposals and receives verified feedback.

[Integration interface](docs/INTEGRATION_INTERFACE.md) · [External input/output contract](docs/EXTERNAL_INTERFACE_CONTRACT.md)

## Civil engineering case

[**Civil K-01**](docs/CIVIL_K01_PRE_READ.md) provides a predefined 25-minute civilian requirements scenario for engineering discussion.

<img src="assets/civil-k01-timeline.svg" width="100%" alt="Civil K-01 requirements timeline with six phases">

[Recorded digital session](https://tmc.stasysos.eu/lab) · [Civil K-01 briefing](docs/CIVIL_K01_PRE_READ.md)

## Technical due diligence

**[Component inputs, outputs and concrete data examples](docs/COMPONENT_IO_FORMATS.md)** — functional I/O register, strict offline data schema and parseable examples for every portfolio technology. [Product interface qualification](docs/PRODUCT_INTERFACE_QUALIFICATION.md) gives build-specific acceptance requirements and the [30 November offline verification register](docs/PRODUCT_INTERFACE_QUALIFICATION.md#offline-interface-verification--30-november-2026), including source-bound tests, negative findings and merge status. The [second-cycle update](docs/PRODUCT_INTERFACE_QUALIFICATION.md#second-cycle-offline-verification--30-november-2026) adds historical format lineage, implemented file/record reader checks and remaining compatibility gates. [Third-cycle results](docs/PRODUCT_INTERFACE_QUALIFICATION.md#third-cycle-offline-verification--30-november-2026) records additional qualified passive formats and their exact integration gates. [Fourth-cycle results](docs/PRODUCT_INTERFACE_QUALIFICATION.md#fourth-cycle-offline-verification--30-november-2026) distinguishes closed source-bound offline profiles from pending integration and remaining production acceptance.

| Review topic | Documents |
|:--|:--|
| Engineering fit | [Integrator decision brief](docs/INTEGRATOR_DECISION_BRIEF.md) · [Engineering FAQ](docs/ENGINEERING_FAQ.md) |
| Scientific foundation | [Computational principles](docs/COMPUTATIONAL_PRINCIPLES.md) |
| Evidence | [Evidence matrix](docs/INTEGRATED_EVIDENCE_MATRIX.md) · [Embedded stack evidence — 14 December 2026](docs/EMBEDDED_STACK_EVIDENCE_20261214.md) · [Related research scope](docs/RELATED_EVIDENCE_SCOPE.md) |
| Mathematical formalization | [LMA Lean verification](docs/LMA_LEAN_VERIFICATION.md) |
| Independent assessment | [Proposed controlled evaluation protocol](docs/BLACKBOX_EVALUATION_PROTOCOL.md) |
| Development and acceptance | [Qualification status](docs/STATUS_AND_DISCLOSURE.md) |
| Evidence access and IP | [Access policy](docs/EVIDENCE_ACCESS_AND_IP.md) · [Rights and restrictions](LEGAL.md) |

**Evaluation path:** select the technology and use case, agree on a civilian non-actuating demonstration, specify comparable acceptance criteria and review the observed results. Protected evidence access and licensing are arranged separately.

**Development status:** the portfolio includes hardware-tested mechanisms and digital research/proof-of-concept lines. Each retains its individual qualification scope; combined deployment, platform acceptance and applicable certification require separate validation.

<p align="center"><strong>STASYS · PROPRIETARY COMPUTATION · MEASURABLE EVIDENCE</strong></p>
<sub>Public technology portfolio and integration due diligence · Morphic Navigation update: 3 December 2026 · LMA verification summary: 14 December 2026 · Embedded stack evidence: 14 December 2026</sub>
