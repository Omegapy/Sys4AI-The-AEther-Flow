"""Inspect the actual stopped first-stage handoff; no producer or validator replay."""
from operate import *
import stat

WORK = ROOT / ('Verification/aether-lean-typst-migration/' + TASK + '/work/G5-FOUNDATIONS-IMPL')
STAGE = WORK / 'stage1'
checked = {}


def check(rr):
    assert set(rr) == {'path', 'sha256'}
    p = ROOT / rr['path']
    assert stat.S_ISREG(p.lstat().st_mode)
    with p.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    assert digest == rr['sha256'], rr
    assert rr['path'] not in checked or checked[rr['path']]['sha256'] == rr['sha256']
    checked[rr['path']] = {**rr, 'bytes': p.stat().st_size}
    return p


def load(rr):
    return json.loads(check(rr).read_bytes())


def walk(value):
    if isinstance(value, dict):
        if set(value) == {'path', 'sha256'}:
            check(value)
        else:
            for item in value.values():
                walk(item)
    elif isinstance(value, list):
        for item in value:
            walk(item)


s = state()
assert s['revision'] == 1425 and s['orchestration']['writer'] == '/root/migration_manager_g5'
a = s['orchestration']['assignments']['G5-FOUNDATIONS-IMPL']
assert a['state'] == 'active' and a['native_id'] == '/root/migration_manager_g5/foundations_impl'
result_ref = ref(STAGE / 'result.json')
terminal_ref = ref(STAGE / 'terminal-handoff.json')
assert result_ref['sha256'] == 'c1adf1d1e7654b5a688d7d9f7e984bebf4c402668f827365756629090e4242e9'
assert terminal_ref['sha256'] == 'd87330454af6315ee4d34ef5ab804af53108d0c93192cdd91346f71e47430d9c'
r = load(result_ref)
t = load(terminal_ref)
walk(r); walk(t)
assert t['result'] == result_ref and t['sealing_writer_pid'] == r['final_writer_pid'] == 89250
assert t['all_prior_helpers_terminal'] and t['all_native_descendants_terminal'] and t['live_prior_handles'] == []
assert [x['criterion'] for x in r['criteria']] == s['orchestration']['subtasks']['FOUNDATIONS']['baseline']['criteria']
contract = load(r['contract'])
assert contract['writes'] == a['fit']['writes']
assert r['status'] == 'finite_stage_complete_with_specific_decomposition_typed_refusal_pending_independent_review'
assert ref(TASKDIR / 'task.json') == r['task_at_work']
admission = ref(STAGE / 'admission-checkpoints/public-admission.json')
assert admission['sha256'] == r['task_at_work']['sha256']
assert (ROOT / admission['path']).read_bytes() == (TASKDIR / 'task.json').read_bytes()

preserved = load(r['preservation'])
scope = load(preserved['scope'])
assert preserved['status'] == 'preserved' and not preserved['mismatches']
assert preserved['count'] == len(preserved['immutable_references']) == 343
assert set((x['path'], x['sha256']) for x in scope['operative_union']) <= set((x['path'], x['sha256']) for x in preserved['immutable_references'])
walk(preserved)
assert sum((ROOT / x['path']).stat().st_size for x in preserved['immutable_references']) == preserved['bytes'] == 640510120
assert preserved['canonical_sources'] == r['sources']
assert set(preserved['remaining13homes_absent']) == set(scope['all_original_homes']) - {x['path'] for x in r['sources']}
assert len(preserved['remaining13homes_absent']) == 13
assert all(not (ROOT / p).exists() and not (ROOT / p).is_symlink() for p in preserved['remaining13homes_absent'])

inventory = load(r['files'])
files = []
for shard in inventory['shards']:
    files.extend(load(shard)['files'])
assert len(files) == inventory['count'] == 197
assert len({x['path'] for x in files}) == len(files)
for row in files:
    p = check({k: row[k] for k in ('path', 'sha256')})
    assert p.is_relative_to(WORK) and p.stat().st_size == row['bytes']
assert sum(x['bytes'] for x in files) == inventory['bytes'] == 315479212
tails = [r['files'], *inventory['shards'], result_ref, terminal_ref]
assert {str(p.relative_to(ROOT)) for p in WORK.rglob('*') if p.is_file()} == {x['path'] for x in files + tails}

