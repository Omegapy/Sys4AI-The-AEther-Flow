from task_ops import *
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
import ontology_standards as st
from ontology_core import load_project,canonical_bytes,sha256
p=load_project(ROOT);ns=p.namespace
query='SELECT ?manuscript ?family WHERE { ?manuscript <'+ns+'manuscript-in-family> ?family } ORDER BY ?manuscript'
r=st.query(ROOT,query,graphs=['asserted']);save(OUT/'standards-root-query.json',r);assert r['complete'] and r['status']=='ok';print('query',flush=True)
r=st.validate(ROOT);save(OUT/'standards-root-shacl.json',r);assert r['complete'] and r['conforms'];print('SHACL',flush=True)
r=st.infer_diagnostic(ROOT);save(OUT/'inference-root-diagnostic.json',r);assert r['complete'] and r['trusted'];print('full closure diagnostic',flush=True)
record=ns+'family-member-aether-flow-ontology';goal=[ns+'manuscript-aether-flow-ontology',ns+'manuscript-in-family',ns+'manuscript-family']
r=st.infer(ROOT,goals=[goal],premise_ids=[record]);save(OUT/'inference-root-bounded-proof.json',r);assert r['complete'] and r['trusted'];print('bounded exact sourced premise proof',flush=True)
ids=[ns+'manuscript-aether-flow-ontology',record,ns+'manuscript-family'];export=st.export(ROOT,'json-ld',record_ids=ids);save(OUT/'standards-selected-export.json',export);assert export['status']=='ok' and export['complete'];source=Path('Verification/aether-complete-initialization/manager/g2/rdf-family-selection.jsonld');old=(ROOT/source).read_text();assert export['content']==old
staged=st.stage_import(ROOT,old,'json-ld',export['manifest']);save(OUT/'standards-selected-stage.json',staged);assert staged['status']=='staged' and staged['complete'] and staged['approved'] is False;assert staged['semantic_sha256']==export['manifest']['semantic_sha256']
prior=json.loads((ROOT/'Verification/aether-complete-initialization/manager/g2/standards-interchange-summary.json').read_text());assert ref(prior['durable']['path'])==prior['durable'];durable=json.loads((ROOT/prior['durable']['path']).read_text());assert durable['staged']['semantic_sha256']==staged['semantic_sha256']
save(OUT/'standards-interchange-summary.json',{'status':'passed','export':ref(OUT/'standards-selected-export.json'),'source':ref(source),'stage':ref(OUT/'standards-selected-stage.json'),'unchanged_durable_draft':prior['durable'],'semantic_sha256':staged['semantic_sha256'],'quads':len(staged['quads']),'selected_records':ids,'published':False,'reuse':'Current exact selected export is byte-identical to the existing allowed source; current confined re-import preserves semantics. Prior durable unapproved draft is reopened without creating a duplicate or rewriting its history.','diagnostics':staged.get('diagnostics'),'namespace_conflicts':staged.get('namespace_conflicts')});print('bounded sourced export and current draft re-import',flush=True)
