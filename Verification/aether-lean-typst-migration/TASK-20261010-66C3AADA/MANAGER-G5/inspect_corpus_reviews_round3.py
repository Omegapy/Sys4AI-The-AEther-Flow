"""Finite final handoff inspection; no native producer or long reader invocation."""
from operate import *
from datetime import datetime, timezone

W = TASKDIR / 'artifacts/orchestration/work'
s = state()
task_ref = ref(TASKDIR / 'task.json')
assert s['revision'] == 1182 and task_ref['sha256'] == '9838423e2f599dbd51c461e2f35a35d63de42fcb23e825a3ce806922cd17953f'
assert s['status'] == 'open' and s['orchestration']['writer'] == '/root/migration_manager_g5'
st = s['orchestration']['subtasks']['CORPUS-INVENTORY']
assert st['round'] == 3
criteria = st['baseline']['criteria']
assert len(criteria) == 3
checked = {}

def verify(r):
    p = ROOT / r['path']
    raw = p.read_bytes()
    h = hashlib.sha256(raw).hexdigest()
    assert h == r['sha256'], (str(p), r['sha256'], h)
    if 'bytes' in r:
        assert len(raw) == r['bytes'], str(p)
    checked[(str(p.relative_to(ROOT)), h)] = len(raw)
    return raw

def refs(v):
    if isinstance(v, dict):
        if isinstance(v.get('path'), str) and isinstance(v.get('sha256'), str):
            verify(v)
        for z in v.values():
            refs(z)
    elif isinstance(v, list):
        for z in v:
            refs(z)

def read(p):
    verify(ref(p))
    return json.loads((ROOT / p).read_bytes())

def put(name, value):
    p = BASE / name
    with p.open('x') as f:
        json.dump(value, f, indent=2)
        f.write('\n')
    return ref(p)

