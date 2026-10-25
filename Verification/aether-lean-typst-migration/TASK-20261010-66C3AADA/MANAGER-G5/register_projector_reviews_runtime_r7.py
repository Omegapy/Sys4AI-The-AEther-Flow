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
 s=state();o=s['orchestration'];st=o['subtasks']['PROJECTOR']
 assert s['revision']==1124 and o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5
 assert st['round']==7 and st['digest']=='53fda1b82c1c77101dc922b58331ff236da417844352c385eca2d852283ef4e8'
 observed=BASE/'projector-runtime-r7-reviewer-terminal-observation.json';meta=json.loads(observed.read_bytes())
 assert meta['tool']=='collaboration.list_agents'
 requests=[];inspections=[]
 for tag,digest in [('RA','7b5c1624c97e24c2ce24fb83080753d62d45d48a1a5f8fead2b49605a3c9ff8a'),('RB','8dc381b306b111b1c5c4509403e1b1fb7347dcb2f575a8b067280a58ea8026de')]:
  ir=ref(BASE/('projector-'+tag+'-runtime-r7-final-inspection.json'));assert ir['sha256']==digest;inspections.append(ir)
  v=json.loads((ROOT/ir['path']).read_bytes());aid='G5-PROJECTOR-'+tag;a=o['assignments'][aid]
  assert v['status']=='passed' and not v['mandatory_findings'] and v['round']==7 and v['baseline']==st['digest']
  assert [x['criterion'] for x in v['criteria']]==st['baseline']['criteria']
  assert v['final_writer']['exit_code']==0 and not meta['owners'][tag]['active_handles']
  assert a['state']=='active' and a['round']==7 and a['baseline']==st['digest']
  assert next(x for x in meta['agents'] if x['agent_name']==a['native_id'])['agent_status']=='completed'
  review=v['review'];assert ref(review['path'])==review
  requests.append((tag+'-stop','assignment.observe',dict(assignment_id=aid,receipt={'tool':'collaboration.list_agents','result':{'agents':meta['agents']}},changes=[review])))
 for tag in ['RA','RB']:
  aid='G5-PROJECTOR-'+tag;art=aid+'-R7-REVIEW';letter=tag[-1];p=TASKDIR/'artifacts/orchestration/work'/aid/'review-round7.json'
  requests.append((tag+'-artifact','artifact.register',dict(artifact_id=art,assignment_id=aid,source_path=str(p.relative_to(ROOT)))))
  requests.append((tag+'-review','review.record',dict(review_id='G5-REVIEW-PROJECTOR-'+letter+'-R7',assignment_id=aid,candidate_id='G5-CANDIDATE-PROJECTOR-'+letter+'-R7',baseline=st['digest'],round=7,outcome='passed',findings=art)))
 for _,kind,data in requests:owner.validate_event_data(kind,data)
 for label,kind,data in requests:
  before=state()['revision'];spec=dict(label='projector-review-runtime-r7-'+label,kind=kind,data=data,summary='Reconcile stopped current mapped reviewer and register exact pass: '+label+'.',evidence=[str(observed.relative_to(ROOT))]+[x['path']+' SHA256 '+x['sha256'] for x in inspections]+['Both current first assessments preserved before feedback; all actual final writers/native completions observed. Complete review/source/audit and all seven reviewer pages inspected. Manager packaging failures preserved; no worker rerun or canonical replay.'],current_summary='Original009 current R7 mapped reviews pass at the proposal boundary. Same senior synthesis and separate integrated native/review/positive/causal-negative/restoration/calibration gates remain. All 33 requirements, 34 units and nine papers retained.',next_step='Finish missing serial review registrations, assess current material context, then same senior material-input/read/checkpoint/release route.')
  rr=keep('projector-review-runtime-r7-'+label+'-request.json',spec)
  argv=[PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),rr['path']];start=time.monotonic();run=subprocess.run(argv,capture_output=True,text=True)
  out=keep('projector-review-runtime-r7-'+label+'-outer-return.json',dict(argv=argv,returncode=run.returncode,seconds=time.monotonic()-start,stdout=run.stdout,stderr=run.stderr))
  print(json.dumps(dict(operation=label,returncode=run.returncode,return_evidence=out,revision=state()['revision'])),flush=True)
  assert run.returncode==0 and state()['revision']==before+1
 now=state();cs=owner.candidate_set(now['orchestration'],'PROJECTOR',now,ROOT,TASKDIR);rs=owner.review_set(now['orchestration'],'PROJECTOR',now,ROOT,TASKDIR)
 assert set(cs)=={'G5-CANDIDATE-PROJECTOR-A-R7','G5-CANDIDATE-PROJECTOR-B-R7'}
 assert set(rs)=={'G5-REVIEW-PROJECTOR-A-R7','G5-REVIEW-PROJECTOR-B-R7'}
 print(json.dumps({'status':'both_current_mapped_passes_registered','revision':now['revision'],'task':ref(TASKDIR/'task.json')}),flush=True)
if __name__=='__main__':main()
