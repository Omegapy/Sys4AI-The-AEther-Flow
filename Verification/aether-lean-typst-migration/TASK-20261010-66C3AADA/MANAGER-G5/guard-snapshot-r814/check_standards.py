"""Actual selected standards backend on an isolated candidate installation."""
import test_snapshot_recovery as h
from pathlib import Path
import json,hashlib,time,sys
start=time.monotonic();task,root,g=h.make_fixture(backend=True)
rows=[]
try:
    folder=root/task.folder.relative_to(task.root)
    work=folder/'artifacts/orchestration/work/solver1';work.mkdir(parents=True,exist_ok=True)
    with (work/'bulk.bin').open('wb') as out:out.truncate(256*1024*1024)
    owner=h.gs.load(root/'.agents/skills/agent-task/scripts/task_state.py','standards_fixture_task_owner')
    state=json.loads((folder/'task.json').read_text())
    response={'work_completed':['Isolated candidate Task observation'],'verification_evidence':['Actual standards backend; synthetic native fixture only.'],'user_response_summary':'Fixture','current_summary':'Fixture','next_step':'Fixture continuation','blockers':[],'open_questions':[],'relevant_files':[]}
    event={'event_id':'candidate-standards-observe','actor':'/root/manager1','execution_id':'execution1','generation':1,'kind':'assignment.observe','data':{'assignment_id':'solver1','receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/manager1/solver1','agent_status':'completed'}]}},'changes':[]}}
    t=time.monotonic();result=owner.response_transaction('orchestrate',root,root/'Tasks',state['task_id'],state['revision'],{'event':event,'response':response})
    assert result['status']=='recorded' and owner.validate_task_folder(folder)[1]==[]
    rows.append({'case':'actual_guarded_Task_transaction','status':'passed','wrapper_seconds':time.monotonic()-t,'guard':result['ontology_guard'],'fixture_only':True})
    # Current generation error must retain no mutation after real structural gate.
    state=json.loads((folder/'task.json').read_text());before=hashlib.sha256((folder/'task.json').read_bytes()).hexdigest()
    bad=json.loads(json.dumps(event));bad['event_id']='candidate-invalid-generation';bad['generation']=0
    try:owner.response_transaction('orchestrate',root,root/'Tasks',state['task_id'],state['revision'],{'event':bad,'response':response});raise AssertionError('accepted invalid generation')
    except owner.TaskError as e:rows.append({'case':'invalid_generation','status':'passed','observed_code':e.code,'fixture_only':True})
    assert hashlib.sha256((folder/'task.json').read_bytes()).hexdigest()==before
    # A non-Task owner still reads the complete canonical Task authority context.
    trd=h.gs.load(root/'.agents/skills/to-trd/scripts/trd.py','standards_fixture_trd_owner')
    payload=json.loads((root/'.agents/skills/to-trd/assets/example-input.json').read_text())
    t=time.monotonic();result=trd.Store(root).create(payload)
    rows.append({'case':'actual_guarded_TRD_transaction_with_large_Task_work','status':'passed','wrapper_seconds':time.monotonic()-t,'guard':result['ontology_guard'],'fixture_only':True})
    selected=work/'selected.txt';selected.write_text('before')
    args={'command':'orchestrate','project_root':root,'tasks_root':root/'Tasks','selector':state['task_id'],'expected_revision':state['revision'],'raw_payload':{'event':{**event,'event_id':'unused-read-only-valid-event'},'response':response},'input_file':selected.relative_to(root).as_posix()}
    facts=g.schema_check(owner.__dict__,'task','response_transaction',root,args)
    decision=g.begin_action(root,'task','response_transaction',args,['Tasks'],_observed=facts)
    selected.write_text('after')
    try:decision.recheck(targets=False);raise AssertionError('lost explicit input')
    except g.GuardError as e:assert e.code=='guard_stale';rows.append({'case':'actual_backend_then_explicit_work_staleness','status':'passed','observed_code':e.code,'evaluation_seconds':decision.evaluation_seconds,'budget_seconds':decision.evaluation_budget_seconds,'fixture_only':True})
    result={'status':'passed','engine_sha256':g.ENGINE_SOURCE_SHA256,'backend':'actual-selected-standards','fixture_only':True,'native_proof_or_PDF_calls':0,'elapsed_seconds':time.monotonic()-start,'observations':rows,'limit':'This smaller isolated Task verifies actual backend/owner behavior, not current Task814 timing or native authority.'}
    (h.STAGE/'evidence/standards-fixture-results01.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'passed','observations':len(rows),'elapsed_seconds':result['elapsed_seconds']}))
finally:task.tearDown()
