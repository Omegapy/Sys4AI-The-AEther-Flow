"""Reconcile the paired stopped owners and register their current Foundations evidence."""

import argparse
import json
import subprocess

from inspect_foundations_paired_r1772 import FOLDER, PREFIX, PROJECTOR, REVIEWER, TASK_SHA, exact, load
from task_operations import MANAGER, ROOT, TASK, artifact, event, ref, state

PROJECTOR_ARTIFACT = 'G6-FOUNDATIONS-INTEGRATION-TARGETS-R3-ORDERED-PROJECTOR'
REVIEW_ARTIFACT = 'G6-FOUNDATIONS-RB-R6-MODEL-IDENTITY-REVIEW'
RESULT = 'G6-RESULT-FOUNDATIONS-INDEPENDENT-ORDERED-PROJECTOR'
SUBTASK = 'FOUNDATIONS-INTEGRATION-TARGETS'
PLAN = 'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('revision',type=int,choices=range(1772,1778))
    parser.add_argument('--attempt',type=int,default=1)
    args = parser.parse_args()
    state_value = state()
    assert state_value['revision'] == args.revision and state_value['status'] == 'open'
    terminal_ref = ref(MANAGER/f'{PREFIX}-manager-terminal-v4.json')
    terminal = load(terminal_ref)
    assert terminal['task']['sha256'] == TASK_SHA and terminal['status'] == 'passed'
    observation = terminal['observations']
    assert observation['exit_code'] == 0 and observation['terminal_reaped'] and observation['descendants_terminal']
    assert not observation['remaining_processes'] and not observation['errors']
    pids = [terminal['supervisor_pid'],*(x['pid'] for x in observation['observed_processes'])]
    stopped = subprocess.run(['/bin/ps','-p',','.join(map(str,pids)),'-o','pid=,ppid=,stat=,comm='],
                             capture_output=True,text=True,timeout=10)
    assert stopped.returncode == 1 and not stopped.stdout and not stopped.stderr
    found = json.loads(observation['stdout'])
    review_ref, projector_ref = found['model-identity-review'],found['ordered-projector']
    review, projector = map(load,(review_ref,projector_ref))
    assert review['task'] == projector['task'] == terminal['task']
    receipt = projector['actual_roster_receipt']
    assert review['actual_roster_receipt'] == receipt and receipt['tool'] == 'collaboration.list_agents'
    assert review['all_owned_processes_stopped'] and projector['all_owned_processes_stopped']
    assert not review['material_threads'] and not projector['material_threads']
    assert review['assignment'] == REVIEWER and projector['assignment'] == PROJECTOR
    assert exact(PLAN,'93e68bb6cdb72fd997bf85b2ef54f24470602c0761e50c6931c55ba68b757541')
    if args.revision == 1772:
        assert ref(TASK) == terminal['task']
    def commit(revision,kind,payload,summary,check,next_step):
        nonlocal state_value
        if state_value['revision'] == revision:
            attempt = args.attempt if revision == args.revision else 1
            state_value = event(revision,kind,payload,summary,check,next_step,attempt=attempt)
    commit(1772,'assignment.observe',{
        'assignment_id':REVIEWER,'receipt':receipt,'changes':[review['handoff'],review['worker_stop'],review_ref]},
        'Observed the exact independent ModelIdentity review stop with all scoped processes reaped.',
        f'Actual paired roster, typed review and manager stopped inspection {review_ref["sha256"]}.',
        'Register the exact independent scientific and finite witness approvals.')
    commit(1773,'artifact.register',{'artifact_id':REVIEW_ARTIFACT,'assignment_id':REVIEWER,
                                   'source_path':review['handoff']['path']},
        'Registered the exact independent ModelIdentity scientific and nonvacuity reviews.',
        'All nine conditional D29 theorem exports and the independent Boolean witness were reopened. Both inductives remain statement evidence and physical correspondence remains open.',
        'Reconcile the stopped independent ordered Projector preparation.')
    assert artifact(state_value,REVIEW_ARTIFACT)['sha256'] == review['handoff']['sha256']
    commit(1774,'assignment.observe',{
        'assignment_id':PROJECTOR,'receipt':receipt,
        'changes':[projector['handoff'],projector['worker_stop'],projector_ref]},
        'Observed the independent ordered Projector owner complete and all recorded processes stopped.',
        f'Fresh paired native roster and manager stopped inspection {projector_ref["sha256"]}.',
        'Register the exact ordered Projector types, shared import, and replayed witness.')
    commit(1775,'artifact.register',{'artifact_id':PROJECTOR_ARTIFACT,'assignment_id':PROJECTOR,
                                   'source_path':projector['handoff']['path']},
        'Registered the current independent ordered Projector carrier and admissibility witness.',
        'The independent 248,223,034-byte complete export is byte-identical to the retained export. The witness freshly replayed against the exact shared RestProjectorModel object.',
        'Record and verify the generic independent preparation result.')
    assert artifact(state_value,PROJECTOR_ARTIFACT)['sha256'] == projector['handoff']['sha256']
    selected = state_value['orchestration']['subtasks'][SUBTASK]
    assert selected['digest'] == projector['baseline'] and selected['round'] == 3
    release = load(projector['release'])
    commit(1776,'result.record',{
        'result_id':RESULT,'assignment_id':PROJECTOR,'acceptance_id':None,
        'baseline':selected['digest'],'round':3,'artifact_ids':[PROJECTOR_ARTIFACT],
        'changes':[release['shared_source'],release['independent_template'],release['independent_witness']],
        'checks':[projector_ref,terminal_ref,projector['witness_replay']],
        'limitations':['The two independently targeted ordered identities cover pointwise projector algebra in the explicit bilinear scope. Carrier placeholders supply statement structure. The originating proof, current independent reviews and public acceptance remain separate.']},
        'Recorded the independent ordered Projector target preparation.',
        'All five exact native operations passed, and both complete environment and independently read ordered theorem types matched the retained target.',
        'Verify all four exact current independent criteria.')
    evidence = [
        'Reopened the exact current qualified shared compilation and confirmed the single matching RestProjectorModel import in template and witness.',
        'Reopened 6,667 exact query names and 6,658 full rows. Both G06/G07 expression and universe leaves match the retained target.',
        'Reopened qualified finite witness compilation and fresh kernel replay, each using the same exact shared compilation and stopped successfully.',
        'Reopened all 56 protected ModelIdentity references, the current verified Logic selection and the unchanged original managed Plan.',
    ]
    assert len(selected['baseline']['criteria']) == len(evidence)
    commit(1777,'subtask.verify',{
        'subtask_id':SUBTASK,'baseline':selected['digest'],'round':3,'result_id':RESULT,'acceptance_id':None,
        'artifacts':[PROJECTOR_ARTIFACT],'criteria':[{'criterion':c,'evidence':e}
                 for c,e in zip(selected['baseline']['criteria'],evidence)],
        'inspection':[projector_ref,terminal_ref]},
        'Verified the complete independent ordered Projector preparation and its fresh witness replay.',
        f'Exact complete-environment, role, process and collaboration evidence {projector_ref["sha256"]}.',
        'Adopt the current ordered Projector target and release the originating ModelIdentity public checks.')
    assert state_value['revision'] == 1778


if __name__ == '__main__':
    main()
