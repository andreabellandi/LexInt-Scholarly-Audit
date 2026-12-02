# Supplement S3: offline verification of the archived T13 dataset

Technical replication material for *The Contestable Dictionary*. This supplement adds two SPARQL queries and a separate RDF-level checker. It does not replace, modify or rerun the original deployment experiment.

## Inputs and provenance

- Original GraphDB run: `dsh2027-20261202T084017Z-17041`.
- Tested LexO-server revision: `1d139eeafcea2e03966281cbf732da2939b027a7`.
- Original immutable archive: [ZIP at the archived commit](https://github.com/andreabellandi/LexInt-Scholarly-Audit/blob/04a4650ffa91fcd5991f5daf025e351fbcd65e2f/evaluation/runs/dsh2027-20261202T084017Z-17041/dsh2027-lexint-evaluation-dsh2027-20261202T084017Z-17041.zip).
- Original archive SHA-256: `da46edbe4aa56da364cff3d24a39789855ca8925c5fac551e1b0971ade1d5a4e`.
- `graph-valid-v3.trig` and `graph-after.trig`: exported RDF observations from T13, before and after the intentional snapshot fault.
- `expected-v1.ttl`–`expected-v3.ttl`: original independent expected graphs.
- `cq08.rq`, `cq09.rq`, `verify_offline.py`: new supplementary checks. The answer key is coded explicitly in the script. Runtime UUIDs are identified from the frozen archive; expected outcomes and row counts follow the T13 scenario. The oracle is not a prediction of UUIDs on a new run.

## Reproduce

Tested with Python 3.13.5, RDFLib 7.5.0 and pyparsing 3.3.2. Run in a disposable copy because the script writes `offline-results.json`.

```sh
sha256sum -c SHA256SUMS
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python verify_offline.py
```

With the original ZIP downloaded locally, use `python verify_offline.py --archive /path/to/original.zip` instead. This additionally checks the outer checksum and all 196 internal checksums before extracting the frozen inputs. The supplied result JSON records the local-file execution (archive_check_this_execution is null). A separate prior verification checked the original archive. On macOS, use `shasum -a 256 -c SHA256SUMS`.

## Observed results

| Check | Expected | Observed |
| --- | --- | --- |
| CQ8: version-specific semantic decisions | 4 rows | 4 exact |
| CQ9: V3 alternatives, sources, materialization and insertion authorization | 6 rows | 6 exact |
| Answer-set mutation checks | 7 detected | 7 detected |
| Snapshot V1, V2, V3 vs expected | 6, 6, 12 statements | exact |
| V1 to V2 before and after fault | PASS, PASS | PASS, PASS |
| V2 to V3 before and after fault | PASS, FAIL | PASS, FAIL |
| Corrupted V3 | one missing, zero unexpected | one missing, zero unexpected |
| Active graph | unchanged | unchanged |

CQ8 and CQ9 query entry-to-sense targets, not the completeness of every associated sense statement. CQ9 reports documentary sources for the claim, not individual attestation-to-sense entailment. The V3 check is on the archived current version of this run. A and BC are two competing schematic claims; B and C belong to the same adopted claim. No new historical semantic finding or authorial adjudication is asserted.

## Scope

This is a replay of archived explicit RDF using an alternative SPARQL and RDF engine, not a second live GraphDB deployment or a user study. The checker verifies the recorded transitions, their authorized statement deltas and graph differences. It does not certify external identity, tamper-proof storage, distributed concurrency, lexical completeness or the historical truth of the interpretations. The original 13 operational tests, 7 original CQ and 3 comparison counterexamples remain a distinct run. The seven comparator mutations here are supplementary checks, not new GraphDB tests.

The full original deployment can be reproduced with the pinned LexO-server checkout and the original `evaluation/dsh2027/scripts/run-evaluation.sh --mode all` runner in its isolated Docker environment. Do not aim it at production data.

The supplementary queries, checker and technical documentation were prepared with AI assistance; their source and exact results are supplied for independent author review and reproduction.
