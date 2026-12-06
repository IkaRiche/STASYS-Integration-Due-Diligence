# LMA mathematical formalization — Lean verification

**Owner-controlled mathematical research evidence · 6 December 2026**

## Scope

LMA is the mathematical research foundation associated with parts of the STASYS portfolio. This note records a reproducible proof-checking result. It is deliberately separate from evidence about executable products, hardware or integrated autonomy.

**Latest owner archive revision:** [`33746f24bb70abeff5b37272ed4ea0f7a5cbbccb`](https://github.com/IkaRiche/LMA/commit/33746f24bb70abeff5b37272ed4ea0f7a5cbbccb) in the private [LMA repository](https://github.com/IkaRiche/LMA). The repository remains access-controlled.

## Verification record

- Lean version: **4.14.0**.
- Mathlib dependency: pinned v4.14.0 source revision `4bbdccd9c5f862bf90ff12f0a9e2c8be032b9a84`.
- Full local entrypoint: `tools/verify_local.sh`.
- Registry validation: **PASS** — 96 records, 40 source entries and 11 qualified historical records.
- Archive integrity: **PASS** — 1,464 SHA256 manifest entries verified.
- Clean Lean kernel audit: **PASS** — 2,102 theorem declarations compiled and compared with theorem-specific axiom audit records.
- Monograph integrity: **PASS** — 631 proof-linked claims and 30 deterministic SVG figures verified separately.

The 2,102 total includes the initial composition fragment, historical replay and audited stages 001–032 and 034–038. It is a count of checked theorem declarations, not a count of independent laws, discoveries or novelty claims.

## Latest consolidated stages

| Stage | Checked declarations | Scope |
|:--|--:|:--|
| 034 | 111 | Source-bound contextual membership and ownership projections |
| 035 | 30 | Candidate grammar/expression distinction and static/dynamic closure constraints |
| 036 | 19 | Candidate typed role/void contracts and lower-level negative controls |
| 037 | 75 | Candidate endogenous dynamics, organism-indexed history and scoped recovery guards |
| 038 | 32 | Candidate multi-level hierarchy and cross-scale ownership/history invariants |
| **Total added** | **267** | Stages 034–038 |

Stage 033 is retained as a supporting snapshot with 170 syntactic theorem declarations, but it has no consolidated theorem-specific axiom/source audit and is therefore **excluded** from the checked total.

## Axiom and proof-integrity profile

For the 267 declarations in Stages 034–038, the theorem-specific Lean audit reports:

- 82 declarations with no axiom dependencies;
- 72 using `propext` only;
- 42 using `propext` and `Quot.sound`;
- 71 using `propext`, `Quot.sound` and `Classical.choice`.

These are standard Lean/Mathlib axioms. No custom axiom or `sorryAx` appears in the audit records. The new stages also pass source scans for `sorry`, `admit` and `native_decide`, with no Lean warnings or compilation errors. The full archive verifier restricts recorded dependencies to this standard axiom set.

## Interpretation and limits

- The latest stages formalize source-bound projections and candidate mathematical contracts under explicit assumptions. Candidate results are not silently promoted to native runtime facts.
- The latest multi-level hierarchy remains a candidate model. The pinned native source snapshot does not establish a general native hierarchy-composition operator or a complete higher-order transition.
- The supporting-only Stage 033 declarations are not included in the 2,102 count.
- This verification does not establish deployed runtime behavior, hardware performance, safety certification, product readiness, end-to-end integration or global scientific novelty.
- No prior scoped scientific standing is changed by the theorem count. No new canonical law or independent priority claim is made.

## Access and intellectual property

This public note is a sanitized verification summary. The underlying LMA repository, source snapshots, proof files and detailed research records remain private and owner-controlled. This page grants no source access, license or right to reproduce or commercialize the technology. Any further technical access requires separate written authorization and IP review.
