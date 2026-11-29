# STASYS Morphic Navigation — digital proof of concept

**External product evidence brief · 29 November 2026 · Working product name**

**Status: scoped digital PoC established. STM32 porting R&D in progress.**

Relative-goal navigation without GNSS input, for evaluation as a proprietary STASYS capability in civilian mobile robotics. The intended product helps a platform continue toward an initially specified relative destination when absolute satellite positioning is unavailable, subject to sufficient valid local observations. It is a distinct product development line in the STASYS portfolio, also relevant to combined integration, not a released standalone firmware package or a separately agreed commercial offer.

## 1. What is established today

In controlled digital experiments, the native computational substrate acquired a relative destination relation and subsequently reached the original predefined arrival zone without GNSS input or absolute world coordinates being supplied to its native decision path. Independent laboratory observation established the actual outcome. The initial information included both direction and magnitude; admitted local motion and actual own-action effects remained necessary. The external environment's knowledge of the absolute destination and pose was used for evaluation, not as a native decision input.

This is a bounded digital existence result. It is not a demonstration of navigation from no information, an absolute position estimator, or a physical GNSS outage test.

## 2. Evidence register

These are separate, finite experimental matrices. Matched branches share prior acquired experience and must not be counted as independent lives or pooled into a product reliability statistic. Independent mathematical and trace checks were performed within the owner's research program; this is not external certification or third-party physical replication.

| Public evidence ID | Tested capability | Observed outcome | Qualification ceiling |
|:--|:--|:--|:--|
| MN-E01 | Planar movement with varied orientation and qualified local observations | **96/96** registered primary continuations arrived (32 main tasks and 64 matched branches) | Bounded digital planar model |
| MN-E02 | Three-dimensional free-space movement, including noncommuting rotations | **64/64** registered primary continuations arrived (32 main tasks and 32 matched branches) | Bounded digital 3D model; not validated aircraft or underwater dynamics |
| MN-E03 | Single-obstacle variations and matched conventional comparison | **6/6** arrivals in the registered single-sphere class; conventional comparator **4/6** in each of two fixed handedness groups | Restricted geometry and ideal digital receiver; not general obstacle avoidance or full native spatial interface qualification |
| MN-E04 | Bounded observation uncertainty and omitted-channel controls | **4/4** arrivals under the registered positive conditions; **6/6** missing-channel controls produced the expected qualification refusal; **16/16** independent audit checks passed | Modeled observations, not real instrument validation or recovery from arbitrary failure |

The identifiers above index sanitized external claims, not downloadable test data or executable build identifiers. The original frozen reports, source/build identities, test conditions, controls and negative results remain in proprietary evidence custody. An authorized controlled evaluation may bind selected claims to exact owner-held artifacts under the existing [evidence access and IP policy](EVIDENCE_ACCESS_AND_IP.md).

### Fair comparison

For the registered planar and free-space 3D cases, the ordinary vector reference matched the native outcomes, including motion and final range. In the single-sphere comparison, the native candidate arrived in all six registered scenes, whereas the ordinary reference completed four in each fixed handedness group. In those four common successful scenes, the ordinary reference used fewer route intervals. This demonstrates a useful scoped difference in completed outcomes, not overall speed, energy, resource, safety or market-wide superiority. No head-to-head comparison with a commercial navigation product is established.

## 3. Proposed external integration boundary

| Responsibility | Candidate interface |
|:--|:--|
| Initial task | Relative destination relation, including direction and magnitude; independently specified arrival zone |
| Continuing observations | Qualified local displacement and orientation changes, actual own-action effects, availability and error information |
| Navigation computation | Native acquired-state continuation toward the assigned zone under admitted observations |
| External output | Bounded non-actuating continuation proposal, hold or refusal with qualification status; final data contract remains to be agreed |
| Physical execution | Existing independent safety authority, stabilization and vehicle controller |
| Outcome verification | Independent measurement of motion, arrival, holds and failure behavior |

This is a proposed responsibility boundary, not a released ABI, autopilot or actuator command protocol. The host must not supply a secretly computed route or the evaluator's success result to the native decision path. An unavailable required observation must not silently be replaced with an assumed valid value. Tested missing-channel refusal is a computational qualification result, not evidence of a physically safe stop, return or landing.

## 4. Embedded product development

**STM32 porting R&D in progress.** STM32F411-class execution is the intended target; an exact board/part configuration and deployable build remain to be qualified. Mandatory native software constraints: Rust `no_std`, `no_heap`, `no_float`, bounded integer/fixed-point computation and deterministic replay. Work is underway on a compact mathematical representation that preserves the qualified causal behavior. The full operation-closure and resource-feasibility questions are open.

No Morphic Navigation MCU memory footprint, clock-cycle count, latency, worst-case execution time, energy consumption, flight readiness or commercial hardware specification is currently claimed. Hardware measurements for other STASYS components are separate evidence and do not transfer to this product.

## 5. Remaining qualification

| Qualification item | Standing |
|:--|:--|
| Bounded digital planar and 3D relative-goal continuation | Established within registered conditions |
| Bounded single-sphere interaction and modeled observation envelope | Scoped positive evidence; broader interface and sensor qualification open |
| Sensor suite and minimum initial information | Minimum sufficient joint configuration not established |
| Poor or absent useful optical visibility; single/combined instrument degradation and failures | Prospective qualification |
| Ground, airborne and submerged environment-specific dynamics | Prospective qualification; free-space digital evidence is not an environment-specific physical result |
| Compact deterministic STM32 implementation and complete memory/time/power budget | R&D in progress; not qualified |
| Physical platform integration and independently observed pilot | Not executed or certified |

Candidate observation sources for future civilian studies include inertial sensing, optical observations where available, and environment-appropriate pressure, air-flow or water-motion measurements. This is not a mandatory or sufficient equipment list. The viable sensor configuration and operating limits must be established by separate qualification, including loss of observations and uncertainty.

## 6. Controlled evaluation proposal

A non-actuating technical review may be agreed under the existing [black-box evaluation protocol](BLACKBOX_EVALUATION_PROTOCOL.md). The partner can assess the declared digital domain, select permitted challenge conditions, observe independently measured outcomes and compare a matched conventional reference using the same information, acceptance criteria and resource accounting. The source build remains owner-operated. An integration pilot requires a separately agreed platform/safety boundary, observable success and refusal criteria, sensor assumptions and complete resource measurements. No such partner pilot is represented as completed.

This evidence record does not certify a full STASYS deployment, GNSS interference resilience, a production navigation product, physical mission performance or a general navigation guarantee.

[Integrated evidence matrix](INTEGRATED_EVIDENCE_MATRIX.md) · [Qualification and disclosure](STATUS_AND_DISCLOSURE.md) · [Evidence/IP policy](EVIDENCE_ACCESS_AND_IP.md) · [Rights](../LEGAL.md)
