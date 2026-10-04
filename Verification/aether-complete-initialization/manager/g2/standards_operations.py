from task_ops import *
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
import ontology_standards as st
from ontology_core import load_project
p=load_project(ROOT);ns=p.namespace
query='SELECT ?manuscript ?family WHERE { ?manuscript <'+ns+'manuscript-in-family> ?family } ORDER BY ?manuscript'
r=st.query(ROOT,query,graphs=['asserted']);save(OUT/'standards-root-query.json',r);assert r['complete'] and r['status']=='ok';print('query',r.keys(),flush=True)
r=st.validate(ROOT);save(OUT/'standards-root-shacl.json',r);assert r['complete'] and r['conforms'];print('SHACL conformant',flush=True)
r=st.infer_diagnostic(ROOT);save(OUT/'inference-root-diagnostic.json',r);assert r['complete'] and r['trusted'];print('full closure diagnostic',flush=True)
record=ns+'family-member-aether-flow-ontology';goal=[ns+'manuscript-aether-flow-ontology',ns+'manuscript-in-family',ns+'manuscript-family']
r=st.infer(ROOT,goals=[goal],premise_ids=[record]);save(OUT/'inference-root-bounded-proof.json',r);assert r['complete'] and r['trusted'];print('bounded proof',r.keys(),flush=True)
r=st.export(ROOT,'turtle',selected_graph='asserted');save(OUT/'standards-export-preview.json',r);print('export',r['status'],r.get('complete'),len(r.get('content','').encode()),flush=True)