native_summary = load(ref(STAGE / 'native-positive-v1/summary.json'))
assert native_summary['status'] == 'six_operations_passed' and len(r['native_operations']) == 6
chains = {}
for row in r['native_operations']:
    execution = load(row['execution']); observation = load(row['observation']); returned = load(row['result'])
    walk(execution)
    assert execution['observation'] == row['observation'] and returned['operation'] == row['execution']
    assert returned['error'] is None and observation['status'] == 'passed' and observation['exit_code'] == 0
    assert observation['terminal_reaped'] and observation['descendants_terminal'] and not observation['remaining_processes']
    assert not observation['descendant_inventory_unknown'] and not observation['errors'] and observation['stop_reason'] is None
    assert observation['elapsed_seconds'] <= 300 and observation['peak_sampled_rss_bytes'] <= 4294967296
    assert observation['peak_sampled_processes'] <= 16 and observation['peak_sampled_staging_bytes'] <= 2000000000
    chains.setdefault(row['component'], {})[row['phase']] = execution
for component, phases in chains.items():
    assert set(phases) == {'compile', 'export', 'replay'}
    compiled, exported, replayed = [phases[k] for k in ('compile', 'export', 'replay')]
    assert compiled['objects'] == exported['objects'] == replayed['objects']
    assert compiled['sources'] == exported['sources'] == replayed['sources']
    assert compiled['imports'] == exported['imports'] == replayed['imports']
    assert compiled['profile'] == exported['profile'] == replayed['profile']
    with check(exported['output']).open('rb') as stream:
        header = json.loads(stream.readline(8388609))
    assert header['scope'] == 'complete-module' and header['missing'] == []
    assert len(header['owned_declarations']) == (12 if component == 'logic' else 4)

logic = load(r['logic_typed']); review = load(r['logic_separate_review_context']); walk(review)
assert logic['full_environment_comparison'] == 'passed' and logic['all_types_equal']
assert logic['all_rows_safe_nonpartial'] and logic['no_placeholder_or_unapproved_axiom']
assert logic['actual_rows'] == 126 and logic['frozen_rows'] == 412 and len(logic['owned_declarations']) == 12
assert len(review['theorem_exports']) == len(review['theorem_locators']) == 8 and len(review['definition_locators']) == 4
assert review['theorem_locators'] == [x for x in logic['locators'] if x['declaration_kind'] == 'theorem']
assert review['definition_locators'] == [x for x in logic['locators'] if x['declaration_kind'] == 'definition']
assert review['theorem_exports'] == [x['export'] for x in review['theorem_locators']]
assert review['scientific_review'] == review['nonvacuity_review'] == []
failure = load(r['decomposition_typed_refusal'])
assert failure['phase'] == 'complete_frozen_parse' and failure['error'] == 'ReaderBound'
assert failure['detail'] == 'pure_reader_sampled_peak_rss_4GiB' and failure['peak_observed_process_rss_bytes'] == 4300308480
assert not failure['complete_typed_acceptance'] and failure['native_calls'] == failure['validate_record_calls'] == 0

mapping = load(r['declaration_mapping']); walk(mapping)
assert mapping['count'] == len(mapping['mapping']) == mapping['selected_donor_rows'] == 16
for row in mapping['mapping']:
    span = row['canonical_span']; lines = check(span['source']).read_text().splitlines(keepends=True)
    assert hashlib.sha256(''.join(lines[span['start_line']-1:span['end_line']]).encode()).hexdigest() == span['span_sha256']
    assert row['current_native'] == [x for x in native_summary['results'] if x['component'] == row['component']]
    assert row['current_typed'] == r['logic_typed' if row['component'] == 'logic' else 'decomposition_typed_refusal']
    for donor in row['donors']:
        actual = load(donor['record'])
        for part in donor['json_pointer'].strip('/').split('/'):
            actual = actual[int(part)] if isinstance(actual, list) else actual[part]
        assert actual['donor'] == donor['donor'] and actual['intended_canonical_name'] == row['canonical_name']
        assert actual['written_donor_statement_or_definition'] == donor['written_donor_statement_or_definition']
        d = donor['donor']; text = check(d['source']).read_text().splitlines(keepends=True)
        assert hashlib.sha256(''.join(text[d['start_line']-1:d['end_line']]).encode()).hexdigest() == d['span_sha256']

delivery = r['delivery']; candidate = load(delivery['candidate']); accepted = load(delivery['accepted_draft'])
assert candidate['state'] == 'pending_review' and accepted['state'] == 'accepted'
assert accepted['candidate'] == delivery['candidate'] and accepted['layout_review'] == delivery['layout_review']
assert candidate['candidate'] is None and candidate['layout_review'] is None
assert {k:v for k,v in candidate.items() if k not in ('state', 'candidate', 'layout_review')} == {k:v for k,v in accepted.items() if k not in ('state', 'candidate', 'layout_review')}
pointer = load(delivery['current_pointer']); assert pointer['record'] == delivery['accepted_draft']
for name in ('draft-build-v2', 'draft-promote-v2', 'draft-freshness-v3'):
    x = load(delivery['executions'][name]); walk(x)
    assert x['child_exit_code'] == 0 and x['child_joined']
    assert json.loads(check(x['stdout']).read_bytes()) == x['actual_return'] and check(x['stderr']).read_bytes() == b''
