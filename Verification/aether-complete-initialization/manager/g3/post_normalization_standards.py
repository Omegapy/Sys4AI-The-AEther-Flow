from task_ops import *
OUT=OUT/'post-normalization'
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
ids=[ns+'manuscript-aether-flow-ontology',record,ns+'manuscript-family'];export=st.export(ROOT,'json-ld',record_ids=ids);save(OUT/'standards-selected-export.json',export);assert export['status']=='ok' and export['complete'];
