# Extended evaluation: longitudinal semantic revision

Recorded run: `dsh2027-20261202T084017Z-17041` (2 December 2026, 08:42:11 UTC). The following is a compact inspection report derived from the recorded results archive, not a substitute for its original machine-readable evidence.

- Software: [LexO-server 1d139ee](https://github.com/andreabellandi/LexO-server/commit/1d139eeafcea2e03966281cbf732da2939b027a7), branch `evaluation/dhq-longitudinal-t13`; recorded clean worktree.
- [Versioned source, scripts, fixtures and oracle](https://github.com/andreabellandi/LexO-server/tree/1d139eeafcea2e03966281cbf732da2939b027a7/evaluation/dsh2027).
- GraphDB 10.8.14, RDF4J 3.7.6, Java 17.0.20.1, Maven 3.9.16, Tomcat 9.0.121; identity assurance DECLARED.
- Original archive filename: `dsh2027-lexint-evaluation-dsh2027-20261202T084017Z-17041.zip`; size 519,368 bytes.
- SHA-256: `da46edbe4aa56da364cff3d24a39789855ca8925c5fac551e1b0971ade1d5a4e`.
- Archive inspection: ZIP CRC checks passed; all 196 entries in SHA256SUMS matched; graph data independently parsed and compared with the three expected Turtle fixtures. [Download the complete original ZIP](./dsh2027-lexint-evaluation-dsh2027-20261202T084017Z-17041.zip).

## Observed results

| Measure | Observed |
|---|---|
| Operational tests T01–T13 | 13 PASSED, 0 FAILED, 0 BLOCKED, 0 NOT_RUN |
| CQ01–CQ07 | 7 EXACT, row counts 2, 2, 2, 2, 6, 1, 3 |
| CE1–CE3 | 3 detected, structural baseline CONFORMS and publication audit FAIL in each case |
| T09 rollback | L0 PASSED, GraphDB PASSED; equal rollback digests; ordinary success HTTP 201 |
| T13 | PASSED, all 34 recorded assertions true |

## T13: observed longitudinal evidence

The alternative two-sense proposal is hypothetical, not a philological determination that the two historical contexts entail distinct senses. The initial proposed single additional sense remains suspended for V2 and V3.

| Observation | Result |
|---|---|
| Frozen V1 and V2 snapshots | 6 explicit triples each; unchanged |
| V3 snapshot and active graph | 12 explicit triples each; identical to independently specified expected-v3.ttl |
| V2→V3 delta | exactly 6 insertions, 0 deletions |
| Suspended proposal | no candidate asserted, zero associated publication operations |
| V3 ledger | 6 operations linked to adopted decision; earlier V2 suspension retained and separate V3 suspension documented |
| Partial plan preview | HTTP 200 READY, partialClaims=true, no side effects; no partial publish attempted in T13 |
| Mixed plan preview and direct publish | HTTP 422 LEXINT_DECISION_NOT_ELIGIBLE; no side effects |
| Historical verification before fault | V1→V2 PASS; V2→V3 PASS |
| Induced fault | one sense-reference triple removed from V3 snapshot (11 triples); active graph stays at 12 |
| Verification after fault | V2→V3 FAIL (missing=1, unexpected=0); V1→V2 PASS |
| Report history | initial PASS retained after later FAIL |

The three SHACL-versus-audit comparison cases are counted separately from the additional deliberately corrupted V3 snapshot in T13. The original seven CQs were re-executed without extending their frozen answer keys; T13 checks the additional longitudinal properties through its own assertions and RDF oracle.

The evidence supports exact, version-specific publication and retrospective audit under the evaluated deployment assumptions. It does not establish historical truth, enforce completeness of linguistic descriptions, or guarantee privileged-storage tamper resistance. The earlier run remains immutable and separately documented.
