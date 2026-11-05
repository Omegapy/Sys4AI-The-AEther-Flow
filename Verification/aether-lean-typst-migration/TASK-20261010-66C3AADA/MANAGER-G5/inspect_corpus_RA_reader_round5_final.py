"""Inspect actual RA R5 revision-required handoff; no validator/native replay."""
from operate import *
from datetime import datetime, timezone

W = TASKDIR / 'artifacts/orchestration/work'
p = W / 'G5-CORPUS-RA/round5'
s = state()
task = ref(TASKDIR / 'task.json')
assert s['revision'] == 1558 and task['sha256'] == '7569bbb419ee1d7d519535397f8e7319a0cfbd211e749e23f0c1e389a9acb0c7'
st = s['orchestration']['subtasks']['CORPUS-INVENTORY']
assert st['round'] == 5
checked = {}


def verify(r):
    rr = {k: r[k] for k in ('path', 'sha256')}
    assert ref(rr['path']) == rr, rr
    size = (ROOT / rr['path']).stat().st_size
    if 'bytes' in r:
        assert size == r['bytes']
    checked[(rr['path'], rr['sha256'])] = size
    return (ROOT / rr['path']).read_bytes()


def refs(v):
    if isinstance(v, dict):
        if isinstance(v.get('path'), str) and isinstance(v.get('sha256'), str):
            verify(v)
        for x in v.values():
            refs(x)
    elif isinstance(v, list):
        for x in v:
            refs(x)


def read(path):
    return json.loads(verify(ref(path)))


result = read(p / 'review-result.json')
assert ref(p / 'review-result.json')['sha256'] == 'd0c0fa9a5ea45543d50ba3e433068164884d4d547435d13e4c3ceb92916bcc10'
refs(result)
assert result['round'] == 5 and result['assignment_id'] == 'G5-CORPUS-RA'
assert result['candidate_id'] == 'G5-CANDIDATE-CORPUS-A-R5'
assert result['verdict'] == 'revision_required'
assert [x['criterion'] for x in result['criteria']] == st['baseline']['criteria']
assert [x['verdict'] for x in result['criteria']] == ['revision_required', 'pass', 'pass']
assert [x['id'] for x in result['mandatory_findings']] == ['RA-R5-01']
assert result['optional_improvements'] == []
finding = result['mandatory_findings'][0]
index = json.loads(verify(finding['source']))
assert finding['json_pointer'] == '/remaining' and index['remaining'] == finding['observed']
terminal_ref = ref(BASE / 'corpus-RA-reader-round5-terminal-observation.json')
terminal = read(BASE / 'corpus-RA-reader-round5-terminal-observation.json')
assert terminal['receipt']['tool'] == 'collaboration.list_agents'
assert terminal['receipt']['result']['agents'] == [{'agent_name': result['native_id'], 'agent_status': 'completed'}]
writer = read(p / 'final-writer-terminal.json')
assert writer['actual_returns'][-1]['exit_code'] == 0 and writer['actual_returns'][-1]['chunk_id'] == '610510'
writer_output = json.loads(writer['actual_returns'][-1]['output'])
assert writer_output['review'] == ref(p / 'review-result.json') and writer_output['writer_pid'] == 98929
assert writer['remaining_owned_process_handles'] == []
assert writer['actual_writer_process_absence']['exit_code'] == 1 and writer['actual_writer_process_absence']['output'] == ''
preserve = read(p / 'terminal-and-final-bindings.json')
assert preserve['mismatches'] == [] and preserve['checked_reference_count'] == len(preserve['checks']) == 467
for rr in preserve['checks']:
    verify(rr)
assert preserve['remaining_native_or_helper_handles'] == []
assert preserve['actual_process_observation']['returncode'] == 1 and preserve['actual_process_observation']['stdout'] == ''
assert preserve['task_identity_metadata_only']['sha256'] == task['sha256']
audit = read(p / 'current-inventory-audit.json')
assert audit['errors'] == [] and audit['prior_own_A_core_differences'] == {} and audit['added_accepted_common_claims'] == []
assert audit['counts']['claims'] == 138 and audit['counts']['source_requirements'] == 220 and audit['counts']['dependency_mirrors'] == 452
assert len(audit['consumer_checks']) == 16
semantic = read(p / 'review-data.json')
refs(semantic)
assert semantic['verdict'] == 'revision_required' and semantic['mandatory_findings'] == result['mandatory_findings']
assert semantic['sixteen_consumer_duties'] == audit['consumer_checks'] and semantic['current_packet_summary'] == audit['packet_checks']
app = read(p / 'support-applicability.json')
refs(app)
assert app['exit_code'] == 0 and app['own_v2_validate_invocations'] == app['native_jobs'] == 0
assert app['common_reuse']['checked_refs'] == 1796 and app['common_reuse']['checked_bytes'] == 4873118991
assert app['common_reuse']['mismatches'] == []
for rr in app['uncovered_public_readers']:
    v = json.loads(verify(rr))
    assert v.get('exit_code', v.get('returncode')) == 0
affected = read(p / 'affected-evidence-check.json')
assert affected['same_source_assumptions'] and affected['all_138_candidate_reuse_rows_checked']
assert affected['target_changed_fields'] == ['environment_closure', 'target_id', 'trust_policy']
for row in affected['type_checks']:
    assert row['whole_type_carrier_equal'] and row['expression_universe_kind_schema_exact']
    assert row['serializer_changed_fields'] == [] and row['export_changed_fields'] == ['environment_closure', 'target']
    assert verify(row['old_type']) == verify(row['current_type'])
