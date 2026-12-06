# LMA — formal verification status

**Owner-reported mathematical verification · 6 December 2026**

LMA is undergoing formal mathematical verification using Lean, a general-purpose proof assistant. The following aggregate results describe the owner's internal verification, without disclosing proprietary mathematical or technical content.

| Verification item | Result |
|:--|:--|
| Proof assistant | Lean 4.14.0 |
| Clean kernel verification | PASS |
| Checked theorem declarations | 2,102 |
| Archive integrity verification | PASS |
| Axiom dependency audit | PASS — standard Lean axioms only; no custom axioms or `sorryAx` in the audited declarations |

Only declarations included in the completed audit are counted. The count includes supporting results; it is not a count of independent laws, discoveries or claims of novelty.

## Verification method and limits

The owner rebuilds the audited proofs and checks their axiom dependencies against a fixed private archive, with integrity checks on archived materials. The reported results are internally reproducible by the owner; independent reproduction is not available from this public repository.

Formal proof checking establishes the stated propositions under their formal assumptions. It does not by itself establish the validity of all modelling assumptions, correctness of an entire software implementation, operational performance, safety certification, commercial readiness or scientific priority. The overall research programme remains in progress.

## Intellectual property

This page contains only aggregate verification status. All mathematical definitions, theorem statements, proofs, algorithms, internal architecture, research records and private source provenance remain confidential. No access, licence or other IP rights are granted. Any further disclosure requires separate explicit written authorization and IP review.

[Русская версия](LMA_LEAN_VERIFICATION_RU.md) · [Evidence access and IP](EVIDENCE_ACCESS_AND_IP.md)
