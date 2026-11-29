<p align="center"><img src="assets/stasysos-logo-official.png" alt="STASYSOS — official logo" width="500"></p>

<h1 align="center">STASYS — Onboard autonomy and dependable decisions</h1>

<p align="center"><strong>Proprietary computing for civilian autonomous systems</strong><br>Controlled laboratory evidence · Technical-fit evaluation</p>

<p align="center"><a href="README_RU.md">Русская версия</a> · <a href="docs/INTEGRATOR_DECISION_BRIEF.md">Engineering brief</a> · <a href="docs/INTEGRATED_EVIDENCE_MATRIX.md">Evidence register</a></p>

<p align="center"><a href="https://github.com/IkaRiche/STASYS-Integration-Due-Diligence/actions/workflows/validate.yml"><img src="https://github.com/IkaRiche/STASYS-Integration-Due-Diligence/actions/workflows/validate.yml/badge.svg" alt="Documentation integrity workflow"></a></p>

**STASYS is designed to help autonomous equipment make reliable, accountable decisions with limited onboard resources.**

Autonomous equipment must respond to changing conditions, incomplete observations and conflicting information. STASYS is designed to bring mission-state assessment and decision support into a compact onboard computing system, while preserving the vehicle's existing independent safety controls.

For an equipment manufacturer or system integrator, the commercial question is straightforward: **can one computing system deliver the required functionality with less hardware, energy, complexity and operating cost?** This package sets out the existing evidence and the proposed way to evaluate that question.

