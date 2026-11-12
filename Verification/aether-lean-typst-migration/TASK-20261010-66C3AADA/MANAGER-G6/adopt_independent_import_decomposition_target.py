"""Adopt the exact independently inspected Decomposition target for the selected runtime."""

from datetime import datetime,timezone
from threading import Event
import argparse
import json
import os
import sys
import time

import formal_check as formal
import records_v2 as records
from adopt_foundations_ordered_projector import write
from prepare_model_identity_public import FOLDER,exact,load
from record_originating_ordered_projector import current_rows
from run_confined import _supervise_native,native_profile
from source_records import task_record
from task_operations import MANAGER,ROOT,TASK,encoded,keep,read,ref,state

OWNER='G6-FOUNDATIONS-INTEGRATION-TARGETS'
SUBTASK='FOUNDATIONS-INTEGRATION-TARGETS'
RESULT='G6-RESULT-FOUNDATIONS-INDEPENDENT-DECOMPOSITION-DISJOINT-IMPORTS'


def adopt(revision,inspection_ref):
    task,task_ref=state(),ref(TASK)
    assert task['revision']==revision and task['status']=='open'
    o=task['orchestration']
    st=o['subtasks'][SUBTASK]
    assert st['round']==5 and st['verified'][-1]['result_id']==RESULT
    assert inspection_ref in st['verified'][-1]['inspection']
    assert o['assignments'][OWNER]['state']=='completed'
    inspected=load(inspection_ref)
    assert inspected['status']=='passed_exact_stopped_independent_Decomposition_disjoint_import_inspection'
    assert inspected['all_owned_processes_stopped'] and inspected['assignment']==OWNER
    chain=load(exact(MANAGER/FOLDER/'foundations-projector-decomposition-exact-chain-r1737.json',
                     'f7d3b97896b34ad1af4fabc03161bf21b128367b28c374e77b78d2493f355809'))
    old=chain['decomposition']
    trusted_compile=inspected['trusted_template_compile']
    trusted_export=inspected['trusted_template_export']
    witness_compile=inspected['witness_compile']
    witness_export=inspected['witness_export']
    witness_replay=inspected['witness_replay']
    import_refs=inspected['exact_current_ordered_imports']
    assert len(import_refs)==2
    selected=chain['selected_new_profile']
    boundary=chain['selected_new_boundary']
    preflight=load(exact(MANAGER/FOLDER/'foundations-current-decomposition-dependent-input-preflight-r1780.json',
                         '77f69e0496e54a4366c699b6e038d538da86e1334807889490f811dd125e27e4'))
    assert import_refs[1]==preflight['expected_exact_import_order'][1]
    assert import_refs[0]==inspected['independent_RestSpace_compile']
    release=load(inspected['release'])
    space,space_obs,space_owner=formal._execution(import_refs[0])
    assert space['phase']=='compile' and space['profile']==selected and space['qualification']==boundary
    assert space_owner['assignment_id']==OWNER and space['imports']==[import_refs[1]]
    assert space['sources']==[release['canonical_RestSpace_source']]
    assert space_obs['exit_code']==0 and space_obs['terminal_reaped'] and space_obs['descendants_terminal']
    assert not space_obs['remaining_processes'] and not space_obs['errors']
    object_hashes={item['path'].split('/stage/',1)[1]:item['sha256'] for item in space['objects'] if '/stage/' in item['path']}
    assert object_hashes==release['expected_RestSpace_object_hashes']
    old_comparison=load(release['original_comparison'])
    assert inspected['full_carrier_raw_sha256']==old_comparison['carrier']['exact_original_raw']['sha256']
    assert witness_compile==preflight['retained_projector_witness_compilation']
    assert witness_replay==preflight['retained_projector_witness_replay']
    by_phase=(('compile',trusted_compile,import_refs),('export',trusted_export,import_refs),
              ('compile',witness_compile,[import_refs[1]]),('export',witness_export,[import_refs[1]]),
              ('replay',witness_replay,[import_refs[1]]))
    runs=[]
    for phase,item,imports in by_phase:
        run,obs,owner=formal._execution(item)
        assert run['phase']==phase and run['profile']==selected and run['qualification']==boundary
        assert run['imports']==imports and owner['assignment_id']==OWNER
        assert obs['exit_code']==0 and obs['terminal_reaped'] and obs['descendants_terminal']
        assert not obs['remaining_processes'] and not obs['errors']
        runs.append(run)
    compile_run,export_run,wcompile,wexport,wreplay=runs
    assert compile_run['sources']==export_run['sources']==[preflight['independent_template']]
    assert export_run['compile']==trusted_compile and export_run['objects']==compile_run['objects']
    assert export_run['output']['sha256']==inspected['full_carrier_raw_sha256']
    assert wcompile['sources']==wexport['sources']==wreplay['sources']==[preflight['witness_source']]
    assert wexport['compile']==wreplay['compile']==witness_compile
    assert wexport['objects']==wreplay['objects']==wcompile['objects']
    assert wexport['output']['sha256']==preflight['expected_witness_raw_sha256']
    assert export_run['request']['selected']==load(preflight['trusted_query'])
    assert wexport['request']['selected']==load(preflight['original_witness_complete_query'])
    target=records.target(old['target'])
    names=[item['declaration'] for item in target['declarations']]
    assert names==preflight['four_selected_declarations'] and len(names)==4
    header,count,rows=current_rows(export_run['output'],names)
    assert header['scope']=='complete-module' and len(header['selected'])==133
    for item in target['declarations']:
        row=rows[item['declaration']]
        t=formal._leaf(item['elaborated_type'],'elaborated_type')
        assert row['kind']==item['declaration_kind']=='theorem' and row['origin']==item['module']
        assert row['type']==t['expression'] and row['universes']==t['universes']
        assert item['target_specification_source']==preflight['independent_template']

    manager=o['assignments'][o['manager_id']]
    binding={'task_path':task_ref['path'],'assignment':o['manager_id'],'actor':o['writer'],
             'execution':o['execution_id'],'generation':o['generation']}
    assert task_record(binding)==task and manager['native_id']==binding['actor']
    label=f'foundations-decomposition-target-adoption-r{revision}'
    admission=keep(f'{label}-manager-admission-{task_ref["sha256"]}.json',read(task_ref))
    owner={'binding':binding,'admission':admission,'baseline':manager['baseline']}
    records.manager_owner(owner)
    output=MANAGER/label
    output.mkdir()
    old_env=load(old['historical_environment'])
    assert old_env['adapter']==ref('tools/physics/formal_check.py')
    assert all(row['serializer']==old_env['serializer'] for row in target['declarations'])
    env=write(output,'environment.json',{
        **old_env,'profile':selected,'qualification':boundary,
        'import_qualification':chain['selected_new_import_qualification'],'trusted_module':trusted_compile,
        'additional_imports':import_refs,
    },formal_kind='environment')
    formal._environment(env)

    model=formal._leaf(target['source_model'],'source_model')
    historical_witness,=model['admissibility']
    w=load(historical_witness)
    assert w['witness_source']==preflight['witness_source']
    new_witness=write(output,'admissibility.json',{
        **w,'compilation':witness_compile,'complete_export':witness_export,'replay':witness_replay,
        'independent_scientific_nonvacuity_approval':False,
    })
    source_model=write(output,'source-model.json',{**model,'admissibility':[new_witness]},formal_kind='source_model')
    question=load(target['question'])
    assert question['admissible_models']['evidence']==[historical_witness]
    question['admissible_models']['evidence']=[new_witness]
    records.question(question)
    question_ref=write(output,'question.json',question,record_kind='question')

    policy=load(target['trust_policy'])
    inventory=formal._leaf(policy['native_mechanism_inventory'],'native_inventory')
    runner='tools/physics/run_confined.py'
    assert sum(item['path']==runner for item in inventory['sources'])==1
    inventory['sources']=[ref(runner) if item['path']==runner else item for item in inventory['sources']]
    formal._exact(inventory)
    inv=write(output,'native-mechanisms.json',inventory,formal_kind='native_inventory')
    limitations=[
        'The four exact theorems have pointwise ordered real bilinear scope with positive c and timelike normalization.',
        'The finite product-space witness uses the exact current shared RestProjectorModel.',
        'The target keeps signature, dimension, curvature, global slicing and physical source recovery outside this scope.',
        'This exact target approval binds statements, environment and trust. Originating proof and mapped scientific/nonvacuity review are separate.',
    ]
    review=load(policy['review'])
    review.update(owner=owner,environment=env,native_inventory=inv,decision='approved',limitations=limitations)
    trust=write(output,'trust-review.json',review,formal_kind='trust_review')
    records.manager_owner(owner,record=trust)
    assert set(policy['permitted'])==formal.ALLOWED_AXIOMS and 'sorryAx' in policy['forbidden']
    assert policy['native_trust']=='forbidden'
    policy_ref=write(output,'axiom-policy.json',{
        **policy,'policy_id':'foundations-decomposition-trust-policy-g6',
        'trusted_execution_closure':env,'native_mechanism_inventory':inv,'review':trust,
    },record_kind='axiom_policy')
    target_ref=write(output,'target.json',{
        **target,'target_id':'foundations-decomposition-theorems-g6','environment_closure':env,
        'question':question_ref,'source_model':source_model,'trust_policy':policy_ref,
    },record_kind='frozen_target')
    records.target(target_ref)
    approval=write(output,'target-approval.json',{
        'schema_version':2,'target':target_ref,'owner':owner,'decision':'approved',
        'evidence':[env,source_model,new_witness,inv,trusted_export],'limitations':limitations,
    },record_kind='target_approval')
    records.manager_owner(owner,record=approval)
    protected=formal._trusted_references([target_ref,approval,trust,inv])
    for worker in o['assignments'].values():
        if worker['subtask_id']=='FOUNDATIONS' and worker['generation']==6 and worker['function'] in {'solver','implementer'}:
            formal._exclude_trusted_writes(worker,protected)
    assert ref(TASK)==task_ref
    result=write(output,'adoption.json',{
        'status':'exact_current_independent_Decomposition_target_adopted','at':datetime.now(timezone.utc).isoformat(),
        'task_adoption_sha256':task_ref['sha256'],'revision':revision,'inspection':inspection_ref,'owner':owner,
        'target':target_ref,'approval':approval,'environment':env,'question':question_ref,'source_model':source_model,
        'admissibility':new_witness,'trust_review':trust,'trust_policy':policy_ref,'trusted_complete_export':trusted_export,
        'ordered_current_imports':import_refs,'trusted_references':protected,'selected_theorem_names':names,
        'trusted_rows':count,'historical_target_preserved':old['target'],'limitations':limitations,
    })
    print(json.dumps(result),flush=True)


