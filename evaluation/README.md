# Technical evaluation package

This directory contains the **corrected, immutable evaluation archive** (recorded experimental run):

[`dsh2027-lexint-evaluation-dsh2027-corrected-20261121-77d2c3e.zip`](./dsh2027-lexint-evaluation-dsh2027-corrected-20261121-77d2c3e.zip)

- **Evaluation run:** `dsh2027-corrected-20261121-77d2c3e`
- **Date:** 21 November 2026
- **Software commit:** [LexO-server `77d2c3e`](https://github.com/andreabellandi/LexO-server/commit/77d2c3e93b96a4ac0a4f2e6f98f9c40e781079ad)
- **Original archive size:** 507,734 bytes
- **Contents:** RDF fixtures and snapshots, expected answers (oracle), T01–T12 case definitions and results, CQ01–CQ07 queries and result sets, CE01–CE03 counterexamples, GraphDB rollback traces and audit evidence, checksums, scripts and instructions.

**Archive available:** The original binary ZIP is present in this directory. Its 507,734-byte content was checked against the recorded SHA-256 checksum on 2 December 2026: `fc03584abb2086ec7a28943d72b0e44c4b25f26c6fb51f3cd2924a804d166683`.

**Available for immediate inspection:** the original run's four compact result reports are published in [`results/`](./results/): [`summary.json`](./results/summary.json), [`tests.csv`](./results/tests.csv), [`cq-results.csv`](./results/cq-results.csv), and [`comparison.csv`](./results/comparison.csv). They show the observed test outcomes, but they are not a substitute for the complete archive of traces and snapshots. A source-tree copy is **not** interchangeable with this archive, because the archive also contains the results and traces generated during the experiment.

The public versioned [LexO-server evaluation source tree](https://github.com/andreabellandi/LexO-server/tree/77d2c3e93b96a4ac0a4f2e6f98f9c40e781079ad/evaluation/dsh2027) provides the experiment's scripts, fixtures, queries, test cases, and oracle definitions.

## How to inspect and reproduce the recorded run

1. Download the corrected ZIP above and verify its SHA-256 checksum before extracting it.
2. Unzip the archive; open `evaluation/README.md` for execution instructions and `docs/HANDOFF.md` for implementation notes.
3. Inspect the `results/<run-id>/` folder: `tests.csv`, `cq-results.csv`, `comparison.csv`, and `summary.json`.
4. Compare the output RDF graphs against the frozen `expected-v1.ttl` and `expected-v2.ttl` fixtures.
5. Use the scripts and isolated test environment if you want to reproduce the run rather than merely inspect the archived observations.

The [scholarly demonstrator](../index.html) is designed for nontechnical readers and does not run tests live. It shows the implications of the same experiment for scholarly interpretation and editorial accountability.

## Archive preservation

Keep this recorded archive unchanged. A subsequent experimental run must have a distinct run identifier, archive and checksum. The older baseline is not interchangeable with the corrected run: its T09 evidence was limited to the MemoryStore layer and its competency-question comparator was permissive. The corrected run includes GraphDB rollback evidence and exact typed, multiplicity-preserving RDF answer comparison. See the [versioned evaluation instructions](https://github.com/andreabellandi/LexO-server/tree/77d2c3e93b96a4ac0a4f2e6f98f9c40e781079ad/evaluation/dsh2027) and the [baseline record](https://github.com/andreabellandi/LexO-server/blob/77d2c3e93b96a4ac0a4f2e6f98f9c40e781079ad/evaluation/dsh2027/baseline-reference.json).

## Extended evaluation (2 December 2026)

The extended run repeats all twelve original tests and adds T13 (longitudinal semantic revision), with 13/13 operational tests, 7/7 exact competency questions and 3/3 comparison counterexamples detected. See the [run report and full archive](./runs/dsh2027-20261202T084017Z-17041/README.md) or [download the original ZIP](./runs/dsh2027-20261202T084017Z-17041/dsh2027-lexint-evaluation-dsh2027-20261202T084017Z-17041.zip). The original November run remains unchanged.

## Supplement S4: live evaluation on an existing lexical resource (3 December 2026)

[LiLa T14-LILA: report, source attribution and complete archive](./supplements/s4-lila-live-20261203/README.md). A simulated revision of the published RDF description of Latin *rōdō* exercised nine cases and 53 assertions in a dedicated GraphDB/LexO-server stack. The original runs and counts remain unchanged.

## Manuscript technical notes and supplementary listing

The full technical appendix is preserved in [English](./manuscript-technical-notes-en.md) and [Italian](./manuscript-technical-notes-it.md), including implementation details, requirements-to-test mapping, archived runs, checksums and detailed results. These notes describe existing evidence, not a new experimental run.

[Supplement S2 — representational example](./supplements/s2-representational-example/README.md) contains Listing S2.1 as Turtle. See also the [S1 demonstrator](https://andreabellandi.github.io/LexInt-Scholarly-Audit/), [S3 offline checks](./supplements/s3-offline-t13-20261202/) and [S4 LiLa experiment](./supplements/s4-lila-live-20261203/). The [3 December replication](./runs/dsh2027-20261203T110225Z-28940/) is separate from the 2 December run. All original archives remain unchanged.
