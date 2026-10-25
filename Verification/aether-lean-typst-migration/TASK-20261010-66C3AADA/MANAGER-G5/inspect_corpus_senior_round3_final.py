"""Finite final binding inspection; no producer or semantic-reader replay."""
from operate import *
from datetime import datetime, timezone

work = TASKDIR / 'artifacts/orchestration/work/G5-CORPUS-SEN/round3'
source = ref(work / 'synthesis.json')
assert source['sha256'] == '393f3f12112d47a8a4dff568f2d9a58faab439e5ef8f4e3a706f12575a4fc458'
task_ref = ref(TASKDIR / 'task.json')
assert task_ref['sha256'] == 'c93dc23fec34ccb20717e6998841a0600dd7d83df5eef8e948fe7a4035a290ad'
s = state()
assert s['revision'] == 1190 and s['status'] == 'open'
o = s['orchestration']
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5 and o['stage'] == 'active'
checked = {}

def check(r):
    p = ROOT / r['path']
    raw = p.read_bytes()
    got = hashlib.sha256(raw).hexdigest()
    assert got == r['sha256'], (r['path'], r['sha256'], got)
    if 'bytes' in r:
        assert len(raw) == r['bytes'], r['path']
    previous = checked.setdefault(r['path'], {'path': r['path'], 'sha256': got, 'bytes': len(raw)})
    assert previous['sha256'] == got
    return raw

def walk(x):
    if isinstance(x, dict):
        if isinstance(x.get('path'), str) and isinstance(x.get('sha256'), str):
            check(x)
        for v in x.values():
            walk(v)
    elif isinstance(x, list):
        for v in x:
            walk(v)

def read(r):
    return json.loads(check(r))

def pointer(x, p):
    for bit in p.lstrip('/').split('/'):
        bit = bit.replace('~1', '/').replace('~0', '~')
        x = x[int(bit)] if isinstance(x, list) else x[bit]
    return x

final = read(source)
walk(final)
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
st = owner.current_subtask(o, 'CORPUS-INVENTORY', s, ROOT, TASKDIR)
assert st['round'] == 3 and final['baseline']['sha256'] == st['digest']
assert set(owner.candidate_set(o, 'CORPUS-INVENTORY', s, ROOT, TASKDIR)) == set(final['candidate_ids'])
assert set(owner.review_set(o, 'CORPUS-INVENTORY', final['candidate_ids'], ROOT, TASKDIR)) == set(final['review_ids'])
assert [c['criterion'] for c in final['criteria']] == st['baseline']['criteria']
assert all(c['disposition'] == 'satisfied_in_current_senior_synthesis_proposal' for c in final['criteria'])

terminal_ref = ref(BASE / 'corpus-SEN-round3-terminal-observation.json')
assert terminal_ref['sha256'] == 'bf8dc55dba2b35d41be2673fa97406d9be04f04c798d3b27870f1713cbc4d5a9'
terminal = read(terminal_ref)
assert terminal['writer_terminal']['exit_code'] == 0 and terminal['writer_terminal']['chunk_id'] == '5e247a'
native = next(x for x in terminal['receipt']['result']['agents'] if x['agent_name'] == '/root/migration_manager_g5/corpus_senior')
assert set(native['agent_status']) == {'completed'} and source['sha256'] in native['agent_status']['completed']
owned_terminal = read(final['terminal_observations'])
walk(owned_terminal)
shells = read(owned_terminal['actual_shell_terminals'])
assert len(shells['actual_outer_terminals']) == 7
assert all(r['exit_code'] == 0 and r['terminal'] for r in shells['actual_outer_terminals'])
assert owned_terminal['process_absence']['returncode'] == 1
assert owned_terminal['process_absence']['stdout'].strip() == 'PID  PPID ELAPSED STAT COMM'
assert owned_terminal['process_absence']['stderr'] == ''
assert all(r['status'] == 'passed' and r['exit_code'] == 0 and r['terminal_reaped'] and r['descendants_terminal'] and not r['descendant_inventory_unknown'] and r['remaining_processes'] == [] for r in owned_terminal['native_operations'])
assert final['stopped_write_return']['all_other_owned_processes_observed_absent'] is True

