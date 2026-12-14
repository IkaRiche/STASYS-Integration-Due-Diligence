# Embedded stack evidence — 14 December 2026

**Three STASYS components. One STM32F411. Bit-identical host/hardware behaviour.**

On 14 December 2026, the STASYS embedded stack — mission conduct (TMC),
navigation (MREF) and independent command assurance (DRC) — was exercised
together on a single STM32F411 microcontroller in a diagnostic composition,
including a simulated navigation mission with obstacle bypass and return.

## Results at a glance

| Test | Result |
|---|---|
| DRC command assurance, 3 hardware runs (flash / reset / physical power cycle) | **17/17 scenarios, 630/630 reactions, 0 divergence from host** |
| Combined stack diagnostic mission, 3 runs | **24/24 scenarios, 195/195 reactions, 0 divergence** |
| Combined navigation mission (bypass + return, simulated world), 3 runs | **36/36 criteria, 1,062/1,062 reactions, 0 divergence** |
| Foreign UART traffic during stack tests | **103,802 bytes received, 0 passed to the computation** |
| DRC state size / median reaction | **74 bytes / 8.08 µs at 96 MHz** |
| Combined stack state size / median reaction | **3,372 bytes (2.57% of SRAM) / 1.253 ms** |
| 10-minute streaming soak, 115200 baud, 500 frames/s | **300,000/300,000 frames, 0 loss, 0 divergence** |

Causal checks confirmed each component's role in the composition: removing
the mission component removes the proposal; removing navigation removes
conductance; removing command assurance removes the execution pulse while
proposal and conductance remain. A sham intervention left the mission
unchanged. Obstacle and heartbeat-loss cases produced the designed blocked /
recovery responses without motion.

## What this establishes

- **Reproducibility:** identical results across flashing, debugger reset and
  physical power cycle, verified over two independent capture channels.
- **Compactness:** the full three-component composition fits in 3,372 bytes of
  state on a commodity Cortex-M4 microcontroller — no Linux, no camera, no
  cloud dependency in the loop.
- **Separation of authority:** proposal, conductance and permission remain
  distinct, individually testable functions with no execution authority in the
  diagnostic configuration (`exec_authority=0`).
- **Endurance:** a 10-minute, 300,000-frame streaming soak at the baseline
  115200-baud configuration completed with zero frame loss and zero output
  divergence; longer-duration soaks are the next scheduled step.

**Qualification scope:** scoped TRL 4 for the DRC component and for the
three-component composition as a laboratory hardware-in-the-loop
configuration. The navigation mission ran against a simulated world;
platform integration, physical navigation qualification and applicable
certification are separate, defined steps. Internal architecture, source
code and detailed evidence packages remain confidential and are available
under the repository's evidence-access policy.

**STASYS · PROPRIETARY COMPUTATION · MEASURABLE EVIDENCE**