now = datetime.now(timezone.utc).isoformat()
barrier = read(BASE / 'corpus-first-assessment-barrier-round3.json')
checkpoint = read(BASE / 'corpus-round3-manager-candidate-checkpoint01.json')
rows = {}
for slot, letter, filename, expected, pages in [
    ('RA', 'A', 'review-result.json', 'dde0d525753e33993dd5980b716bc6224a032999740f9f710212627cfa25df11', 3),
    ('RB', 'B', 'review.json', '711a8cd3cb6071fa88425d223cc118abcdc8df9481703a212e0472e7ca19c989', 5),
]:
    p = W / ('G5-CORPUS-' + slot) / 'round3'
    source = ref(p / filename)
    assert source['sha256'] == expected
    result = read(p / filename)
    refs(result)
    assert result['candidate_id'] == 'G5-CANDIDATE-CORPUS-' + letter + '-R3'
    assert result['round'] == 3 and result['assignment_id'] == 'G5-CORPUS-' + slot
    assert result.get('verdict', result.get('decision')) == 'pass'
    assert result['mandatory_findings'] == []
    actual_criteria = [r.get('criterion') if slot == 'RA' else r['requirement'] for r in result['criteria']]
    assert actual_criteria == criteria
    terminal = read(BASE / ('corpus-' + slot + '-round3-terminal-observation.json'))
    assert terminal['final_writer_terminal']['exit_code'] == 0
    natives = terminal['receipt']['result']['agents']
    native = [x for x in natives if x['agent_name'] == result['native_id']]
    assert len(native) == 1 and set(native[0]['agent_status']) == {'completed'}
    assert expected in native[0]['agent_status']['completed']
    if slot == 'RA':
        preserve = read(p / 'terminal-and-final-bindings.json')
        for r in preserve['reference_checks']:
            verify({'path': r['path'], 'sha256': r['expected'], 'bytes': r['bytes']})
        assert preserve['mismatches'] == [] and preserve['reference_count'] == 442
        audit = read(p / 'current-inventory-audit.json')
        applicability = read(p / 'reader-applicability.json')
        assert audit['errors'] == [] and applicability['mismatches'] == []
        assert applicability['long_public_reader_repeated'] is False
        semantic = read(p / 'review-data.json')
        refs(semantic)
        prior = read(W / 'G5-CORPUS-RA/round2/review-data.json')
        assert semantic['retained_source_coverage'] == prior['retained_source_coverage']
        shells = read(p / 'native-shell-terminals.json')
        for op in shells['observations']:
            assert op['terminal_tool_return']['exit_code'] == 0
            assert 'session_id' not in op['terminal_tool_return']
        d = result['delivery']
        accepted_ref = d['accepted_record']
        freshness = read(p / 'freshness-result.json')['result']
        checkpoint_names = ['checkpoint-final-handoff.json', 'checkpoint-final-pending.json']
    else:
        preserve = read(p / 'final-preservation.json')
        for r in preserve['rows']:
            verify({**r['source'], 'bytes': r['bytes']})
        assert preserve['mismatches'] == [] and preserve['checked_unique_versions'] == 441
        audit = read(p / 'inventory-checks.json')
        applicability = read(p / 'complete-applicability.json')
        assert audit['errors'] == applicability['errors'] == []
        assert len(applicability['semantic_comparison_to_own_R2']) == 138
        assert len(applicability['group_prerequisite_checks']) == 190
        assert len(applicability['consumer_routes']) == 16
        assert applicability['current_dependency_count'] == 113
        summary = read(p / 'native-summary.json')
        refs(summary)
        for op in summary['actual_outer_terminals'].values():
            assert op['exit_code'] == 0 and op['terminal_chunk']
            proc = read(op['process']['path'])
            assert proc['exit_code'] == 0 and proc['terminal'] is True
            assert proc['helper_pid'] == op['helper_pid'] and proc['driver_pid'] == op['driver_pid']
        accepted_ref = summary['accepted']
        freshness = summary['freshness_status']
        checkpoint_names = ['final-handoff-digest.json', 'final-pending.json']
    accepted = read(accepted_ref['path'])
    refs(accepted)
    attempt = read(accepted['candidate']['path'])
    assert attempt['candidate'] is None and attempt['layout_review'] is None
    assert attempt['state'] == 'pending_review' and accepted['state'] == 'accepted'
    assert accepted['layout_review'] == ref(p / 'layout-review.json')
    assert {k:v for k,v in accepted.items() if k not in ['candidate','layout_review','state']} == {k:v for k,v in attempt.items() if k not in ['candidate','layout_review','state']}
    pointer = read(p / 'delivery/current.json')
    assert pointer['record'] == accepted_ref and pointer['state'] == 'current'
    assert freshness['status'] == 'current' and freshness['checkpoint'] == 'final_delivery'
    assert freshness['record'] == accepted_ref
    assert len(accepted['documents']) == 1
    doc = accepted['documents'][0]
    assert doc['page_count'] == len(doc['page_previews']) == pages
    detail = read(doc['detail']['path'])
    refs(detail)
    docdir = (ROOT / doc['detail']['path']).parent
    inspection = read(docdir / 'pages/inspection.json')
    assert inspection['metadata']['author'] == inspection['metadata']['creationDate'] == ''
    assert inspection['page_count'] == pages
    jobs = []
    for name in ['compile-run.json', 'query-run.json', 'pdf-run.json']:
        job = read(docdir / name)
        assert job['status'] == 'passed' and job['exit_code'] == 0
        assert job['terminal_reaped'] and job['descendants_terminal']
        assert not job['descendant_inventory_unknown'] and not job['remaining_processes'] and not job['errors']
        verify(job['profile']); verify(job['qualification'])
        jobs.append(ref(docdir / name))
    for name in checkpoint_names:
        cp = read(p / name)
        assert cp.get('exit_code', cp.get('returncode')) == 0
        payload = json.loads(cp['stdout'])
        assert payload['remaining'] == 0
        assert payload.get('items', payload.get('requests')) == []
    rows[slot] = {
        'assignment_id': 'G5-CORPUS-' + slot, 'candidate_id': result['candidate_id'],
        'source': source, 'outcome': 'passed', 'criteria_count': 3,
        'final_writer_terminal_confirmed': True, 'owned_processes_stopped': True,
        'terminal_observation': ref(BASE / ('corpus-' + slot + '-round3-terminal-observation.json')),
        'preservation': ref(p / ('terminal-and-final-bindings.json' if slot == 'RA' else 'final-preservation.json')),
        'current_native_jobs': jobs, 'accepted_draft': accepted_ref,
        'all_pages_directly_viewed_by_manager': doc['page_previews'],
        'manager_reading': {'RA': ['ad44bc full aggregate','2bf174 full Typst','c90693 exact page hashes and all three direct original-detail views','fb6784 bounded full substantive audit/applicability fields','cbcd64 full current semantic/criteria/dispositions/limits','e77806 full source-applicability/implementation checks','a3eec5 actual shell/descendant terminal records'], 'RB': ['f6d3ef full aggregate','524b9a full scientific assessment','27a155 full Typst/layout/affected correspondence','direct original-detail views of all five exact PNGs','a3eec5 full native summary/terminal record','7037a4 current applicability fields']}[slot],
        'semantic_disposition': 'All three original criteria are supported by the current mapped assessment, exact changed evidence and retained attributable source reasoning. Only G06/G07 have checked proof credit; G48 remains support. All mathematical/specification owner duties, nine papers, 452 mirrors and 16 typed consumer routes remain. No new mandatory or optional finding.',
        'limits': 'Complete final inspection is scoped to this mapped handoff, not a new full manual reread of all prior manuscripts or large repeated reference arrays. Exact arrays are machine checked and retained owner reasoning is attributed. Native draft is not scientific publication. Historical incidents and unknowns remain; RA current historical-summary incident is carried to senior. No long public reader, proof or qualification was replayed.',
    }