preservation = read(final['preservation'])
reader = read(final['reader_applicability'])
assert len(preservation['checks']) == 363 and len(reader['dependency_checks']) == 161
for r in preservation['checks'] + reader['dependency_checks']:
    assert r['expected'] == r['actual'], r['path']
    check({'path': r['path'], 'sha256': r['expected']})
assert reader['actual_outcomes_equal'] and reader['current_result_statuses_outcomes_lifecycle_equal']
index = read(final['selected_inventory'])
walk(index)
cross = read(final['both_candidate_claim_crosswalk'])
assert len(cross['rows']) == 138 and len({r['claim_id'] for r in cross['rows']}) == 138
for r in cross['rows']:
    claims = {}
    for k in ['A', 'B', 'accepted_predecessor', 'selected']:
        row = r[k]
        claims[k] = pointer(read(row['leaf']), row['json_pointer'])
        assert claims[k]['claim_id'] == r['claim_id']
    differences = sorted(k for k in set(claims['A']) | set(claims['B']) if claims['A'].get(k) != claims['B'].get(k))
    assert differences == sorted(r['A_B_different_fields'])
lineage = read(final['evidence_lineage'])
assert len(lineage['leaf_crosswalk']) == 42
for r in lineage['leaf_crosswalk']:
    for k in ['predecessor', 'A', 'B', 'selected']:
        check(r[k])
    if r['disposition'] == 'byte_identical_reuse':
        assert len({r[k]['sha256'] for k in ['predecessor', 'A', 'B', 'selected']}) == 1
validation = read(final['data_validation'])
assert validation['status'] == 'passed'
for k, v in {'canonical_claims':138, 'open_obligations':106, 'homes':64, 'packets':10, 'dependency_mirrors':452, 'source_requirements':220, 'crosswalk_rows':325}.items():
    assert validation[k] == v

nd = final['native_delivery']
attempt = read(nd['candidate'])
accepted = read(nd['accepted_research_draft'])
skip = {'state', 'candidate', 'layout_review'}
assert {k:v for k,v in attempt.items() if k not in skip} == {k:v for k,v in accepted.items() if k not in skip}
assert attempt['state'] == 'pending_review' and attempt['candidate'] is None and attempt['layout_review'] is None
assert accepted['state'] == 'accepted' and accepted['candidate'] == nd['candidate'] and accepted['layout_review'] == nd['all_page_review']
walk(attempt)
freshness = read(nd['freshness'])
assert freshness['result']['status'] == 'current' and freshness['result']['checkpoint'] == 'final_delivery'
assert freshness['result']['record'] == nd['accepted_research_draft']
current = read(ref(work / 'delivery/current.json'))
assert current['state'] == 'current' and current['record'] == nd['accepted_research_draft'] and current['latest_failure'] is None
assert current['manifest'] == nd['manifest'] and current['publication'] is None
prior_inspections = [ref(BASE / n) for n in ['corpus-manager-SEN-round3-data-checkpoint.json', 'corpus-manager-SEN-round3-contract-inspection.json', 'corpus-manager-SEN-round3-page-observation.json']]
for r in prior_inspections:
    walk(read(r))
page = read(prior_inspections[2])
assert page['all_selected_pages_inspected'] is True and nd['pages'] == 11
assert page['source'] == nd['editable_source'] and page['candidate'] == nd['candidate'] and page['pdf'] == nd['pdf'] and page['layout_review'] == nd['all_page_review']
assert ref(TASKDIR / 'task.json') == task_ref

