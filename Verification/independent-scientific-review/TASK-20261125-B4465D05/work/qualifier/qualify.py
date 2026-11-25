"""Run the installed formal owner's qualification with fixed test fixtures and a current lease."""
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys
import traceback

ROOT = Path.cwd().resolve()
sys.path.insert(0, str(ROOT / 'tools/physics'))
import formal_check as formal
import native_delivery as delivery
import run_confined as native
from source_records import admitted_scope, load_json, reference, task_record

TASK_DIR = next((ROOT/'Tasks').glob('*--B4465D05'))
BINDING = dict(task_path=str((TASK_DIR/'task.json').relative_to(ROOT)),
    assignment='qualifier',actor='/root/review_manager/qualifier',execution='independent-review-20261125',generation=1)
OUT = ROOT/'Verification/independent-scientific-review/TASK-20261125-B4465D05/work/qualifier'
SCOPE = ROOT/'Verification/aether-lean-typst-migration/TASK-20261125-B4465D05/work/qualifier'
PROFILE = ROOT/'control_records/physics/native-profiles/independent-review-B4465D05-v1.json'
POLICY = TASK_DIR/'artifacts/orchestration/formal_board_policy.json'
POLICY_SHA = 'cbbcaf914bcd0a4dd190ab730a5cb8bdfad2e4656687168456c704b53e270543'
BOUNDARY_ROUTE = ROOT/'Verification/aether-human-readable-workflow/TASK-20261115-13533EC8/work/part-runtime-qualifier/qualify_selected_runtime.py'
IMPORT_ROUTE = ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/retired-tex-source-qualification/qualify_native_only_v2.py'

def at():
    return datetime.now(timezone.utc).isoformat()

def route(name,path):
    import importlib.util
    module_spec=importlib.util.spec_from_file_location(name,path)
    loaded=importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(loaded)
    return loaded

def board(point):
    args=[sys.executable,'-B',str(ROOT/'.agents/skills/collaborate/scripts/collaborate.py'),
          '--project-root',str(ROOT),'--task-path',BINDING['task_path'],'--assignment',BINDING['assignment'],
          '--actor',BINDING['actor'],'--execution',BINDING['execution'],'--generation','1',
          '--policy-path',str(POLICY.relative_to(ROOT)),'--policy-sha256',POLICY_SHA,'list','--unread','--items','20']
    call=subprocess.run(args,capture_output=True,text=True)
    if call.returncode:raise RuntimeError(call.stdout+call.stderr)
    result=json.loads(call.stdout)
    return delivery.save(OUT/(point+'.json'),dict(observed_at=at(),point=point,result=result))

def main():
    assert admitted_scope(BINDING)==SCOPE
    assignment=task_record(BINDING)['orchestration']['assignments']['qualifier']
    assert assignment['native_id']==BINDING['actor'] and assignment['state']=='active' and assignment['role_reads']
    assert native.native_ref(POLICY)['sha256']==POLICY_SHA
    SCOPE.mkdir(parents=True,exist_ok=True)
    OUT.mkdir(parents=True,exist_ok=True)
    board_refs=[board('before-start')]
    source_context=assignment['context']
    for r in source_context:reference(r)
    previous={p.name:native.native_ref(p) for p in PROFILE.parent.glob('*.json')}
    result=dict(schema_version=1,kind='independent_review_runtime_qualification',binding=BINDING,
                assignment_baseline=assignment['baseline'],role=assignment['role'],source_context=source_context,
                started_at=at(),profile=None,native_qualification=None,import_qualification=None,
                selection=native.NATIVE_SELECTION,scope=str(SCOPE.relative_to(ROOT)),script=native.native_ref(Path(__file__).resolve()),
                reused_routines=[native.native_ref(BOUNDARY_ROUTE),native.native_ref(IMPORT_ROUTE)],
                source_role='Existing controlled fixtures with a fresh owner, profile, observations and qualified suite.',
                board_checkpoints=board_refs,stages={},limitations=['These engineering checks concern the native environment and importer. Scientific declarations require separate production and model review.'])
    stage='profile'
    observed={};fixtures={}
    try:
        cut=route('review_boundary_routine',BOUNDARY_ROUTE)
        imp=route('review_import_routine',IMPORT_ROUTE)
        board_refs.append(board('before-shared-interface'))
        manifest=load_json(reference(cut.OLD_MANIFEST))
        result['fixture_manifest']=cut.OLD_MANIFEST
        result['profile']=native.create_native_profile(PROFILE,BINDING, purpose='pilot_calibrated',
            limits={'observed_rss_bytes':8<<30,'staging_output_bytes':2000000000})
        result['stages'][stage]='validated'
        print('Prepared profile', result['profile'],flush=True)
        stage='runtime_inventory'
        session=native.NativeSession(result['profile'],binding=BINDING)
        result['runtime_inventory']=session.inventory
        result['stages'][stage]='verified'
        print('Current runtime closure',session.inventory,flush=True)
        stage='native_qualification'
        work,owner=formal._producer(BINDING,'independent-review-qualification-v1')
        result['native_qualification']=cut.native_checks(work,session,owner,result['profile'],manifest,observed,fixtures)
        result['stages'][stage]='passed'
        print('Native qualification passed',result['native_qualification'],flush=True)
        stage='trusted_import'
        for name in ('NativeImportProbe.lean','NativeImportControl.lean'):
            fixtures[name]=delivery.durable(work/name,reference(manifest['fixtures'][name]).read_bytes())
        result['import_qualification']=imp.imports(work,BINDING,result['profile'],session,fixtures,result['native_qualification'])
        result['stages'][stage]='passed'
        print('Trusted import passed',result['import_qualification'],flush=True)
        result['status']='passed'
    except Exception as exc:
        result['status']='blocked'
        result['failed_stage']=stage
        result['stages'][stage]='blocked'
        result['exception']=type(exc).__name__+': '+str(exc)
        result['error_chain']=[]
        cause=exc
        while cause:
            result['error_chain'].append(type(cause).__name__+': '+str(cause))
            cause=cause.__cause__
        print('Qualification held at',stage,repr(exc),flush=True)
        traceback.print_exc()
    result['boundary_cases']=observed
    result['inputs_used']=fixtures
    result['run_leaves']=[native.native_ref(p) for p in sorted(SCOPE.glob('native-*/*')) if p.is_file() and p.name in ('execution.json','run.json','native-qualification.json','import-qualification.json')]
    board_refs.append(board('before-final-version'))
    result['prior_profiles_preserved']=all(native.native_ref(PROFILE.parent/name)==ref for name,ref in previous.items())
    assert result['prior_profiles_preserved']
    board_refs.append(board('before-handoff'))
    result['finished_at']=at()
    r=delivery.save(OUT/'qualification-result.json',result)
    print('Final evidence',r,flush=True)
    return 0 if result['status']=='passed' else 2

if __name__=='__main__':raise SystemExit(main())