assert ref(TASKDIR / 'task.json') == task_ref
verification = put('corpus-reviewers-round3-reference-verification.json', {'observed_at': now, 'task':task_ref,'references':[{'path':p,'sha256':h,'bytes':n} for (p,h),n in sorted(checked.items())], 'count':len(checked),'bytes':sum(checked.values()),'mismatches':[],'scope':'Exact selected current and preserved historical references, including all 442/441 owner preservation rows; not a native/scientific validator rerun.'})
candidate_inspection = put('corpus-round3-candidate-inspection.json', {'observed_at':now,'task':task_ref,'bounded_candidate_checkpoint':ref(BASE/'corpus-round3-manager-candidate-checkpoint01.json'),'first_assessment_barrier':ref(BASE/'corpus-first-assessment-barrier-round3.json'),'complete_current_mapped_reviews':{k:v['source'] for k,v in rows.items()},'disposition':'Prior direct candidate/source/all11page inspection and current complete mapped reviews support current-set senior admission. No mandatory defect found. Metadata/provenance differences require explicit coherent senior disposition; no byte-equality inference from two passes.','limits':'Retained whole-corpus source reasoning remains attributable; 135 unchanged parsed rows are not 135 proven claims. No current synthesis, map installation, original014 or full-plan completion credit.'})
for slot,row in rows.items():
    row['reference_verification'] = verification
    ins = put('corpus-manager-review-' + slot + '-round3.json', row)
    row['inspection'] = ins
manifest = {'observed_at':now,'task_revision':1182,'task':task_ref,'baseline':st['digest'],'full_manager_inspection_complete':True,'first_assessment_barrier':ref(BASE/'corpus-first-assessment-barrier-round3.json'),'candidate_inspection':candidate_inspection,'reviewers':rows,'remaining':'Serial current review registration, same senior synthesis, manager acceptance, same separate implementer, original014 verification and all remaining scope.'}
out = put('corpus-reviewer-final-inspections-round3.json',manifest)
print(json.dumps({'inspection':out,'references':len(checked),'bytes':sum(checked.values()),'task_revision':state()['revision'],'scope':'No canonical mutation or dispatch.'}),flush=True)
