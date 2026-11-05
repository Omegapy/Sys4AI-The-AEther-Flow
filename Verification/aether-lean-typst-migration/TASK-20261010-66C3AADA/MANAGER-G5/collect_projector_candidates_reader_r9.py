"""Conditional opaque collection of actual stopped R9 solver returns."""
from team import *
import time
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def main():
 assert len(sys.argv)==3, 'Supply exact manager-observed terminal metadata path and SHA.'
 mr=ref(sys.argv[1]);assert mr['sha256']==sys.argv[2] and (ROOT/mr['path']).parent==BASE
 meta=json.loads((ROOT/mr['path']).read_bytes())
 s=state();o=s['orchestration'];st=o['subtasks']['PROJECTOR']
 assert o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5
 assert st['round']==9 and st['digest']==meta['baseline'] and meta['round']==9
 assert meta['kind']=='opaque_current_solver_terminal_observations'
 aids=['G5-PROJECTOR-A','G5-PROJECTOR-B'];assert set(meta['owners'])==set(aids)
 requests=[]
 for aid in aids:
  a=o['assignments'][aid];r=meta['owners'][aid];candidate=r['candidate']
  assert a['state']=='active' and a['round']==9 and a['baseline']==st['digest'] and r['native_id']==a['native_id']
  assert r['native_receipt']['tool']=='collaboration.list_agents'
  row=next(x for x in r['native_receipt']['result']['agents'] if x['agent_name']==a['native_id'])
  assert row['agent_status']=='completed' or isinstance(row['agent_status'],dict) and set(row['agent_status'])=={'completed'}
  assert r['all_handles_terminal'] is True and r['writes_stopped'] is True
  assert r['actual_final_writer']['exit_code']==0 and r['actual_final_writer']['terminal_chunk']
  assert r['actual_final_writer']['observation_source']=='actual_originating_owner_tool_return'
  assert r['terminal_evidence'] and all(ref(x['path'])==x for x in r['terminal_evidence'])
  root=TASKDIR/'artifacts/orchestration/work'/aid
  path=ROOT/candidate['path']
  assert path.is_relative_to(root) and path.is_file() and not path.is_symlink()
  assert path.stat().st_size==r['candidate_bytes']<=250000
  assert ref(candidate['path'])==candidate
  assert path.name=='candidate-round9.json' or path.parent==root/'round9' and path.name=='candidate.json'
  previous='G5-CANDIDATE-PROJECTOR-'+aid[-1]+'-R8'
  assert o['candidates'][previous]['assignment_id']==aid and o['candidates'][previous]['round']==8
  requests.append((aid+'-stop','assignment.observe',dict(assignment_id=aid,receipt=r['native_receipt'],changes=[candidate])))
 for aid in aids:
  candidate=meta['owners'][aid]['candidate'];artifact=aid+'-R9-CANDIDATE';cid='G5-CANDIDATE-PROJECTOR-'+aid[-1]+'-R9'
  requests.append((aid+'-artifact','artifact.register',dict(artifact_id=artifact,assignment_id=aid,source_path=candidate['path'])))
  requests.append((aid+'-candidate','candidate.record',dict(candidate_id=cid,assignment_id=aid,artifact_id=artifact,
   baseline=st['digest'],round=9,supersedes='G5-CANDIDATE-PROJECTOR-'+aid[-1]+'-R8',findings=None,
   revalidation='Same originating complete proposal under identical current R9 packet. Actual owner return reports preserved source/math and genuinely affected current public/typed evidence with exact attributable retained native observations and current draft applicability; no old execution is relabeled. This is opaque complete-set registration only. Current mapped review, senior, separate integrated scientific/formal/causal-negative/restoration/resource acceptance remain required.')))
 for _,kind,data in requests:owner.validate_event_data(kind,data)
 def keep(n,v):
  p=BASE/n
  with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
  return ref(p)
 for label,kind,data in requests:
  if kind in ('artifact.register','candidate.record'):
   returned=meta['owners'][data['assignment_id']]
   sealed=returned['candidate'];sealed_path=ROOT/sealed['path']
   assert ref(sealed['path'])==sealed and sealed_path.stat().st_size==returned['candidate_bytes']
   if kind=='candidate.record':
    registered=artifact_ref(data['artifact_id'])
    assert ref(registered['path'])==registered and registered['sha256']==sealed['sha256']
    assert (ROOT/registered['path']).read_bytes()==sealed_path.read_bytes()
  before=state()['revision']
  spec=dict(label='projector-reader-r9-'+label,kind=kind,data=data,
   summary='Record exact stopped sealed original projector R9 return: '+label+'.',
   evidence=[mr['path']+' SHA256 '+mr['sha256'],'Opaque candidate hash/size and actual native/final writer terminals checked; no candidate body deserialized by collector.'],
   current_summary='Original015 remains active; the renewed PROJECTOR complete current candidate set is being registered with all six functions and three criteria retained. Review/senior/implementation and full 33 requirements, 34 units and nine papers remain.',
   next_step='Finish only missing serial sealed registrations, then same mapped reviewer material handoffs and immutable current first assessments.')
  request=keep('projector-reader-r9-'+label+'-request.json',spec)
  argv=[PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),request['path']];start=time.monotonic()
  run=subprocess.run(argv,capture_output=True,text=True)
  evidence=keep('projector-reader-r9-'+label+'-outer-return.json',dict(argv=argv,returncode=run.returncode,seconds=time.monotonic()-start,stdout=run.stdout,stderr=run.stderr))
  print(json.dumps(dict(operation=label,returncode=run.returncode,return_evidence=evidence,revision=state()['revision'])),flush=True)
  assert run.returncode==0 and state()['revision']==before+1
 current=state()
 assert set(owner.candidate_set(current['orchestration'],'PROJECTOR',current,ROOT,TASKDIR))=={'G5-CANDIDATE-PROJECTOR-A-R9','G5-CANDIDATE-PROJECTOR-B-R9'}
 print(json.dumps(dict(status='complete_current_canonical_set_still_sealed',revision=current['revision'],candidate_bodies_read=False)),flush=True)

if __name__=='__main__':main()
