#!/usr/bin/env python3
"""Independent offline checks of the frozen T13 RDF export; never connects to GraphDB."""
import argparse, hashlib, json, zipfile
from collections import Counter
from pathlib import Path
from rdflib import Dataset, Graph, Namespace, URIRef, Literal, RDF, DCTERMS, XSD
from rdflib.compare import isomorphic

ROOT=Path(__file__).resolve().parent
ARCHIVE_SHA='da46edbe4aa56da364cff3d24a39789855ca8925c5fac551e1b0971ade1d5a4e'
GRAPH_SHA={'graph-valid-v3.trig':'26a0ad9d8dee335587460fb001f5b5e9c97e79b44b74dc82249361711f37fab4', 'graph-after.trig':'e3446ac7bcf9113067fd13bb5c4c4d6bc52ddfea80c9aa0ec724bda1a02ab7e2'}
EX=Namespace('https://example.org/dsh2027/'); L=Namespace('https://lexo.ilc.cnr.it/vocabulary/lexical-interpretation#'); P=Namespace('https://ilc.cnr.it/klab/ontology/lexint/publication#'); M=Namespace('https://lexo.ilc.cnr.it/vocabulary/lexint-management#'); G=Namespace('https://lexo.ilc.cnr.it/graphs/lexical/'); ON=Namespace('http://www.w3.org/ns/lemon/ontolex#'); ID=Namespace('https://lexo.ilc.cnr.it/id/lexint/')
RECORDS=G['lexint/records']; AUDIT=G['lexint/audit']; ACTIVE=G['lexica/it']; SNAP=lambda n:G[f'lexint/snapshots/it/v{n:06d}']
# Runtime identifiers are pinned to this specific run; their semantics and row
# counts come from the frozen T13 protocol, not the SPARQL result. The UUIDs
# were identified in the archived RDF. They are not predictions for a new run.
A=ID['claim/bff131a2-b26b-4948-8d97-b7dc4b215ccc']; BC=ID['claim/0e9fdf2b-ce24-4fe6-9f8f-2ae59f2d0821']
DA2=ID['decision/4a6c6c4e-f0aa-4c38-b860-e9d64714e543']; DA3=ID['decision/b011aa01-f608-462d-91cc-3b04db9c773e']; DBC=ID['decision/c0f7c254-88a1-45bb-a907-1341ffa95129']
DESC_A=Literal('Contrasted sources do not necessarily imply distinct senses'); DESC_BC=Literal('Hypothetical alternative two-sense analysis; no historical truth claim')
SOURCES=[URIRef('https://www.cdec.it/formazione/percorsi/per-la-storia-della-shoah/i-testi-programmatici-del-razzismo-e-dellantisemitismo-fascista/'),URIRef('https://www.senato.it/istituzione/la-costituzione/principi-fondamentali/articolo-3')]
SENSES=[EX['senseCandidate'+x] for x in 'ABC']
EXPECTED8=[(Literal('v000002'),A,DESC_A,DA2,L.suspended,SENSES[0]),(Literal('v000003'),A,DESC_A,DA3,L.suspended,SENSES[0])]+[(Literal('v000003'),BC,DESC_BC,DBC,L.adopted,s) for s in SENSES[1:]]
EXPECTED9=[(Literal('v000003'),c,d,out,s,src,Literal(mat),Literal(mat)) for c,d,out,s,mat in [(A,DA3,L.suspended,SENSES[0],False),(BC,DBC,L.adopted,SENSES[1],True),(BC,DBC,L.adopted,SENSES[2],True)] for src in SOURCES]

def sha(b): return hashlib.sha256(b).hexdigest()
def require(cond,msg):
    if not cond: raise AssertionError(msg)
def read_inputs(archive):
    if not archive:
        return {f:(ROOT/f).read_bytes() for f in [*GRAPH_SHA,*(f'expected-v{i}.ttl' for i in range(1,4))]},None
    data=Path(archive).read_bytes();require(sha(data)==ARCHIVE_SHA,'outer archive SHA-256 mismatch')
    with zipfile.ZipFile(archive) as z:
        names=z.namelist();prefix=names[0].split('/')[0]+'/';checks=z.read(prefix+'SHA256SUMS').decode().splitlines(); checked=set()
        for row in checks:
            digest,name=row.split(maxsplit=1);name=name.removeprefix('*').removeprefix('./');require(sha(z.read(prefix+name))==digest,f'bad checksum: {name}');checked.add(prefix+name)
        require(len(checked)==196,'unexpected checksum count');require(set(names)-{prefix+'SHA256SUMS'}==checked,'unlisted ZIP entries')
        files={f:z.read(next(n for n in names if n.endswith('/T13/longitudinal-semantic-revision/'+f))) for f in GRAPH_SHA}
        files.update({f'expected-v{i}.ttl':z.read(prefix+f'evaluation/fixtures/expected-v{i}.ttl') for i in range(1,4)})
    return files,{'archive_sha256':ARCHIVE_SHA,'internal_checksums':len(checked),'status':'PASS'}
def getds(data):
    d=Dataset();d.parse(data=data,format='trig');return d

def row_json(row,vars):
    return {str(k):({'type':'uri','value':str(v)} if isinstance(v,URIRef) else {'type':'literal','value':str(v),'datatype':str(v.datatype or XSD.string),**({'xml:lang':v.language} if v.language else {})}) for k,v in zip(vars,row)}
