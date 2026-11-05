"""Only three missing opaque registrations after both stops and A artifact committed."""
from team import *
import time
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def main():
 assert len(sys.argv)==3, 'Supply exact manager-observed terminal metadata path and SHA.'
 mr=ref(sys.argv[1]);assert mr['sha256']==sys.argv[2] and (ROOT/mr['path']).parent==BASE
 meta=json.loads((ROOT/mr['path']).read_bytes())
 s=state();o=s['orchestration'];st=o['subtasks']['FOUNDATIONS']
 assert s['revision']==1382 and ref(TASKDIR/'task.json')['sha256']=='4026a03e41132df42de5a4de4192767ab15590fe85058f903265457a714036eb'
 actual_ref=ref(BASE/'native-reader-stage-foundations-round3-G5-FOUNDATIONS-A-artifact-after-encoding-execution.json');assert actual_ref['sha256']=='cbedd57954c7debea6e75b1485796c6353082ed76ab34f7312e80ad47453d546'
 execution=json.loads((ROOT/actual_ref['path']).read_bytes());actual=json.loads(execution['stdout'])
 assert execution['returncode']==0 and actual['revision_before']==1381 and actual['revision_after']==1382
 assert o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5
 assert st['round']==3 and st['digest']==meta['baseline'] and meta['round']==3
 assert meta['kind']=='opaque_current_solver_terminal_observations'
 aids=['G5-FOUNDATIONS-A','G5-FOUNDATIONS-B'];assert set(meta['owners'])==set(aids)
 requests=[]
 for aid in aids:
  a=o['assignments'][aid];r=meta['owners'][aid];candidate=r['candidate']
  expected_state='completed'
  assert a['state']==expected_state and a['round']==3 and a['baseline']==st['digest'] and r['native_id']==a['native_id']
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
  assert path.is_relative_to(root/'round3') and path.suffix=='.json'
  assert not any(c['assignment_id']==aid for c in o['candidates'].values())
  assert a['observations'][-1]==dict(receipt=r['native_receipt'],changes=[candidate])
  if aid=='G5-FOUNDATIONS-A':
   registered=o['artifacts']['G5-FOUNDATIONS-A-R3-CANDIDATE']
   assert registered['assignment_id']==aid and registered['sha256']==candidate['sha256'] and registered['size']==r['candidate_bytes']
   assert ref(TASKDIR/registered['path'])['sha256']==candidate['sha256']
   assert (TASKDIR/registered['path']).read_bytes()==path.read_bytes()
  else:
   assert 'G5-FOUNDATIONS-B-R3-CANDIDATE' not in o['artifacts']
 for aid in aids:
  candidate=meta['owners'][aid]['candidate'];artifact=aid+'-R3-CANDIDATE';cid='G5-CANDIDATE-FOUNDATIONS-'+aid[-1]+'-R3'
  if aid=='G5-FOUNDATIONS-B':
   requests.append((aid+'-artifact','artifact.register',dict(artifact_id=artifact,assignment_id=aid,source_path=candidate['path'])))
  requests.append((aid+'-candidate','candidate.record',dict(candidate_id=cid,assignment_id=aid,artifact_id=artifact,
   baseline=st['digest'],round=3,supersedes=None,findings=None,
   revalidation='First complete canonical proposal from the original Foundations solver, preserving its own prior partial history under identical current R3 common inputs. Exact candidate hash/size and actual terminal/native stop are observed; no candidate body is interpreted by this collector. Complete63 selected/41 home-owner/21 open-owner duties and original3 criteria remain for genuine mapped review, senior selection, independent targets and separate integrated scientific/nonvacuity/formal acceptance. No old failure is relabeled current success.')))
 assert len(requests)==3 and [row[0] for row in requests]==['G5-FOUNDATIONS-A-candidate','G5-FOUNDATIONS-B-artifact','G5-FOUNDATIONS-B-candidate']
 for _,kind,data in requests:owner.validate_event_data(kind,data)
 def keep(n,v):
  p=BASE/n
  with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
  return ref(p)
 for label,kind,data in requests:
  label += '-after-encoding'
  before=state()['revision']
  spec=dict(label='foundations-round3-'+label,kind=kind,data=data,
   summary='Record exact stopped sealed original Foundations R3 return: '+label+'.',
   evidence=[mr['path']+' SHA256 '+mr['sha256'],'Opaque candidate hash/size and actual native/final writer terminals checked; no candidate body deserialized by collector.'],
   current_summary='Original015 complete current candidate set is being registered with all six functions and three criteria retained. Review/senior/implementation and full 33 requirements, 34 units and nine papers remain.',
   next_step='Finish only missing serial sealed registrations, then distinct mapped reviewer reservations and actual receipt/read/checkpoint gates and immutable current first assessments.')
  request=keep('foundations-round3-'+label+'-request.json',spec)
  argv=[PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),request['path']];start=time.monotonic()
  run=subprocess.run(argv,capture_output=True,text=True)
  evidence=keep('foundations-round3-'+label+'-outer-return.json',dict(argv=argv,returncode=run.returncode,seconds=time.monotonic()-start,stdout=run.stdout,stderr=run.stderr))
  print(json.dumps(dict(operation=label,returncode=run.returncode,return_evidence=evidence,revision=state()['revision'])),flush=True)
  assert run.returncode==0 and state()['revision']==before+1
 current=state()
 assert set(owner.candidate_set(current['orchestration'],'FOUNDATIONS',current,ROOT,TASKDIR))=={'G5-CANDIDATE-FOUNDATIONS-A-R3','G5-CANDIDATE-FOUNDATIONS-B-R3'}
 print(json.dumps(dict(status='complete_current_canonical_set_still_sealed',revision=current['revision'],candidate_bodies_read=False)),flush=True)

if __name__=='__main__':main()
