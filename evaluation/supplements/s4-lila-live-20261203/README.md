# Supplement S4: live evaluation on LiLa (T14-LILA)

This supplementary run extends the controlled evaluation of *The Contestable Dictionary* to a published lexical RDF resource. It is separate from the original T1–T13, CQ1–CQ9 and CE1–CE3 experiments, whose archives and counts remain unchanged.

## Recorded run and source

- Run: `lila-s4-20261203T155237Z-31335` (3 December 2026).
- Runtime: [LexO-server 1d139ee](https://github.com/andreabellandi/LexO-server/commit/1d139eeafcea2e03966281cbf732da2939b027a7), GraphDB 10.8.14, RDF4J 3.7.6, Java 17.0.20.1. The experimental harness patch is included; core runtime is unchanged. The environment was dedicated and the identity declared.
- [Complete unmodified live archive](./lexint-lila-s4-live-lila-s4-20261203T155237Z-31335-final.zip) (246,786 bytes). SHA-256: `455cf7ad29c74b17cb9699f8b73baca37bbd20b12b132eca4530dfae308ca9cf`.
- Source: [CIRCSE/EtymologicalDictionaryLatin, BrillEDL.ttl at commit 91fceb5](https://github.com/CIRCSE/EtymologicalDictionaryLatin/blob/91fceb590f6b278609e41d3dc4da8350a2809b34/data/BrillEDL.ttl), Git blob `fd3c662163e70bccb91879f31430dbacd14325f6`. The source and its adapted RDF are licensed [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). See Mambrini and Passarotti (2020), [Representing Etymology in the LiLa Knowledge Base of Linguistic Resources for Latin](https://aclanthology.org/2020.globalex-1.3/). No dictionary prose is included; LiLa and the source authors do not endorse the simulated editorial decisions.

## Scenario

The 39 explicit RDF triples describe six named subjects and two form blank nodes associated with Latin *rōdō* (entry la1405, etymology 718, links 1321/1322 and two reconstructed etymons). A hypothetical editor restricts the published etymological chain to the Proto-Italic–Latin stage while preserving the reconstructed forms and descriptive annotations. Eight deletions and one insertion are explicitly authorized. The independently specified destination has 32 triples. Only a scoped extract is used, not the whole resource. No production or upstream endpoint was modified.

## Recorded results

| Case | Expected and observed result |
| --- | --- |
| SOURCE | 39 statements, two blank nodes; local chain PASS |
| L1 complete plan | HTTP 201; audit PASS; 32 statements, exact graph oracle |
| L2 missing new starting link | Audit FAIL (1 missing, 0 unexpected); chain FAIL |
| L3 stale old membership | Audit FAIL (0 missing, 1 unexpected); chain FAIL |
| L4 same-size wrong label | Audit FAIL (1 missing, 1 unexpected); chain PASS |
| L5 suspended decision | Preview and publish rejected; no mutation |
| L6 wrong version | Preview and publish rejected; no mutation |
| L7 authorized partial plan | HTTP 201; audit PASS; 38 statements; independent chain FAIL |
| CQ_LILA | 9/9 exact typed RDF bindings |

Nine cases and all 53 assertions met their expectations. The positive audit in L7 is an intended finding, not a bug: integrity of an authorized delta does not guarantee its linguistic adequacy. The local chain check is scenario-specific, external to the deployed service, and is not a general lemonEty constraint. The live preview/publish validation path was exercised, but no separate SHACL conformance result is claimed.

## Inspect and reproduce

Download the ZIP and check `SHA256SUMS` here against the archive. Extract into a disposable directory. Inside, start with `results/report.md`, `results/summary.json`, `results/cases.json`, and `harness/README-LIVE.md`. The ZIP preserves the frozen original offline inputs and checker, expected graphs, live HTTP and RDF observations, test scripts and harness patch, query oracle, exact typed bindings, run logs, and checksums. The separate offline checker in `input/` operates on simulated records, not the Java server; its documentation predates this live run. The live harness runs only T14-LILA in a dedicated stack, as documented in its own README.

The original cleanup guard rejected the new Compose project prefix; this occurred after the test. The dedicated containers, volumes and networks were removed and their absence verified; the archived runner corrects the guard. The original run archive is preserved unchanged. This test is not a large-scale benchmark, a user study, or a historical adjudication. It evaluates a hypothetical intervention on authentic RDF. The coding agent executed the live run; AI assistance was used for the supplemental experimental materials.
