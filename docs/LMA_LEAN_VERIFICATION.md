# LMA — formal verification and technical due diligence

**Owner-reported mathematical verification · updated 14 December 2026**

Lomidze Morphological Algebra (LMA) is undergoing formal mathematical verification using Lean, a general-purpose proof assistant. This public report provides quantitative evidence of the scale and rigor of the internal verification programme without disclosing proprietary mathematical content.

## Verification scorecard

| Verification item | Result |
|:--|:--|
| Proof assistant | Lean 4.14.0 |
| Clean kernel verification | PASS |
| Checked declarations, frozen Stages 001–048 | 2,727 |
| Total listed audited declarations incl. separately tracked candidates | 3,156 |
| Latest integration audit (Stages 045–048 freshly checked) | 113 PASS |
| Separately rebuilt audit groups | 39 |
| SHA256 manifest entries checked | 1,464 |
| Theorem declarations with no axiom dependencies | 435 |
| Theorem declarations with permitted standard axiom dependencies | 1,667 |
| Declarations with non-permitted axiom dependencies | 0 |
| Recorded axiom dependency comparison | PASS |
| Compiler warnings or errors in the completed clean audit | 0 |

These are results of the completed owner-operated audit. Only audited declarations are counted. The total includes supporting results and historical verification work; distinct names do not imply independent mathematical discoveries or distinct fundamental laws. There is no claim of complete coverage of the theory.

## Axiom dependency profile (6 December 2026 snapshot, 2,102 declarations)

The archived audit records for that snapshot were parsed on 6 December 2026 to obtain the following mutually exclusive counts. These standard Lean axioms are logical foundations of the proof assistant, not additional proprietary postulates introduced to bypass proof obligations.

| Exact dependency set | Checked declarations |
|:--|--:|
| None | 435 |
| `propext` | 538 |
| `Quot.sound` | 6 |
| `Classical.choice` | 6 |
| `propext`, `Quot.sound` | 652 |
| `propext`, `Classical.choice` | 9 |
| `propext`, `Quot.sound`, `Classical.choice` | 456 |
| **Total** | **2,102** |

No custom axiom or `sorryAx` dependency is present in the audited declarations. This dependency check does not imply that individual theorem statements have no hypotheses.

## Verification methodology

1. **Freeze the evidence.** The private mathematical archive and applicable dependencies are version-bound. Integrity checks reject mismatched archived content.
2. **Control the toolchain.** The verifier checks the expected Lean version and pinned mathematical-library dependencies.
3. **Rebuild.** Each audit group is rebuilt from its mathematical sources in an isolated temporary build directory. Required local imports are compiled rather than relying on pre-existing local proof artifacts. The pinned external library is used as a dependency.
4. **Check the kernel and dependencies.** Lean elaborates and checks the proofs. A theorem-specific axiom report is generated for every audited declaration. The verifier rejects non-permitted dependencies, duplicate names within an audit group, count mismatches, and differences from the archived dependency records.
5. **Fail closed.** Compilation errors, compiler warnings, integrity mismatches and invalid audit results fail the verification. The reported aggregate is drawn from completed audit groups, not from a source-code search for theorem keywords.

This methodology supports internal reproducibility and traceability. The public repository does not contain the proof corpus and cannot independently reproduce these results.

## Proposed independent assessment (subject to approval)

A qualified reviewer may request a separately authorized, controlled evaluation. The following is a proposed protocol, not an already completed independent audit or an offer of unrestricted access:

| Review objective | Proposed evidence |
|:--|:--|
| Verify evidence identity | Fix the scope and an opaque snapshot commitment before review; retain custody records |
| Verify the aggregate count | Observe a complete owner-operated rebuild and reconciliation of the audit counts |
| Test repeatability | Reviewer selects audit-group or declaration indices after the snapshot is fixed; rerun the selected checks and provide approved redacted results |
| Test failure detection | Observe generic non-proprietary negative controls for invalid proofs and disallowed dependencies |
| Assess mathematical substance | A qualified reviewer may examine specifically approved statements, assumptions and proof obligations only under a separately negotiated restricted review, if permitted by IP review |

An observed rebuild and redacted results increase confidence in the verification process but do not alone prove the scientific relevance of undisclosed statements or establish independent mathematical validation. Assessing the substance of the theory requires access to appropriate mathematical statements and assumptions. Such access is not granted by this public report. No external scientific peer review or independent full proof-corpus verification is claimed.

## Qualification limits

Formal proof checking establishes the stated propositions under their formal assumptions. It does not by itself establish the validity of all modelling assumptions, completeness of the theory, correctness of an entire software implementation, operational performance, safety certification, commercial readiness, patent validity or scientific priority. The overall research programme remains in progress.

## Intellectual property

Only aggregate verification metrics, generic proof-checking methodology and a proposed review procedure are disclosed. Mathematical definitions, theorem statements, proof objects, algorithms, internal architecture, unpublished research, private source provenance and detailed logs remain confidential. No access, licence or other IP rights are granted. Any further disclosure requires separate explicit written authorization and IP review.

[Русская версия](LMA_LEAN_VERIFICATION_RU.md) · [Evidence access and IP](EVIDENCE_ACCESS_AND_IP.md)