def verify_queries(d):
    results={}
    for number,exp in [(8,EXPECTED8),(9,EXPECTED9)]:
        q=d.query((ROOT/f'cq{number:02d}.rq').read_text());obs=[tuple(r) for r in q];e=Counter(exp);o=Counter(obs)
        require(o==e,f'CQ{number}: missing {e-o}; unexpected {o-e}')
        # A duplicate, a missing row, and a substituted value must all fail.
        changed=list(obs[0]); changed[0]=Literal('v999999')
        mutations={'missing_row':obs[1:],'duplicate_row':obs+[obs[0]],'wrong_version':[tuple(changed)]+obs[1:]}
        if number==9:
            changed=list(obs[0]);changed[-2]=Literal(not bool(changed[-2].toPython()));mutations['wrong_materialization']=[tuple(changed)]+obs[1:]
        tests={n:Counter(rows)!=e for n,rows in mutations.items()};require(all(tests.values()),'comparator metatest failed')
        results[f'CQ{number}']={'status':'EXACT','expected_rows':len(exp),'observed_rows':len(obs),'missing_rows':0,'unexpected_rows':0,'variables':[str(v) for v in q.vars],'expected':[row_json(r,q.vars) for r in exp],'observed':[row_json(r,q.vars) for r in obs],'mutation_checks':tests}
    return results

def audit_transition(d,v,w):
    r=d.graph(RECORDS);a=d.graph(AUDIT);src=set(d.graph(SNAP(v)));dst=set(d.graph(SNAP(w)));versions={str(code):s for s,code in a.subject_objects(M.versionCode)}
    sv,tv=versions[f'v{v:06d}'],versions[f'v{w:06d}'];pubs=[p for p in a.subjects(P.targetVersion,tv) if (p,P.sourceVersion,sv) in a and (p,RDF.type,P.Publication) in a];require(len(pubs)==1,'publication missing or ambiguous')
    insert,delete=set(),set();operations=list(a.objects(pubs[0],P.hasOperation))
    for op in operations:
        targets=list(a.objects(op,P.targetAssertion));decisions=list(a.objects(op,P.authorizedBy));require(len(targets)==len(decisions)==1,'ambiguous operation');t,dec=targets[0],decisions[0]
        components=[list(r.objects(t,p)) for p in [RDF.subject,RDF.predicate,RDF.object]];require(all(len(x)==1 for x in components),'incomplete target');triple=tuple(x[0] for x in components)
        claims=list(r.objects(dec,L.concernsClaim));require(len(claims)==1 and (claims[0],L.targetAssertion,t) in r,'wrong target/claim');require((dec,L.appliesToVersion,tv) in r,'wrong version')
        is_insert=(op,RDF.type,P.Insertion) in a;is_delete=(op,RDF.type,P.Deletion) in a;require(is_insert!=is_delete,'ambiguous operation type');outcomes=set(r.objects(dec,L.decisionOutcome));require(len(outcomes)==1,'ambiguous outcome');require(outcomes=={L.adopted} if is_insert else bool(outcomes&{L.rejected,L.replaced}),'ineligible decision')
        from rdflib.namespace import PROV
        require(any(r.objects(dec,PROV.endedAtTime)),'not finalized')
        op_set=insert if is_insert else delete;require(triple not in op_set,'duplicate operation');op_set.add(triple)
    require(delete<=src and not insert&src and not insert&delete,'inadmissible delta');expected=(src-delete)|insert;missing=expected-dst;unexpected=dst-expected
    return {'outcome':'PASS' if not missing and not unexpected else 'FAIL','insertions':len(insert),'deletions':len(delete),'missing_count':len(missing),'unexpected_count':len(unexpected),'missing':[list(map(str,t)) for t in sorted(missing)],'unexpected':[list(map(str,t)) for t in sorted(unexpected)]}

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--archive',type=Path,help='original frozen public ZIP (optional)');args=ap.parse_args();files,archive=read_inputs(args.archive)
    for name,digest in GRAPH_SHA.items():require(sha(files[name])==digest,'graph SHA mismatch: '+name)
    valid,after=(getds(files[n]) for n in GRAPH_SHA)
    checks={}
    for i in range(1,4):
        exp=Graph().parse(data=files[f'expected-v{i}.ttl'],format='turtle');g=valid.graph(SNAP(i));require(isomorphic(exp,g),f'V{i} oracle mismatch');checks[f'V{i}']={'expected':len(exp),'observed':len(g),'exact':True}
    require(isomorphic(valid.graph(ACTIVE),valid.graph(SNAP(3))),'valid active differs');require(isomorphic(after.graph(ACTIVE),valid.graph(ACTIVE)),'active affected by snapshot fault');require(len(valid.default_context)==len(after.default_context)==0,'default graph not empty')
    audits={k:audit_transition(ds,v,w) for k,ds,v,w in [('valid_V1_V2',valid,1,2),('valid_V2_V3',valid,2,3),('after_V1_V2',after,1,2),('after_V2_V3',after,2,3)]}
    expected=[('PASS',1,1,0,0),('PASS',6,0,0,0),('PASS',1,1,0,0),('FAIL',6,0,1,0)]
    for result,exp in zip(audits.values(),expected): require(tuple(result[k] for k in ('outcome','insertions','deletions','missing_count','unexpected_count'))==exp,'audit mismatch')
    report={'scope':'Offline replay of archived T13 explicit RDF (RDFLib); no REST/GraphDB execution','run_id':'dsh2027-20261202T084017Z-17041','archive_check_this_execution':archive,'graph_sha256':GRAPH_SHA,'snapshots':checks,'active_unchanged_after_fault':True,'default_graph_empty':True,'audits':audits,'competency_questions':verify_queries(valid)}
    path=ROOT/'offline-results.json';path.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n');print(json.dumps({**report,'competency_questions':{k:{kk:vv for kk,vv in v.items() if kk not in ('observed','expected')} for k,v in report['competency_questions'].items()}},indent=2,ensure_ascii=False))
if __name__=='__main__':main()
