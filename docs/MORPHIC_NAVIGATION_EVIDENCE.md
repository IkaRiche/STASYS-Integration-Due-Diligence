# STASYS Morphic Navigation / MREF-MCU — embedded navigation core

**External product evidence brief · updated 3 December 2026**

**Status: compact MCU prototype demonstrated on physical STM32F411 hardware; digital 3D and bounded embedded HIL evidence available.**

Relative-goal navigation without GNSS input, for evaluation as a proprietary STASYS capability in civilian mobile robotics. The intended product helps a platform continue toward an initially specified relative destination when absolute satellite positioning is unavailable, subject to sufficient valid local observations. It is a distinct product development line in the STASYS portfolio, also relevant to combined integration, not a released standalone firmware package or a separately agreed commercial offer.

## 1. Product and generation distinction

Morphic Navigation is the product line for autonomous 3D relative-goal navigation in civilian mobile robotics. The original MREF research established bounded planar and three-dimensional digital behavior and was not designed around the F411 resource budget. MREF-MCU is a subsequent, dedicated embedded development generation, not merely a claim that the original implementation fits on an MCU.

The embedded prototype has demonstrated compact operation on a physical STM32F411, with local navigation behavior and visual-observation handling studied in defined laboratory configurations. Its commercial proposition is a small navigation computing footprint, a separate sensor front end and integration alongside the customer's existing physical controller and independent safety authority. Primary image recognition is outside the measured navigation-core budget.

## 2. Original MREF digital foundation

In controlled digital experiments, the native computational substrate acquired a relative destination relation and subsequently reached the original predefined arrival zone without GNSS input or absolute world coordinates being supplied to its native decision path. Independent laboratory observation established the actual outcome. The initial information included both direction and magnitude; admitted local motion and actual own-action effects remained necessary. The external environment's knowledge of the absolute destination and pose was used for evaluation, not as a native decision input.

This is a bounded digital existence result. It is not a demonstration of navigation from no information, an absolute position estimator, or a physical GNSS outage test.

## 3. Evidence register — original digital generation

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

## 4. Proposed external integration boundary

| Responsibility | Candidate interface |
|:--|:--|
| Initial task | Relative destination relation, including direction and magnitude; independently specified arrival zone |
| Continuing observations | Qualified local displacement and orientation changes, actual own-action effects, availability and error information |
| Navigation computation | Native acquired-state continuation toward the assigned zone under admitted observations |
| External output | Bounded non-actuating continuation proposal, hold or refusal with qualification status; final data contract remains to be agreed |
| Physical execution | Existing independent safety authority, stabilization and vehicle controller |
| Outcome verification | Independent measurement of motion, arrival, holds and failure behavior |

This is a proposed responsibility boundary, not a released ABI, autopilot or actuator command protocol. The host must not supply a secretly computed route or the evaluator's success result to the native decision path. An unavailable required observation must not silently be replaced with an assumed valid value. Tested missing-channel refusal is a computational qualification result, not evidence of a physically safe stop, return or landing.

## 5. MREF-MCU — measured embedded evidence

The dedicated embedded generation has run on a physical STM32F411CE. The following figures are selected, sanitized results of owner-operated experiments, current through 3 December 2026. They refer to separate firmware configurations and must not be added together as proof of simultaneous full product capability. HIL means hardware-in-the-loop: the computation executes on the physical MCU, while the host represents the environment, instruments and physical execution.

| Public evidence ID | Observed result | Qualification scope |
|:--|:--|:--|
| MN-E05 | Integrated laboratory image: **19,655 loaded bytes (19.2 KiB)**; **4,608 bytes** observed stack watermark | One experimental build; loaded image is not the complete system memory or a production Flash measurement |
| MN-E06 | **1,496 recorded input/output exchanges** in one integrated MCU benchmark session; no observed misses of the 5 ms exchange deadline | Recorded-observation processing across the selected functions; not a new closed-loop mission or WCET guarantee |
| MN-E07 | Separate closed-loop HIL evaluation on 24 newly generated scenes: **11/24** goal holds without independent safety intervention; 13/24 required intervention | Bounded planar scenarios; protected simulated execution, not flight, operational reliability or general 3D MCU qualification |
| MN-E08 | Physical camera-derived observations processed on the MCU in separate laboratory tests | Image recognition was upstream; positive results in selected poses and a retained negative boundary result; not full onboard vision |

The integrated laboratory image demonstrates a compact computing footprint. Stack, upstream perception, physical platform control and independent safety infrastructure are accounted for separately. No power, field reliability or system-level hardware cost saving has been measured by these figures.

### Comparative evidence

A purpose-built conventional implementation used fewer resources for the matched recorded-observation subset. A separate bounded closed-loop HIL comparator held the goal without safety intervention in 12/24 scenes; seven required intervention and five remained unfinished. These comparisons do not establish whole-product equivalence or superiority in either direction. A ready-made commercial counterpart under the same complete functional and hardware constraints was not identified in the targeted search; this does not prove that a conventional counterpart is impossible.

The original digital 3D results and the later embedded results are distinct evidence tracks. A single qualified build simultaneously demonstrating the complete historical functional union has not been established. Source code, firmware, raw traces and private implementation details remain under the rights-holder's evidence and IP policy.

### Portfolio integration opportunity

MREF-MCU, TMC and Morphic Vision address complementary spatial computation, mission continuity and local perception responsibilities. Their potential combination is an integration opportunity; it is not presented as an already qualified common product.

## 6. Remaining qualification

| Qualification item | Standing |
|:--|:--|
| Bounded digital planar and 3D relative-goal continuation | Established within registered conditions |
| Bounded single-sphere interaction and modeled observation envelope | Scoped positive evidence; broader interface and sensor qualification open |
| Sensor suite and minimum initial information | Minimum sufficient joint configuration not established |
| Poor or absent useful optical visibility; single/combined instrument degradation and failures | Prospective qualification |
| Ground, airborne and submerged environment-specific dynamics | Prospective qualification; free-space digital evidence is not an environment-specific physical result |
| Compact STM32 implementation | Physical F411 laboratory execution and measured build-specific image/stack figures established; complete product memory, timing and power budgets remain separate |
| Complete 3D functionality in one MCU build | Original digital 3D foundation established; full embedded functional union not qualified |
| Physical platform integration and independently observed pilot | Not executed or certified |

Candidate observation sources for future civilian studies include inertial sensing, optical observations where available, and environment-appropriate pressure, air-flow or water-motion measurements. This is not a mandatory or sufficient equipment list. The viable sensor configuration and operating limits must be established by separate qualification, including loss of observations and uncertainty.

## 7. Controlled evaluation proposal

A non-actuating technical review may be agreed under the existing [black-box evaluation protocol](BLACKBOX_EVALUATION_PROTOCOL.md). The partner can assess the declared digital and embedded laboratory domains, select permitted non-actuating review conditions, observe independently measured outcomes and compare a matched reference using the same information, acceptance criteria and resource accounting. The source build remains owner-operated. An integration pilot requires a separately agreed platform/safety boundary, observable success and refusal criteria, sensor assumptions and complete resource measurements. No such partner pilot is represented as completed.

This evidence record does not certify a full STASYS deployment, GNSS interference resilience, a production navigation product, physical mission performance or a general navigation guarantee.

[Integrated evidence matrix](INTEGRATED_EVIDENCE_MATRIX.md) · [Qualification and disclosure](STATUS_AND_DISCLOSURE.md) · [Evidence/IP policy](EVIDENCE_ACCESS_AND_IP.md) · [Rights](../LEGAL.md)
