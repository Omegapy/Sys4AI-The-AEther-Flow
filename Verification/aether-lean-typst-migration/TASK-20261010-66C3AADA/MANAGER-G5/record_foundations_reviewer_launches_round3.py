"""Record the two actual first mapped reviewer launches, serially and once."""
from team import *
import time

assert state()['revision']==1387
path=BASE/'foundations-round3-reviewer-launch-observation.json'
assert ref(path)['sha256']=='0b1d3d748850c3b6acee9359ff878015745a748724eb7415b034711315b017c9'
actual=json.loads(path.read_bytes())
assert all(row['model']=='gpt-6-astra' and row['reasoning_effort']=='xhigh' for row in actual['actual_registry_rows'])
for launch in actual['launches']:
 aid=launch['assignment_id'];a=state()['orchestration']['assignments'][aid]
 assert aid in ('G5-FOUNDATIONS-RA','G5-FOUNDATIONS-RB') and a['state']=='reserved' and a['native_id'] is None
 assert launch['receipt']=={'tool':'collaboration.spawn_agent','result':{'task_name':'/root/migration_manager_g5/foundations_r'+aid[-1].lower()}}
 before=state()['revision']
 spec={'label':'foundations-'+aid[-2:]+'-round3-native-receipt','kind':'assignment.receipt','data':launch,
       'summary':'Record actual first mapped Foundations '+aid[-1]+' reviewer native launch and exact inherited settings.',
       'evidence':[ref(path)['path']+' SHA256 '+ref(path)['sha256'],'Both full-history launches returned before manager opened either current candidate body; each child acknowledged receipt-wait with no assigned reads or work.'],
       'current_summary':'Original015 complete current candidates are with their two reserved distinct reviewers. Required reads, current admission/checkpoints and substantive first assessments remain; all original scientific and later33/34/ninepaper duties are retained.',
       'next_step':'Permit required reads only after actual receipt commit; then inspect acknowledgements, commit reads, require current owner checkpoints and issue new substantive releases.'}
 request=BASE/('foundations-'+aid[-2:]+'-round3-native-receipt-request.json')
 with request.open('x') as stream:json.dump(spec,stream,indent=2);stream.write('\n')
 started=time.monotonic();run=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(request.relative_to(ROOT))],capture_output=True,text=True)
 outer=BASE/('foundations-'+aid[-2:]+'-round3-native-receipt-outer-return.json')
 with outer.open('x') as stream:
  json.dump({'argv':run.args,'returncode':run.returncode,'seconds':time.monotonic()-started,'stdout':run.stdout,'stderr':run.stderr},stream,indent=2);stream.write('\n')
 print(json.dumps({'assignment':aid,'returncode':run.returncode,'revision':state()['revision'],'outer':ref(outer)}),flush=True)
 assert run.returncode==0 and state()['revision']==before+1
print(json.dumps({'status':'both_actual_reviewers_recorded_required_reads_only','revision':state()['revision']}),flush=True)