dispositions = {
    'retained': ['All 138 canonical concepts, 220 source qualifications, both current candidates and mapped passes, full source/crosswalk/coverage and complete owner workloads.', 'All 452 dependency mirrors, 106 open individual owner duties, 16 typed consumer routes and the original later scientific and publication scope.', 'All three distinct exposure incidents and unknowns, current immutable first/final assessments, original/current audit and wrapper failures with exact corrections.'],
    'omitted': ['Duplicate organizational alternatives only; their source-local duties and exact candidate lineage remain accounted for. No scientific obligation or evidence failure is discarded.'],
    'differences': {'complementary':'One coherent fine concept/home inventory preserves both candidates and full source-local refinements.', 'terminology':'Seven dispositions preserve original meanings; G48 remains support only, without a third checked export.', 'scope':'G04M/G05T remain real TASK-016 mathematical duties; D02/R01 retain exact specification duties; later mathematics is not discharged by inventory delivery.', 'evidence':'Both current result projections agree, including actual empty and typed dependencies. Current producer metadata and historical origins are explicitly reconciled. Type expression/universe meaning remains unchanged while serializer/runtime carriers genuinely differ.', 'exclusive':'Selected index648f47fa and finite 26-reference/current-metadata contract define one future integration; no incompatible commitment or parallel writer authority.'},
    'assumptions':['Original source theory and separately adopted GR benchmark remain distinct; ordered bilinear pilot assumptions and pointwise scope remain exact.', 'Proposed dependencies are distinct from accepted proof support and actual executable imports.'],
    'interfaces':['Exact df3f2ff6 map preimage, all nine ordered original document rows and history are preserved by the finite contract.', 'Shared changes require actual stop/reconciliation, material input refresh and affected review. Same distinct implementer needs genuine current acceptance and admission.'],
    'requirements':['All three exact original014 criteria are satisfied at coherent proposal scope. All 33 requirements, 34 units and nine papers remain authorized.'],
    'risks':['Three distinct incident limitations remain attributable; no pristine-context or independent reinvention claim.', '106 open obligations and every later paper, publication and final qualification duty remain outstanding.'],
    'verification':['Manager fully read exact final synthesis, semantic/material dispositions, exposition and validation driver; inspected finite affected data/type/map comparisons and directly viewed all eleven selected native pages.', 'All selected current references, 363 preservation rows and 161 reader dependency rows were rehashed without replaying genuine successful Research readers. Native promotion/freshness and actual owner/writer completion are separately bound.', 'Large arrays were checked structurally, not falsely described as newly read historical manuscript prose. Earlier bounded locator/key errors and truncated displays remain attributable.'],
    'unresolved':[]
}

def keep(name, value):
    p = BASE / name
    with p.open('x') as f:
        json.dump(value, f, indent=2); f.write('\n')
    return ref(p)

refs = keep('corpus-manager-SEN-round3-final-reference-verification.json', {'status':'passed', 'reference_count':len(checked), 'bytes':sum(r['bytes'] for r in checked.values()), 'mismatches':[], 'references':sorted(checked.values(), key=lambda r:r['path'])})
out = keep('corpus-manager-SEN-round3-inspection.json', {
    'observed_at':datetime.now(timezone.utc).isoformat(), 'status':'passed_for_current_proposal_acceptance_only', 'handoff':source, 'task_revision':1190, 'task':task_ref,
    'terminal_observation':terminal_ref, 'owned_processes_stopped':True, 'all_selected_pages_inspected':True,
    'criteria':final['criteria'], 'selected_inventory':final['selected_inventory'], 'implementation_contract':final['implementation_contract'], 'material_dispositions':final['material_dispositions'],
    'prior_substantive_inspections':prior_inspections, 'reference_verification':refs,
    'checks':{'preservation_rows':363,'reader_dependencies':161,'claim_crosswalk_rows':138,'leaf_crosswalk_rows':42,'selected_pages':11,'native_operations':3,'actual_outer_terminals':7,'allowed_native_record_lifecycle':True,'current_pointer_and_final_freshness_exact':True},
    'canonical_dispositions':dispositions,
    'reading_provenance':['Full final41950a and full source e61600; full semantic03724f, full material cf2672, full validator f0c646; finite data d7f549/f3dabc and contract0b19a0.', 'Full owner terminal/preservation metadata be3bbd and shell receipts15c9f0; final direct roster and writer observation d6099f.', 'Additional combined display e339d0 was truncated and is not claimed as a new full read; earlier exact full reads and recovered bounded schemas378c0b/661580 remain the basis.'],
    'limits':'Proposal inspection only. No new proof/publication credit, public semantic-reader replay, manager acceptance, map installation, original014 verification or full-plan completion. Exact historical and current incident/failed-operation limits are preserved.'
})
print(json.dumps({'inspection':out,'reference_count':len(checked),'bytes':sum(r['bytes'] for r in checked.values()),'task_revision':state()['revision']}),flush=True)
