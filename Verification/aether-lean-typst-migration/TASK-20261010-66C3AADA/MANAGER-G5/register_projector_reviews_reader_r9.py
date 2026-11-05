"""Register only the two completed current mapped reviews through serial owner calls."""
from team import *
import time
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def keep(name,value):
 p=BASE/name
 with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
 return ref(p)

def main():
 assert len(sys.argv)==3, 'Supply exact manager final-inspection bundle path and hash.'
 bundle_ref=ref(sys.argv[1]);assert bundle_ref['sha256']==sys.argv[2] and (ROOT/bundle_ref['path']).parent==BASE
 bundle=json.loads((ROOT/bundle_ref['path']).read_bytes());assert bundle['status']=='ready_for_serial_review_registration' and bundle['round']==9
 s=state();o=s['orchestration'];st=o['subtasks']['PROJECTOR']
 assert s['revision']==bundle['task_revision'] and ref(TASKDIR/'task.json')['sha256']==bundle['task_sha256'] and o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5
 assert st['round']==9 and st['digest']=='457b8db47e0b4276929e6edd787f4f320b0161781d5b6019e1a6b15ddb1feadf'
 observed=ROOT/bundle['terminal_observation']['path'];assert ref(observed)==bundle['terminal_observation'];meta=json.loads(observed.read_bytes())
 assert meta['tool']=='collaboration.list_agents'
 barrier_ref=ref(BASE/'projector-reader-r9-first-assessment-barrier.json');assert barrier_ref['sha256']=='ce6399eff084abb4066016cb93c20024d0d185346f2f4d11336a9138a403aa66'
 barrier=json.loads((ROOT/barrier_ref['path']).read_bytes());assert barrier['status']=='both_current_immutable_first_assessments_preserved' and barrier['round']==9 and barrier['baseline']==st['digest']
 for row in barrier['assessments'].values():assert ref(row['first_assessment']['path'])==row['first_assessment']
 requests=[];inspections=[]
 for tag in ['RA','RB']:
  ir=bundle['inspections'][tag];assert ref(ir['path'])==ir;inspections.append(ir)
  v=json.loads((ROOT/ir['path']).read_bytes());aid='G5-PROJECTOR-'+tag;a=o['assignments'][aid]
  assert v['status']=='passed' and not v['mandatory_findings'] and v['round']==9 and v['baseline']==st['digest']
  assert [x['criterion'] for x in v['criteria']]==st['baseline']['criteria']
  assert v['final_writer']['exit_code']==0 and not meta['owners'][tag]['active_handles']
  assert a['state']=='active' and a['round']==9 and a['baseline']==st['digest']
  native_status=next(x for x in meta['agents'] if x['agent_name']==a['native_id'])['agent_status']
  assert native_status=='completed' or isinstance(native_status,dict) and set(native_status)=={'completed'}
  review=v['review'];assert ref(review['path'])==review
  requests.append((tag+'-stop','assignment.observe',dict(assignment_id=aid,receipt={'tool':'collaboration.list_agents','result':{'agents':meta['agents']}},changes=[review])))
 for tag in ['RA','RB']:
  aid='G5-PROJECTOR-'+tag;art=aid+'-R9-REVIEW';letter=tag[-1]
  inspection=json.loads((ROOT/bundle['inspections'][tag]['path']).read_bytes());p=ROOT/inspection['review']['path']
  assert p.is_relative_to(TASKDIR/'artifacts/orchestration/work'/aid) and ref(p)==inspection['review']
  requests.append((tag+'-artifact','artifact.register',dict(artifact_id=art,assignment_id=aid,source_path=str(p.relative_to(ROOT)))))
  requests.append((tag+'-review','review.record',dict(review_id='G5-REVIEW-PROJECTOR-'+letter+'-R9',assignment_id=aid,candidate_id='G5-CANDIDATE-PROJECTOR-'+letter+'-R9',baseline=st['digest'],round=9,outcome='passed',findings=art)))
 for _,kind,data in requests:owner.validate_event_data(kind,data)
 for label,kind,data in requests:
  if kind in ('artifact.register','review.record'):
   tag=data['assignment_id'].removeprefix('G5-PROJECTOR-')
   inspection_ref=bundle['inspections'][tag];assert ref(inspection_ref['path'])==inspection_ref
   inspected=json.loads((ROOT/inspection_ref['path']).read_bytes());sealed=inspected['review'];p=ROOT/sealed['path']
   assert not p.is_symlink() and ref(p)==sealed and p.stat().st_size==inspected['review_bytes']<=250000
   if kind=='review.record':
    registered=artifact_ref(data['findings'])
    assert ref(registered['path'])==registered and registered['sha256']==sealed['sha256']
    assert (ROOT/registered['path']).read_bytes()==p.read_bytes()
  before=state()['revision'];spec=dict(label='projector-review-reader-r9-'+label,kind=kind,data=data,summary='Reconcile stopped current mapped reviewer and register exact pass: '+label+'.',evidence=[str(observed.relative_to(ROOT)),barrier_ref['path']+' SHA256 '+barrier_ref['sha256']]+[x['path']+' SHA256 '+x['sha256'] for x in inspections]+['Both current first assessments preserved before feedback; all actual final writers/native completions observed. Exact current review/source/audit/all-page and terminal inspections are bound by the supplied completed inspection bundle. Preserve actual failures and corrections; no worker rerun or canonical replay.'],current_summary='Original015 current R9 mapped reviews pass at the proposal boundary. Same senior synthesis and separate integrated native/review/positive/causal-negative/restoration/calibration gates remain. All 33 requirements, 34 units and nine papers retained.',next_step='Finish missing serial review registrations, assess current material context, then same senior material-input/read/checkpoint/release route.')
  rr=keep('projector-review-reader-r9-'+label+'-request.json',spec)
  argv=[PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),rr['path']];start=time.monotonic();run=subprocess.run(argv,capture_output=True,text=True)
  out=keep('projector-review-reader-r9-'+label+'-outer-return.json',dict(argv=argv,returncode=run.returncode,seconds=time.monotonic()-start,stdout=run.stdout,stderr=run.stderr))
  print(json.dumps(dict(operation=label,returncode=run.returncode,return_evidence=out,revision=state()['revision'])),flush=True)
  assert run.returncode==0 and state()['revision']==before+1
 now=state();cs=owner.candidate_set(now['orchestration'],'PROJECTOR',now,ROOT,TASKDIR);rs=owner.review_set(now['orchestration'],'PROJECTOR',cs,ROOT,TASKDIR)
 assert set(cs)=={'G5-CANDIDATE-PROJECTOR-A-R9','G5-CANDIDATE-PROJECTOR-B-R9'}
 assert set(rs)=={'G5-REVIEW-PROJECTOR-A-R9','G5-REVIEW-PROJECTOR-B-R9'}
 print(json.dumps({'status':'both_current_mapped_passes_registered','revision':now['revision'],'task':ref(TASKDIR/'task.json')}),flush=True)
if __name__=='__main__':main()
