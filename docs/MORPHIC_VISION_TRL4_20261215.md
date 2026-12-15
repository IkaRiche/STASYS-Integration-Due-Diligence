# Morphic Vision — scoped TRL 4, 15 December 2026

**TRL 4 achieved — laboratory-validated standalone embedded typed-perception module (internal assessment).**

This assessment uses the [European Innovation Council TRL definitions](https://eic.ec.europa.eu/programme-finder-13_en). It concerns the bounded transformation of admitted typed track observations into non-actuating proposals, not the complete optical pipeline or combined STASYS system.

| Laboratory evidence | Result |
|---|---:|
| Host functional and causal tests | 9/9 |
| Typed MOT17 ground-truth-derived data | 7 sequences, 245 tracks, 6,891 ticks |
| Dataset invariants | 0 violations |
| Physical STM32F411 synthetic comparisons | 31/31 per run, 3 runs |
| UART dataset parity | 6,891/6,891 + 200/200 after physical power cycle |
| Total physical host/MCU comparisons | 7,184/7,184; zero divergence |
| Frozen acceptance criteria | 7/7 PASS SCOPED |
| Module state size | 464 bytes |
| Reaction timing (DWT min/median/max) | 191/212/231 cycles; 1.990/2.208/2.406 µs calculated at configured 96 MHz |

The three synthetic runs cover flash, debugger reset and physical power cycle. Counts are comparisons, not independent reliability samples. Timings are local computation only, not sensor-to-output latency or WCET. Source-owned evidence is retained privately; this is a sanitized summary, not independent certification or an offer of source access.

**Qualification ceiling:** the ground-truth data are not a validated real tracker. Native mathematical-law qualification, live optical recognition, actual tracker noise and ID-switch robustness, combined integration, field operation and safety certification are not established. No execution authority is granted (exec_authority=0).

**Next milestone: TRL 5.** Validate the module with a real observation producer, tracker and typed interface in a representative civilian application environment, under separately frozen end-to-end criteria. No TRL 5 claim today.
