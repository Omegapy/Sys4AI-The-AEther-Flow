"""Verify the exact stopped Foundations proposal and retain the native receipt."""

from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import subprocess
from task_operations import MANAGER, ROOT, TASK, TASK_DIR, artifact, encoded, keep, read, ref, state, task_state

p = TASK_DIR/'artifacts/orchestration/work/G6-FOUNDATIONS-SEN/round6/synthesis-v1'
sr = ref(p/'SENIOR-SYNTHESIS.json')
assert sr['sha256'] == '6bae9b7708d4ac9df55464b3e666549863f95188b6762caffbf6ff078d52653c'
load = lambda r: json.loads(read(r))
v = load(sr)
s = state()
o = s['orchestration']
assignment = o['assignments']['G6-FOUNDATIONS-SEN']
assert s['revision'] == v['task_revision'] == 1674 and o['stage'] == 'active' and assignment['state'] == 'active'
assert ref(TASK) == v['task']
assert ref(v['retained_admission']['path']) == v['retained_admission']
assert v['retained_admission']['sha256'] == v['task']['sha256']
assert v['status'] == 'complete_proposal_for_manager_inspection'
assert v['binding']['actor'] == assignment['native_id'] and v['exact_context'] == assignment['context']
assert v['effective_settings'] == {'model':'gpt-6.1-sol','effort':'max'}
assert v['native_thread'] == '01a1ccc6-c507-7e60-8edf-f32bf0cdc495'
assert v['native_turn'] == '01a1ccc6-c5c3-7f42-a350-135425e8d040'
for r in v['required_read_provenance_in_order']:
    read(r)

def exact_current(owner_task):
    with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(owner_task,TASK_DIR)):
        c = task_state.orch.candidate_set(o,'FOUNDATIONS',owner_task,ROOT,TASK_DIR)
        r = task_state.orch.review_set(o,'FOUNDATIONS',c,ROOT,TASK_DIR)
        return c,r
candidates,reviews = task_state.orch.versioned(exact_current)(s)
assert v['current_candidates'] == candidates and v['current_mapped_reviews'] == reviews
assert v['candidate_refs'] == [artifact(s,o['candidates'][x]['artifact_id']) for x in candidates]
assert v['mapped_review_refs'] == [artifact(s,o['reviews'][x]['findings']) for x in reviews]
assert [row['criterion'] for row in v['criteria']] == o['subtasks']['FOUNDATIONS']['baseline']['criteria']
for row in v['criteria']:
    assert row['proposal_disposition'].startswith('satisfied_at_') and row['next_owner_gate']
    for r in row['evidence']:
        read(r)
assert v['formal_evidence_boundary']['retained_checked_claims'] == ['G06','G07']
assert v['formal_evidence_boundary']['new_checked_claims'] == []
assert not o['subtasks']['FOUNDATIONS']['active_conflicts']
assert v['original_unit'] == 'TASK-015' and v['plan_id'] == 'PLAN-20261010-626FC890'
assert [v['coverage'][k] for k in ('selected_claims','home_owner_claims','individually_open','plan_requirements','plan_units','papers')] == [63,41,21,33,34,9]
common = load(v['common_packet'])
assert len(common['selected_inputs']) == 231
for r in common['selected_inputs']:
    read(r)

scope = ref(MANAGER/'foundations-senior-read-boundary-r1674.json')
assert load(scope)['observation'] == v['read_scope_reconciliation']
mapping = ref(MANAGER/'foundations-senior-source-mapping-r1674.json')
selected = load(mapping)['selected_artifacts']
assert selected['claim-selection.json'] == v['claim_selection']
assert selected['implementation-specification.json'] == v['implementation_proposal']
assert selected['material-dispositions.json'] == v['material_dispositions']
for r in selected.values(): read(r)
visual = ref(MANAGER/'foundations-senior-visual-freshness-r1674.json')
actual_visual = load(visual)
draft = v['native_research_draft']
assert draft['channel'] == 'research_draft' and draft['pages'] == 10
assert (draft['manifest'],draft['pdf'],draft['editable_entrypoint'],draft['all_page_observation']) == (actual_visual['manifest'],actual_visual['native_pdf'],actual_visual['source'],actual_visual['owner_all_page_record'])
assert actual_visual['actual_current_reader_result']['record'] == draft['local_layout_promotion']
for k in ('current_pointer','manifest','pdf','editable_entrypoint','local_layout_promotion','build_record'):
    read(draft[k])
for r in draft['editable_shared_fragments']: read(r)
actual_final_board = load(v['collaboration']['before_final_handoff'])
assert actual_final_board['task_revision'] == 1674 and actual_final_board['pending_material_threads'] in (0,[])
assert v['collaboration']['pending_current_material_threads'] == 0
for r in v['collaboration'].values():
    if isinstance(r,dict): read(r)
preservation = v['preservation']
for r in [preservation['original_tex'],preservation['canonical_pdf'],*preservation['checked_projector']]:
    read(r)
