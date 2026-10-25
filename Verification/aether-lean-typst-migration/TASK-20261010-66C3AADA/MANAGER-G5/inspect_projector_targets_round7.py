"""Inspect the actual returned target preparation without launching native tools."""
from team import *
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-TARGETS'
def read(name):return json.loads((w/name).read_bytes())
assert ref(str((w/'result-round7.json').relative_to(ROOT)))['sha256']=='1d1ac552f257484b7a1811729a625e5ccb57feeb2e4e37165c1252864e3d88e2'
r=read('result-round7.json');assembly=read('manager-assembly-round7.json');checks=read('preparation-checks-round7.json');chain=read('native-chain-round7.json');operative=read('operative-evidence-round7.json');refs={}
def collect(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):
   rr={k:v[k] for k in ('path','sha256')};assert rr['path'] not in refs or refs[rr['path']]==rr;refs[rr['path']]=rr
  for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
# A before-value in an explicitly named delta is historical identity, not a current reference.
historical=checks['inventory_changed_sources'];assert len(historical)==1
assert historical[0]['before']=={'path':'tools/physics/run_confined.py','sha256':'7c1702fff4aba3a57d91a249397349f3e973c80821f69e7fd0612a37ed90ee66'}
preimage=ref('Verification/aether-lean-typst-migration/'+TASK+'/work/G5-NATIVE-DELIVERY/supervisor-proposal/candidate/run_confined.py');assert preimage['sha256']==historical[0]['before']['sha256']
current_checks=copy.deepcopy(checks);current_checks.pop('inventory_changed_sources')
for v in [r,assembly,current_checks,chain,operative,read('observed-declarations-round7.json'),read('actual-native-evidence-round7.json'),read('preservation-before-round7.json'),read('direct-artifact-size-round7.json'),read('witness-derivation-round7.json')]:collect(v)
collect(preimage)
for rr in refs.values():
 h=hashlib.sha256()
 with (ROOT/rr['path']).open('rb') as stream:
  for chunk in iter(lambda:stream.read(1024*1024),b''):h.update(chunk)
 assert h.hexdigest()==rr['sha256'],rr['path']
assert [c['criterion'] for c in r['criteria']]==state()['orchestration']['subtasks']['PROJECTOR-TARGETS']['baseline']['criteria']
assert not r['failures'] and not r['protected_source_changes'] and not assembly['owner_decisions_written']
assert assembly['target_payload_pending_trust_policy']['trust_policy'] is None and assembly['axiom_policy_payload_pending_review']['review'] is None
assert checks['native_calls_during_pure_checks']==0
oldq=read('question02.json');q=read('question-round7.json');oldm=read('source-model02.json');m=read('source-model-round7.json')
assert {k:v for k,v in q.items() if k!='admissible_models'}=={k:v for k,v in oldq.items() if k!='admissible_models'}
assert q['admissible_models']['statement']==oldq['admissible_models']['statement'] and q['admissible_models']['state']=='supported'
assert {k:v for k,v in m.items() if k not in ('admissibility','unresolved')}=={k:v for k,v in oldm.items() if k not in ('admissibility','unresolved')}
contract=json.loads((ROOT/r['contract']['path']).read_bytes());recipe=contract['witness_recipe'];span=b''.join((ROOT/recipe['origin']['source']['path']).read_bytes().splitlines(keepends=True)[32:48]);witness=(ROOT/chain['witness_source']['path']).read_bytes()
assert hashlib.sha256(span).hexdigest()==recipe['origin']['span_sha256']
assert witness==recipe['prefix'].encode()+span+recipe['suffix'].encode()
assert hashlib.sha256(witness).hexdigest()==recipe['expected_source_sha256']
selected=[d['declaration'] for d in assembly['target_payload_pending_trust_policy']['declarations']];found={}
export=json.loads((ROOT/chain['template_export']['path']).read_bytes())
with (ROOT/export['output']['path']).open('rb') as stream:
 header=json.loads(next(stream));assert header['name_encoding']=='lean-name-key-v1'
 for line in stream:
  row=json.loads(line)
  if row['name'] in selected:found[row['name']]=row
assert set(found)==set(selected)
for d in assembly['target_payload_pending_trust_policy']['declarations']:
 current=json.loads((ROOT/d['elaborated_type']['path']).read_bytes());original=read(d['declaration'].split('.')[-1]+'-type-round3.json');row=found[d['declaration']]
 assert row['type']==current['expression']==original['expression'] and row['universes']==current['universes']==original['universes']
 assert row['kind']=='theorem' and row['origin']==d['module']
for key in ['shared_compile','shared_export','template_compile','template_export','witness_compile','witness_replay']:
 ex=json.loads((ROOT/chain[key]['path']).read_bytes());run=json.loads((ROOT/ex['observation']['path']).read_bytes())
 assert ex['profile']==chain['profile'] and ex['qualification']==chain['qualification'] and ex['owner']['binding']['actor']=='/root/migration_manager_g5/projector_targets'
 assert run['status']=='passed' and run['exit_code']==0 and run['terminal_reaped'] and run['descendants_terminal'] and not run['descendant_inventory_unknown'] and not run['remaining_processes'] and not run['errors']
 if key in ('template_compile','witness_compile','witness_replay'):assert ex['imports']==[chain['shared_compile']]
assert operative['closure_count']==206 and not operative['overlaps']
for rr in operative['closure']:
 assert all(not(rr['path']==p or rr['path'].startswith(p+'/')) for p in operative['excluded_roots'])
ir=ref(save('projector-targets-final-inspection-round7.json',dict(status='passed',result=ref(str((w/'result-round7.json').relative_to(ROOT))),assembly=ref(str((w/'manager-assembly-round7.json').relative_to(ROOT))),references=list(refs.values()),reference_count=len(refs),reference_bytes=sum((ROOT/p).stat().st_size for p in refs),historical_inventory_delta=dict(before=historical[0]['before'],preserved_preimage=preimage,current=historical[0]['after'],scope='Historical delta explicitly mapped to immutable preimage; not a current operative reference.'),criteria=r['criteria'],direct_inspection='Complete result, native/typed/finish drivers, question/model/admissibility and witness source read. Selected full Expr/universe trees independently parsed from current raw export and equal originalR3/currentR6; shared source/type semantics unchanged. Six fresh qualified observations exact, all known-terminal. Exact original B body/wrapper and independently owned source verified; witness objects separate from template. Every operative edge remains traversable; no source/grant workaround. Full current approval graph is still a separate manager gate.',native_observation='Actual list_agents confirmed same target owner completed;88806/83768/20789 exit0 and writes stopped.',pending='Genuine manager trust/policy/target/approval and later current candidate/IMPL grant checks; independent scientific/nonvacuity review, real integrated positive/two negatives/final calibration remain original009.',limits=r['limits'])))
print(json.dumps({'inspection':ir,'references':len(refs),'operative_refs':206,'native_calls':0}),flush=True)