[Explore the recorded digital demonstration](https://tmc.stasysos.eu/lab) · [Read the engineering brief](docs/INTEGRATOR_DECISION_BRIEF.md) · [Review the proposed evaluation](docs/BLACKBOX_EVALUATION_PROTOCOL.md)

## What this could mean for your platform

| Business objective | Function being evaluated |
|:--|:--|
| A more dependable civil operation | Maintain a coherent mission state when observations or communications degrade; recognize when the available information is insufficient. |
| Lower onboard computing overhead | Consolidate selected perception and decision-support functions at comparable useful accuracy. |
| Protection of equipment and its surroundings | Evaluate obstacle and terrain safety while retaining independent vehicle safety controls. |
| Easier incident investigation | Reconstruct what the system observed, proposed and did, including discrepancies between expected and observed results. |
| More resilient multi-unit systems | Evaluate local cooperation without reliance on a single central decision-maker. |

These are five outcomes of **one system-level integration proposition**. The business case is assessed on the complete configuration, including mass, power, latency, memory, equipment cost and reliability, rather than on an isolated processor benchmark.

## What has already been demonstrated

| Evidence | Observed result | Why it matters |
|:--|:--|:--|
| [Physical command-gate tests](docs/INTEGRATED_EVIDENCE_MATRIX.md#drc--physical-command-path-assurance) | **11 of 11** test-denied messages absent from the captured physical output. | The safety boundary was observed in hardware, not merely in a software log. |
| [Embedded decision timing](docs/TIMING_EVIDENCE.md) | **Approximately 12.5 microseconds** maximum observed for a defined computation on a microcontroller bench; two cold runs produced identical decision traces. | A small processor can execute this particular decision computation with repeatable output in the tested configuration. |
| [Digital mission conduct](docs/MISSION_CONDUCT_EVIDENCE.md) | **1,501 consecutive records** in one continuous digital session; objective retention, refusal under invalid conditions and a later independently observed model consequence. | There is a traceable record of decision behavior over time. |

Separate digital research also covers perception, acquired causal experience, relative-goal navigation and local cooperative behavior. These results have their own evidence boundaries: [integrated evidence matrix](docs/INTEGRATED_EVIDENCE_MATRIX.md) and [related research scope](docs/RELATED_EVIDENCE_SCOPE.md).

The timing above is a local computation measurement, not the response time of an entire vehicle. The 1,501 records are from one digital session, not 1,501 independent missions. The hardware results apply to the tested configurations.

## How it fits into an existing platform

<img src="assets/integration-boundary.svg" width="100%" alt="Conceptual mission-conduct integration boundary: existing observations, proposed intent, independent safety authority, existing controller and verified feedback">

STASYS is intended to work alongside the existing vehicle controller. The mission-conduct core (TMC) evaluates admitted observations and proposes the next bounded mission decision. The independent safety authority decides what may be executed; the existing controller remains responsible for physical movement. Independently observed outcomes provide feedback.

The diagram depicts the proposed mission-conduct responsibility boundary, not a released interface or the complete integrated stack. [Integration interface](docs/INTEGRATION_INTERFACE.md) · [External input/output contract](docs/EXTERNAL_INTERFACE_CONTRACT.md).

## Product development and readiness

| Level | Current status |
|:--|:--|
| Selected individual mechanisms | Controlled digital and physical bench results are documented. |
| [Morphic Navigation](docs/MORPHIC_NAVIGATION_EVIDENCE.md) | Scoped digital proof of concept for civilian mobile robotics; microcontroller porting research in progress. |
| Unified onboard system | One or two modules is a design target. Full system integration and comparative mass, power and cost measurements remain open. |
| Platform acceptance | Compatibility, physical operation, safety qualification and applicable approvals require separate assessment. |

STASYS is at the stage of a structured technical-fit evaluation. The public package is not a certified product release or a completed physical mission demonstration.

## See the civil engineering case

[**Civil K-01**](docs/CIVIL_K01_PRE_READ.md) is an already defined 25-minute civilian mission scenario. It provides a shared reference for discussing requirements and reviewing separately conducted laboratory work.

<img src="assets/civil-k01-timeline.svg" width="100%" alt="Civil K-01 requirements visualization with six scenario phases">

The timeline is a requirements visualization, not proof of a completed flight. The [digital session viewer](https://tmc.stasysos.eu/lab) is a recorded digital demonstration, not a self-service live computation service.

## Technical due diligence

| Reviewer question | Read next |
|:--|:--|
| What is the integration proposition and what needs to be tested? | [Integrator decision brief](docs/INTEGRATOR_DECISION_BRIEF.md) |
| What is the proprietary computational approach? | [Computational principles](docs/COMPUTATIONAL_PRINCIPLES.md) |
| What data goes in and out, and who controls execution? | [Integration interface](docs/INTEGRATION_INTERFACE.md) · [External interface contract](docs/EXTERNAL_INTERFACE_CONTRACT.md) |
| What was measured, and in which configuration? | [Evidence matrix](docs/INTEGRATED_EVIDENCE_MATRIX.md) · [Mission conduct](docs/MISSION_CONDUCT_EVIDENCE.md) · [Timing](docs/TIMING_EVIDENCE.md) |
| How can a reviewer test an actual implementation without receiving source code? | [Proposed controlled black-box evaluation](docs/BLACKBOX_EVALUATION_PROTOCOL.md) |
| What does the platform team need to know? | [Engineering FAQ](docs/ENGINEERING_FAQ.md) · [Qualification status](docs/STATUS_AND_DISCLOSURE.md) |

## The next decision

The next step is a technical-fit discussion: agree on a civilian evaluation scope, a safe non-actuating demonstration and comparable acceptance criteria. A proposed owner-operated assessment allows a reviewer to request observable evidence and matched comparison without requiring transfer of proprietary implementation.

The publicly accessible material consists of evidence summaries, diagrams and proposed interfaces. Access to protected evidence, evaluation arrangements, licensing and commercial terms requires separate agreement. See [evidence access and IP policy](docs/EVIDENCE_ACCESS_AND_IP.md) and [rights and restrictions](LEGAL.md).

<p align="center"><strong>STASYS · PROPRIETARY COMPUTATION · MEASURABLE EVIDENCE · INDEPENDENT SAFETY BOUNDARY</strong></p>

<sub>Public integration and due-diligence overview · 29 November 2026 · <a href="https://github.com/IkaRiche/STASYS-Integration-Due-Diligence/actions/workflows/validate.yml">Documentation integrity checks</a></sub>