freshness = load(delivery['executions']['draft-freshness-v3'])['actual_return']
assert freshness == delivery['current_freshness'] and freshness['status'] == 'current' and freshness['checkpoint'] == 'final_delivery'
pages_ref = ref(BASE / 'foundations-impl-r3-stage1-current-draft-manager-pages.json')
pages = load(pages_ref); walk(pages)
assert pages['candidate'] == delivery['candidate'] and pages['source'] == delivery['source']
assert pages['pages_actually_viewed'] == list(range(1,8)) and not pages['visual_findings']

outer = load(r['outer_terminals']); closed = load(r['closed_prior_processes'])
assert not outer['outstanding_prior_handles'] and all(x['state'] == 'terminal' for x in outer['operations'])
assert closed['exit_code'] == 1 and closed['stdout'] == closed['stderr'] == ''
assert len(closed['pids']) == len(set(closed['pids'])) == 32
walk(load(r['final_checkpoint'])); walk(load(r['checkpoint_content_read']))
for rr in r['corrections'] + r['retained_failures']:
    walk(load(rr))
assert ref(TASKDIR / 'task.json') == r['task_at_work']
out = {
    'status': 'passed_finite_first_stage_handoff_with_explicit_decomposition_reader_gap',
    'task_revision': 1425, 'result': result_ref, 'terminal': terminal_ref,
    'actual_native_completion': {'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':a['native_id'],'agent_status':'completed'}]}},
    'final_writer_actual': {'session_id':37845,'launch_chunk':'d4f731','terminal_chunk':'ee8475','exit_code':0,'pid':89250,'source':'Actual original native final, independently followed by completed roster observation.'},
    'producer_task_history': {'original_live_reference': r['task_at_work'], 'immutable_identical_snapshot': admission, 'scope':'Producer1425 historical admission; later canonical revisions are not expected to preserve that old live hash and do not become its lease.'},
    'checked_references': list(checked.values()), 'checked_reference_count': len(checked),
    'checked_reference_bytes': sum(x['bytes'] for x in checked.values()), 'hash_mismatches': [],
    'owned_inventory': {'index':r['files'],'files':197,'bytes':315479212,'tail_refs':tails,'full_current_owned_set_equal':True},
    'source_read': ref(BASE/'foundations-impl-r3-stage1-source-v1-manager-inspection.json'),
    'all_page_review': pages_ref, 'mappings':r['declaration_mapping'], 'mapping_count':16,
    'retained_success': 'All six native operations and Logic full typed result are actual, preserved and not replayed. Eight theorem exports and four definition locators remain separate.',
    'decomposition_disposition': 'Actual paired-reader memory refusal is an engineering applicability gap, not a mathematical obstruction. No complete typed or formal acceptance, fabricated export leaves, cap change or unchanged retry. Retain source/native arguments for distinct review; bounded accountable owner-route assessment remains pending.',
    'criteria':r['criteria'], 'scope_limit':'Original015 remains active. This inspection permits stop/artifact registration and genuine distinct review only; it is not original subtask verification or scientific/formal acceptance.',
    'reading': ['Full result471faa and terminal5d1928','Full two sources15213b and exact diffs635f01','Native packet/six results99689d and typed helper987409/correctionb711bb','Logic complete scalar/mapping and locator projectionbec5ff; exact context partition checked mechanically','Decomposition complete refusalac88ba','Full current paperf0d26f and all seven actual page images','Complete external terminals/process observation8099ef','Preservation noninventory recovery06066b; exact343 refs and inventory checked mechanically','Mapping oversized displays retained as incomplete; all16 semantic fields recovered5a4ae3 and exact donor pointers/spans/native bindings checked mechanically'],
    'learning_proposal':r['learning_proposal'],
    'native_or_reader_replays':0,
}
path = BASE / 'foundations-impl-r3-stage1-final-manager-inspection.json'
with path.open('x') as stream:
    json.dump(out,stream,indent=2);stream.write('\n')
print(json.dumps({'inspection':ref(path),'references':len(checked),'bytes':out['checked_reference_bytes']}),flush=True)
