"""Only the missing actual RB receipt after completed scoped owner maintenance."""
from operate import *
import copy
import time

stage=BASE/'orchestration-text-probe-r1388'
assert ref(stage/'companion-adoption-result.json')['sha256']=='5592ba182aff31b2195a1d38d4990f3efa20af6cc952d5c90931ee98fbcc124b'
assert ref(stage/'companion-adoption-terminal.json')['sha256']=='c628da00e35dce146f67712349a3c587f6e09001e423bf6559317b30f32cac07'
adopt=json.loads((stage/'companion-adoption-result.json').read_bytes());terminal=json.loads((stage/'companion-adoption-terminal.json').read_bytes())
assert adopt['status']=='manager_companions_completed_after_actual_Director_repair' and terminal['actual_terminal']['exit_code']==0
for row in adopt['postimages']+[adopt['installation'],adopt['history'],adopt['task_unchanged'],adopt['plan_unchanged']]:assert ref(row['path'])==row
current=state();assert current['revision']==1388
o=current['orchestration'];assert o['assignments']['G5-FOUNDATIONS-RA']['state']=='active'
assert o['assignments']['G5-FOUNDATIONS-RB']['state']=='reserved' and o['assignments']['G5-FOUNDATIONS-RB']['native_id'] is None
prior=BASE/'native-reader-stage-foundations-RB-round3-native-receipt-execution.json'
assert ref(prior)['sha256']=='e56d9473f0b9cd1341e7066735b04a168479ae4175474c4beb9446ce709ac93f'
failed=json.loads(prior.read_bytes());out=json.loads(failed['stdout'])
assert failed['returncode']==2 and out['mutated'] is False and out['recovery_required'] is False
assert [e['code'] for e in out['errors']]==['guard_timeout']
original=BASE/'foundations-RB-round3-native-receipt-request.json'
assert ref(original)['sha256']=='db6d59b04b5478cf35bd3cafb2abc1ed52679734ae489d573e50b1463cec9ad9'
source=json.loads(original.read_bytes());assert source['kind']=='assignment.receipt'
launch=json.loads((BASE/'foundations-round3-reviewer-launch-observation.json').read_bytes())
assert source['data']==next(row for row in launch['launches'] if row['assignment_id']=='G5-FOUNDATIONS-RB')
spec=copy.deepcopy(source);spec['label']+='-after-text'
assert {k:v for k,v in spec.items() if k!='label'}=={k:v for k,v in source.items() if k!='label'}
request=BASE/'foundations-RB-round3-native-receipt-after-text-request.json'
with request.open('x') as stream:json.dump(spec,stream,indent=2);stream.write('\n')
started=time.monotonic();run=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(request.relative_to(ROOT))],capture_output=True,text=True)
outer=BASE/'foundations-RB-round3-native-receipt-after-text-outer-return.json'
with outer.open('x') as stream:
 json.dump({'argv':run.args,'returncode':run.returncode,'seconds':time.monotonic()-started,'stdout':run.stdout,'stderr':run.stderr,
            'prior_failure':ref(prior),'actual_maintenance':ref(stage/'companion-adoption-result.json'),'maintenance_terminal':ref(stage/'companion-adoption-terminal.json'),
            'rule':'One ordinary missing-only event, unchanged values and only a fresh one-use wrapper label. No loop, new native launch or replay of RA receipt.'},stream,indent=2);stream.write('\n')
print(json.dumps({'returncode':run.returncode,'revision':state()['revision'],'outer':ref(outer)}),flush=True)
print(run.stdout,run.stderr,flush=True)
assert run.returncode==0 and state()['revision']==1389