paper = load(common['paper_packet'])
assert paper['source'] == preservation['original_tex']
assert preservation['historical_pdf_lineage']['artifact'] == common['paper_packet']
read(paper['historical_original_pdf'])
read(paper['accepted_predecessor']['pdf'])

def matching_log(thread, predicate):
    base = Path('/Users/alex.omegapy/.codex/sessions/2026/11/11')
    paths = list(base.glob(f'*-{thread}.jsonl'))
    assert len(paths) == 1
    with paths[0].open('rb') as stream:
        stream.seek(max(0,paths[0].stat().st_size-(3<<20)))
        lines = stream.read().splitlines()
    matched = []
    for line in lines:
        try: row = json.loads(line)
        except ValueError: continue
        if predicate(row): matched.append((row,hashlib.sha256(line).hexdigest()))
    assert len(matched) == 1, len(matched)
    return matched[0]

call_id = 'call_14653075b03e48e688a7ca913a20d818'
roster, roster_line = matching_log('01a1cbbd-d550-7bb3-ba1d-9a705137b449', lambda row:
    row.get('type')=='response_item' and row['payload'].get('type')=='function_call_output' and row['payload'].get('call_id')==call_id)
receipt = {'tool':'collaboration.list_agents','result':json.loads(roster['payload']['output'])}
actual_agent = receipt['result']['agents']
assert len(actual_agent) == 1 and actual_agent[0]['agent_name'] == assignment['native_id']
assert set(actual_agent[0]['agent_status']) == {'completed'}
assert str(ROOT/sr['path']) in actual_agent[0]['agent_status']['completed']
native_terminal, terminal_line = matching_log(v['native_thread'], lambda row:
    row.get('type') == 'event_msg' and row['payload'].get('type')=='item_completed'
    and row['payload'].get('turn_id')==v['native_turn']
    and row['payload'].get('item',{}).get('type')=='CommandExecution'
    and sr['sha256'] in row['payload']['item'].get('aggregated_output',''))
cmd = native_terminal['payload']['item']
assert cmd['status'] == 'completed' and cmd['exit_code'] == 0
assert sr['path'] in cmd['aggregated_output']
actual_processes = load(v['process_terminals'])
for row in actual_processes['actual_run_records']:
    raw_run = load(row['record'])
    assert raw_run['status'] == 'passed' and raw_run['exit_code'] == row['exit'] == 0
    assert raw_run['descendants_terminal'] is row['descendants_terminal'] is True
    assert raw_run['terminal_reaped'] is row['terminal_reaped'] is True
    assert raw_run['remaining_processes'] == row['remaining_processes'] == []
assert all(row['exit']==0 for row in actual_processes['outer_exec_sessions'])
pids = sorted({v['final_writer_pid'], *actual_processes['post_run_process_table']['pids']})
ps = subprocess.run(['ps','-p',','.join(map(str,pids)),'-o','pid=,ppid=,stat='],capture_output=True,text=True)
assert ps.returncode==1 and not ps.stdout and not ps.stderr
terminal = keep('foundations-senior-actual-terminal-r1674.json', encoded({
    'observed_at':datetime.now(timezone.utc).isoformat(),'actual_receipt':receipt,
    'receipt_call_id':call_id,'receipt_log_line_sha256':roster_line,'source':sr,'child_run_terminals':v['process_terminals'],
    'actual_final_writer_terminal':{k:cmd[k] for k in ('id','process_id','status','exit_code','duration','aggregated_output')},
    'actual_final_writer_event_line_sha256':terminal_line,
    'final_process_table':{'pids':pids,'exit':ps.returncode,'stdout':ps.stdout,'stderr':ps.stderr},
    'writes_stopped':True,
}))
assert ref(TASK)==v['task'] and ref(p/'SENIOR-SYNTHESIS.json')==sr
inspection = keep('foundations-senior-manager-inspection-r1674.json', encoded({
    'task':v['task'],'task_revision':1674,'status':'passed_exact_proposal_scope',
    'handoff':sr,'native_terminal':terminal,'source_mapping':mapping,'scope_reconciliation':scope,
    'independent_visual_and_freshness':visual,'final_senior_board':v['collaboration']['before_final_handoff'],
    'candidate_ids':candidates,'review_ids':reviews,'baseline':v['baseline'],
    'criterion_observations':v['criteria'],'selected_contract':v['implementation_proposal'],
    'preservation':preservation,'selected_claims':63,'home_owner_claims':41,'individually_open_duties':21,
    'assessment':'Coherent one-home proposal. Corrected ordered projector normalization, open-domain connection, precise scalar time hypotheses and parameter-bound model transport retain actual current support. Pointwise aligned timelike scope stays conditional. Integrated input checks remain on each target. Seven disclosed grant departures excluded from final direct evidence; the team independence gates occurred before these senior-only reads.',
}))
print(json.dumps({'inspection':inspection,'terminal':terminal}))
