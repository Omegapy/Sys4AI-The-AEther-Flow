"""Two serial current-owner events for the inspected stopped first stage."""
from operate import *

s=state(); assert s['revision']==1425
observation_ref=ref(BASE/'foundations-impl-r3-stage1-final-stop-observation.json')
observation=json.loads((ROOT/observation_ref['path']).read_bytes())
inspection_ref=observation['inspection']
assert ref(inspection_ref['path'])==inspection_ref
inspection=json.loads((ROOT/inspection_ref['path']).read_bytes())
assert inspection['status']=='passed_finite_first_stage_handoff_with_explicit_decomposition_reader_gap'
for rr in [observation['result'],observation['terminal'],*json.loads((ROOT/observation['result']['path']).read_bytes())['sources']]:
    assert ref(rr['path'])==rr
events=[('stop','assignment.observe',{'assignment_id':'G5-FOUNDATIONS-IMPL',
    'receipt':observation['actual_native_receipt'],
    'changes':[observation['result'],observation['terminal'],inspection_ref,observation_ref]}),
    ('artifact','artifact.register',{'artifact_id':'G5-FOUNDATIONS-IMPL-R3-STAGE1-RESULT',
    'assignment_id':'G5-FOUNDATIONS-IMPL','source_path':observation['result']['path']})]
returns=[]
for i,(label,kind,data) in enumerate(events):
    assert state()['revision']==1425+i
    request=BASE/('foundations-impl-r3-stage1-register-'+label+'-request.json')
    payload={'label':'foundations-impl-r3-stage1-register-'+label,'kind':kind,'data':data,
        'summary':'Record the inspected Foundations first-stage '+label+' with exact actual native/writer stopping and individually unresolved Decomposition comparison.',
        'evidence':[inspection_ref['path']+' SHA256 '+inspection_ref['sha256'],observation_ref['path']+' SHA256 '+observation_ref['sha256']],
        'current_summary':'Original015 remains active: six native successes, Logic typed pass and explicit Decomposition paired-reader RSS refusal. The current seven-page stage draft is reviewed/promoted/fresh. No whole-unit or formal/scientific acceptance.',
        'next_step':'Continue only missing registration; then the same distinct original reviewer receives the exact stopped stage, with eligible Logic leaves and the separate Decomposition source/engineering disposition.'}
    with request.open('x') as stream: json.dump(payload,stream,indent=2);stream.write('\n')
    run=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(request.relative_to(ROOT))],capture_output=True,text=True)
    output=BASE/('foundations-impl-r3-stage1-register-'+label+'-outer.json')
    with output.open('x') as stream:json.dump({'argv':run.args,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr},stream,indent=2);stream.write('\n')
    print(json.dumps({'operation':label,'returncode':run.returncode,'task_revision':state()['revision'],'evidence':ref(output)}),flush=True)
    assert run.returncode==0 and state()['revision']==1426+i
    returns.append(ref(output))
current=state();assert current['orchestration']['assignments']['G5-FOUNDATIONS-IMPL']['state']=='completed'
artifact=current['orchestration']['artifacts']['G5-FOUNDATIONS-IMPL-R3-STAGE1-RESULT']
canonical=TASKDIR/artifact['path']
assert ref(canonical)['sha256']==observation['result']['sha256'] and canonical.read_bytes()==(ROOT/observation['result']['path']).read_bytes()
out=BASE/'foundations-impl-r3-stage1-registration.json'
with out.open('x') as stream:
    json.dump({'task_revision':current['revision'],'events':returns,'inspection':inspection_ref,'observation':observation_ref,'owned_result':observation['result'],'canonical_result':ref(canonical),'scope':'Stopped positive stage registered only; original015/current independent reviews/formal acceptance and remaining original scope remain.'},stream,indent=2);stream.write('\n')
print(json.dumps({'registration':ref(out),'task_revision':current['revision']}),flush=True)