impl = read(p / 'implementation-contract-check.json')
assert impl['status'] == 'passed_with_separate_index_remaining_text_finding_RA_R5_01'
assert impl['selected_lists_match'] and impl['no_current_acceptance_or_synthesis_fabricated']
shell = read(p / 'execution-terminals.json')
for key in ('build', 'promotion', 'freshness', 'final_handoff', 'final_pending'):
    assert shell[key][-1]['exit_code'] == 0 and 'session_id' not in shell[key][-1]
for name in ('build-exec.json', 'promote-exec.json'):
    v = read(p / name)
    assert v['exit_code'] == 0 and v['stderr'] == '' and v['process_terminal']
accepted_ref = result['delivery']['record']
accepted = json.loads(verify(accepted_ref))
refs(accepted)
attempt = json.loads(verify(accepted['candidate']))
assert attempt['candidate'] is None and attempt['layout_review'] is None
assert attempt['state'] == 'pending_review' and accepted['state'] == 'accepted'
assert accepted['layout_review'] == ref(p / 'layout-review.json')
assert {k:v for k,v in accepted.items() if k not in ('candidate','layout_review','state')} == {k:v for k,v in attempt.items() if k not in ('candidate','layout_review','state')}
pointer = read(p / 'delivery/current.json')
assert pointer['record'] == accepted_ref and pointer['state'] == 'current'
fresh = read(p / 'freshness-result.json')['result']
assert fresh['record'] == accepted_ref and fresh['status'] == 'current' and fresh['checkpoint'] == 'final_delivery'
assert len(accepted['documents']) == 1
doc = accepted['documents'][0]
assert doc['page_count'] == len(doc['page_previews']) == 3
docdir = (ROOT / doc['detail']['path']).parent
detail = json.loads(verify(doc['detail']))
refs(detail)
page_meta = read(docdir / 'pages/inspection.json')
assert page_meta['metadata']['author'] == page_meta['metadata']['creationDate'] == '' and page_meta['page_count'] == 3
jobs = []
for name in ('compile-run.json', 'query-run.json', 'pdf-run.json'):
    j = read(docdir / name)
    assert j['status'] == 'passed' and j['exit_code'] == 0 and j['terminal_reaped'] and j['descendants_terminal']
    assert not j['descendant_inventory_unknown'] and not j['remaining_processes'] and not j['errors']
    verify(j['profile']); verify(j['qualification'])
    jobs.append(ref(docdir / name))
for name in ('checkpoint-final-handoff.json', 'checkpoint-final-pending.json'):
    cp = read(p / name)
    assert cp['exit_code'] == 0
    body = json.loads(cp['stdout'])
    assert body['remaining'] == 0 and body.get('items', body.get('requests')) == []
pids = preserve['known_owned_pids'] + [98929]
ps = subprocess.run(['ps', '-p', ','.join(map(str,pids)), '-o', 'pid=,stat=,args='], capture_output=True, text=True)
assert ps.returncode == 1 and ps.stdout == ''
assert ref(TASKDIR / 'task.json') == task
value = {'assignment_id':'G5-CORPUS-RA','candidate_id':result['candidate_id'],'source':ref(p/'review-result.json'),
    'outcome':'rejected','worker_verdict':'revision_required','criteria_count':3,
    'final_writer_terminal_confirmed':True,'owned_processes_stopped':True,'terminal_observation':terminal_ref,
    'final_writer_terminal':ref(p/'final-writer-terminal.json'),'preservation':ref(p/'terminal-and-final-bindings.json'),
    'current_native_jobs':jobs,'accepted_draft':accepted_ref,'all_pages_directly_viewed_by_manager':doc['page_previews'],
    'manager_final_content_read':'f8eabd full immutable review and final writer terminal',
    'manager_content_and_page_reads':['127da4 complete current source/retained semantic/count/learning fields and all3 review pages','13ae7d actual aggregate/current evidence/typed/implementation/runtime schemas'],
    'page_observation':'All3 exact native page images inspected; equations, text and mandatory revision decision are readable with no observed clipping/overlap/missing glyph. Draft delivery is not candidate approval.',
    'selected_reference_count':len(checked),'selected_reference_bytes':sum(checked.values()),
    'references':[{'path':k[0],'sha256':k[1],'bytes':n}for k,n in checked.items()], 'mismatches':[],
    'task_revision':1558,'task':task,'baseline':st['digest'],'mandatory_findings':result['mandatory_findings'],
    'criterion_disposition':'Criterion1 requires RA-R5-01 current index metadata correction. Criteria2/3 pass at their actual scope; no conditional overall pass. Original solver successor and same mapped affected-version review required before SEN.',
    'retained_scope_note':'The retained_scientific_analysis field preserves earlier R4 carrier/runtime prose as historical reading. Fresh R5 affected-evidence-check and current review source explicitly give R11/R9/R6 and whole carrier equality. No historical label is silently relabelled current.',
    'limits':'Exact finite references/returned checks and current review/source/page inspection; no new full manuscript or Expr-node manual reread, long public validator, native or qualification replay. Existing historical incidents and failures remain attributable.',
    'process_absence':{'argv':ps.args,'returncode':ps.returncode,'stdout':ps.stdout,'stderr':ps.stderr}}
out = BASE / 'corpus-manager-review-RA-reader-round5.json'
with out.open('x') as f:
    json.dump(value,f,indent=2); f.write('\n')
print(json.dumps({'inspection':ref(out),'references':len(checked),'bytes':sum(checked.values()),'outcome':'rejected','canonical_mutations':0}),flush=True)