def supervise(revision,inspection_ref):
    task_ref=ref(TASK)
    inspected=load(inspection_ref)
    release=load(inspected['release'])
    profile=release['selected_profile']
    limits=native_profile(profile)['limits']
    assert (limits['observed_rss_bytes'],limits['total_seconds'])==(8589934592,300)
    prefix=f'{FOLDER}/manager-decomposition-target-r{revision}'
    stage=MANAGER/f'{prefix}-stage'
    stage.mkdir()
    argv=[str(ROOT/'.venv/bin/python'),'-B',__file__,str(revision),inspection_ref['path'],inspection_ref['sha256'],'--worker']
    env={'PATH':'/usr/bin:/bin','PYTHONPATH':f'{MANAGER}:{ROOT/"tools/physics"}','LANG':'en_US.UTF-8'}
    obs,started=_supervise_native(argv,env,cwd=ROOT,staging=stage,limits=limits,timeout=limits['total_seconds'],cancel=Event())
    terminal=keep(f'{prefix}-terminal.json',encoded({
        'status':obs['status'],'at':datetime.now(timezone.utc).isoformat(),'task':task_ref,'inspection':inspection_ref,
        'script':ref(__file__),'elapsed_seconds':time.monotonic()-started,'supervisor_pid':os.getpid(),'observations':obs,
        'profile':profile,'limits':limits,'prior_independent_import_trust_refusal':release['trust_boundary_refusal'],
    }))
    print(json.dumps({'terminal':terminal,'stdout':obs['stdout'],'stderr':obs['stderr']}),flush=True)
    assert ref(TASK)==task_ref and obs['status']=='passed' and obs['exit_code']==0
    assert obs['terminal_reaped'] and obs['descendants_terminal'] and not obs['remaining_processes']


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('revision',type=int)
    parser.add_argument('inspection_path')
    parser.add_argument('inspection_sha256')
    parser.add_argument('--worker',action='store_true')
    args=parser.parse_args()
    inspection=exact(args.inspection_path,args.inspection_sha256)
    if args.worker:
        adopt(args.revision,inspection)
    else:
        supervise(args.revision,inspection)
