# Full replication of the longitudinal LexInt evaluation

Recorded run: `dsh2027-20261203T110225Z-28940` (3 December 2026, 11:03:55 UTC). Executed by the coding agent from a clean detached checkout of the same LexO-server revision as the 2 December run. This directory preserves the original supplied archive without modification.

- Software: [LexO-server 1d139ee](https://github.com/andreabellandi/LexO-server/commit/1d139eeafcea2e03966281cbf732da2939b027a7).
- GraphDB 10.8.14, RDF4J 3.7.6, Java 17.0.20.1, Maven 3.9.16, Tomcat 9.0.121; identity assurance DECLARED.
- [Complete archive](./dsh2027-lexint-evaluation-dsh2027-20261203T110225Z-28940.zip), 521,642 bytes.
- SHA-256: `ecd715e48665ea5d909fbabe43ede28f199985dd9610ba035ddac16f734fc6da`.
- ZIP CRC checks and 196 internal SHA-256 checksums verified. Manifest: 44 input and 133 output checksums matched; the sizes and CRCs of the 44 archived evaluation inputs also matched the original run.

| Measure | Observed |
|---|---|
| T01–T13 | 13 passed; 0 failed, blocked or not run |
| Test assertions | 121/121 |
| CQ01–CQ07 | 7 exact |
| CE1–CE3 | 3 detected |
| T09 | L0 and GraphDB passed, rollback digests equal |
| T13 | 34/34 assertions passed |
| V1, V2, V3 | 6, 6, 12 statements; exact expected graphs |
| V2→V3 | 6 insertions, 0 deletions |
| Historical audits before fault | PASS, PASS |
| Historical audits after V3 fault | PASS, FAIL (one missing statement, zero unexpected); active graph unchanged |

The archived RDF was separately replayed with RDFLib using the S3 queries and runtime-specific IRI mapping: CQ8 returned four exact bindings; CQ9 returned six. These are offline checks, not additional live GraphDB tests. The full live run was performed by the coding agent, not by an external human evaluator. This repetition demonstrates repeatability of the controlled experiment, not the historical truth of the interpretations or the suitability of the system for arbitrary deployments.

The [original 2 December run](../dsh2027-20261202T084017Z-17041/) and [S3 offline supplement](../../supplements/s3-offline-t13-20261202/) are preserved separately. The original archive is not replaced.

The [machine-readable verification report](./lexint-replication-verification-20261203.json) records the archive checks, observed test results, expected and observed RDF query bindings, runtime IRI mapping, snapshot comparisons and four transition audits. Its checksum is recorded in `SHA256SUMS`. The S3 script and queries were reused with the new run-specific identifiers; the original S3 archive remains unchanged.
