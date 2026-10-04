from task_ops import *
import copy
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
from ontology_guard_setup import preview_repair,_verify_evidence
from ontology_guards import digest
from ontology_core import canonical_bytes
w=Path('Verification/aether-complete-initialization/work/W-CAPTURE-REPAIR-G3');manifest=json.loads((ROOT/w/'candidate-manifest.json').read_text());changes=[]
for row in manifest['changes']:
 assert ref(row['path'])['sha256']==row['expected_sha256'];assert ref(row['candidate'])['sha256']==row['sha256']
 if row['path'] in ['.agents/skills/memory/scripts/memory_capture.py','.agents/skills/agent-task/scripts/task_state.py']:
  changes.append({k:row[k] for k in ('path','expected_sha256','sha256')}|{'content':(ROOT/row['candidate']).read_text()})
cfg=json.loads((ROOT/'ontology-advanced.yaml').read_text());old=cfg['profiles']['guards'];boot=json.loads((ROOT/old['bootstrap']['path']).read_text());adapters=json.loads((ROOT/w/'candidate-adapters.json').read_text());verification=ref(w/'guard-family-evidence-candidate.json');ev=_verify_evidence(ROOT,verification,adapters);assert len(ev['observations'])==48
op='ONTGUARD-AETHER-G3-CAPTURE-AWARENESS';adir='control_records/ontology/guard-bootstrap/'+op+'-adapters.json';bdir='control_records/ontology/guard-bootstrap/'+op+'-bootstrap.json'
def change(path,content):return {'path':path,'expected_sha256':ref(path)['sha256'] if (ROOT/path).exists() else None,'sha256':digest(content.encode()),'content':content}
adapter_content=canonical_bytes(adapters).decode();adapter_ref={'path':adir,'sha256':digest(adapter_content.encode())};newboot=copy.deepcopy(boot);newboot.update(operation_id=op,adapters=adapter_ref,verification=verification);bootstrap_content=canonical_bytes(newboot).decode();cfg['profiles']['guards']={**old,'adapters':adapter_ref,'bootstrap':{'path':bdir,'sha256':digest(bootstrap_content.encode())}}
changes += [change(adir,adapter_content),change(bdir,bootstrap_content),change('ontology-advanced.yaml',canonical_bytes(cfg).decode())]
r=preview_repair(ROOT,operation_id=op,changes=changes);save(OUT/'guard-repair-preview.json',r)
save(OUT/'guard-repair-review.json',{'status':'exact_candidate_review_passed','operation_id':op,'preview_sha256':r['preview_sha256'],'preview_file':ref(OUT/'guard-repair-preview.json'),'changes':[{k:x[k] for k in ('path','expected_sha256','sha256')} for x in changes],'candidate_manifest':ref(w/'candidate-manifest.json'),'focused':ref(w/'focused-result.json'),'coverage':ref(w/'coverage-validation.json'),'verification':verification,'separate_metadata_candidates':[x for x in manifest['changes'] if x['path'] not in [c['path'] for c in changes]],'review':'Inspected five minimal source diffs and actual focused tests. Capture target only changes to MEMORY; set_capture target unchanged. Task change is one already-reviewed Curator hash; capacity/lifecycle logic exact. Actual owner verifies12fresh affected cases plus36explicitly retained unaffected cases; no bound changes. No root edit performed by preview.'})
print('preview ready',r['preview_sha256'],len(canonical_bytes(r)))
