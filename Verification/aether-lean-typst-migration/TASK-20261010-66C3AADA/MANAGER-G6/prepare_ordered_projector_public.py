"""Bind the originating owner to the independently reviewed two-theorem public check."""

from copy import deepcopy
from datetime import datetime,timezone
import argparse
import json

import formal_check as formal
import records_v2 as records
from prepare_model_identity_public import FOLDER,LIMITS,NATIVE,ORIGIN,THREAD,covered,exact,load
from source_records import reference
from task_operations import MANAGER,ROOT,TASK,artifact,encoded,keep,ref,state,task_state

REVIEW_ARTIFACT = 'G6-FOUNDATIONS-RB-R6-ORDERED-PROJECTOR-REVIEW'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('revision',type=int)
    parser.add_argument('review_inspection_path')
    parser.add_argument('review_inspection_sha256')
    args=parser.parse_args()
    r=args.revision
    task,task_ref=state(),ref(TASK)
    assert task['revision']==r and task['status']=='open'
    o=task['orchestration']
    actor=o['assignments'][ORIGIN]
    assert actor['state']=='completed' and actor['native_id']==NATIVE and actor['round']==6
    prior=load(actor['context'][-1])
    assert prior['expected_thread_id']==THREAD and prior['work_phase']=='exact_originating_ordered_Projector_candidate'
    task_state.orch.role(actor['role'],ROOT)
    stop=exact(MANAGER/FOLDER/'foundations-originating-ordered-projector-stopped-inspection-r1784.json',
               '63de4898eb5bd2c107327771c45d02b2bca990e46c709a6675ee8e562492079d')
    stopped=load(stop)
    candidate=artifact(task,'G6-FOUNDATIONS-IMPL-R6-ORDERED-PROJECTOR-CANDIDATE')
    assert candidate['sha256']==stopped['handoff']['sha256'] and stopped['all_owned_processes_stopped']
    review=artifact(task,REVIEW_ARTIFACT)
    inspection=exact(args.review_inspection_path,args.review_inspection_sha256)
    independent=load(inspection)
    assert independent['handoff']['sha256']==review['sha256'] and independent['all_owned_processes_stopped']
    assert independent['assignment']=='G6-FOUNDATIONS-RB' and o['assignments'][independent['assignment']]['state']=='completed'
    adoption=load(stopped['adoption'])
    target=records.target(adoption['target'])
    typed=load(stopped['typed_result'])
    assert typed['status']=='positive_typed_candidate_pending_independent_reviews'
    assert stopped['target']==typed['target']==adoption['target']
    assert typed['input_closure']==stopped['input_closure'] and typed['theorem_exports']==stopped['theorem_exports']
    assert len(typed['theorem_exports'])==2 and typed['public_acceptance_calls']==0
    assert [r['declaration'] for r in target['declarations']]==typed['candidate_query']
    closure=formal._leaf(typed['input_closure'],'input_closure')
    runs=[closure[key] for key in ('candidate_compile','candidate_export','trusted_export','replay')]
    assert closure['environment']==adoption['environment'] and closure['trusted_export']==adoption['trusted_complete_export']
    reviews={kind:independent[kind] for kind in ('scientific_review','nonvacuity_review')}
    direct_reviews=[]
    for key,item in reviews.items():
        leaf=formal._leaf(item,key)
        formal._exact(leaf)
        assert leaf['decision']=='approved' and not leaf['recovery_claim']
        assert leaf['target']==adoption['target'] and leaf['source_model']==adoption['source_model']
        assert leaf['exports']==typed['theorem_exports']
        formal._exclude_trusted_writes(actor,[item,leaf['owner']['admission'],*leaf['evidence']])
        direct_reviews.extend([item,*records.refs(leaf)])
    phase=load(stopped['release'])
    assert phase['python_limits']==LIMITS and (phase['native_limits']['observed_rss_bytes'],phase['native_limits']['total_seconds'])==(8589934592,300)
    seeds=[adoption['target'],adoption['approval'],typed['input_closure'],*typed['theorem_exports'],*typed['gate_leaves'].values()]
    operative=formal._trusted_references(seeds)
    model=artifact(task,'G6-FOUNDATIONS-IMPL-R6-MODEL-IDENTITY-CURRENT-PUBLIC')
    logic=artifact(task,'G6-FOUNDATIONS-IMPL-R6-LOGIC-CURRENT-PUBLIC')
    fit=deepcopy(actor['fit'])
    reads=list(fit['reads'])
    refs=[stop,stopped['adoption'],candidate,review,inspection,typed['review_inputs'],stopped['typed_result'],model,logic,
          phase['owner_selected_retained_predecessor'],*stopped['source_preimages'],*direct_reviews]
    for item in [*operative,*refs]:
        if item['path'].startswith('/'):
            assert item['path']=='/usr/bin/sandbox-exec'
        else:
            reference(item)
            if not covered(item['path'],reads):
                reads.append(item['path'])
    formal._exclude_trusted_writes(actor,adoption['trusted_references'])
    packet=keep(f'{FOLDER}/foundations-originating-ordered-projector-public-packet-r{r}.json',encoded({
        'status':'prepared_exact_approved_two_theorem_public_check','at':datetime.now(timezone.utc).isoformat(),
        'plan_unit':'TASK-015','scope':prior['current_scope'],'acceptance':prior['acceptance'],'candidate':candidate,
        'stopped_originating_candidate':stop,'typed_candidate':stopped['typed_result'],'source_preimages':stopped['source_preimages'],
        'adoption':stopped['adoption'],'target':adoption['target'],'target_approval':adoption['approval'],
        'source_model':adoption['source_model'],'environment':adoption['environment'],'adapter':phase['adapter'],
        'input_closure':typed['input_closure'],'runs':runs,'gate_leaves':typed['gate_leaves'],'theorem_exports':typed['theorem_exports'],
        'review':review,'manager_review_inspection':inspection,**reviews,'review_direct_refs':list({x['path']:x for x in direct_reviews}.values()),
        'native_limits':phase['native_limits'],'native_profile':phase['native_profile'],'python_limits':LIMITS,
        'prior_ModelIdentity_public':model,'prior_Logic_public':logic,'known_operative_seeds':seeds,
        'known_operative_reference_count':len(operative),'owner_selected_retained_predecessor':phase['owner_selected_retained_predecessor'],
        'operations':[{'public_entry':'formal_check.publish_check','count':1}],'new_native_calls':0,
    }))
    name=f'{ORIGIN}-ordered-Projector-public-contract-r{r}.json'
    rel=(MANAGER/FOLDER/name).relative_to(ROOT).as_posix()
    reads += [packet['path'],rel]
    assert len(reads)==len(set(reads))
    fit.update(reads=reads,
               objective='Run the one exact originating public check for the two independently reviewed ordered Projector identities.',
               deliverable='One genuine installed public proof return for G06 and G07 with exact stopped receipts.',
               stop='Stop after the exact checked return or first actual bounded refusal, with complete final collaboration and process evidence.')
    task_state.orch.fit(fit,ROOT)
    before=[prior['baseline'],prior['policy'],prior['synthesis'],candidate,review,stopped['adoption'],packet]
    contract=keep(f'{FOLDER}/{name}',encoded({
        **prior,'packet':packet,'context_before_contract':before,'reads':reads,'fit':fit,
        'prior_originating_stop':stop,'independent_review':review,'work_phase':'exact_originating_ordered_Projector_public_check',
    }))
    assert contract['path']==rel
    context=[*before,contract]
    assert all(covered(item['path'],reads) for item in context)
    formal._trusted_references(seeds,reads)
    prepared=keep(f'{FOLDER}/foundations-originating-ordered-projector-public-prepared-r{r}.json',encoded({
        'status':'prepared_same_originating_exact_ordered_Projector_public_context','at':datetime.now(timezone.utc).isoformat(),
        'task':task_ref,'native':NATIVE,'thread':THREAD,'role':actor['role'],'fit':fit,'context':context,'packet':packet,
        'contract':contract,'previous_completed_projector_stop':stop,'known_operative_count':len(operative),
    }))
    print(json.dumps({'prepared':prepared,'contract':contract,'packet':packet,'operative_refs':len(operative),
                      'read_count':len(reads)}),flush=True)


if __name__=='__main__':
    main()
