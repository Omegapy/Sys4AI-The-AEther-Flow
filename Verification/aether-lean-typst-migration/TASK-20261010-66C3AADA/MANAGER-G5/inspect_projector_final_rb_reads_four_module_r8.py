"""Exact integrated-review reading provenance, without semantic/native replay."""
from team import *

raw = (TASKDIR / 'task.json').read_bytes(); s = json.loads(raw)
assert s['revision'] == 1313
a = s['orchestration']['assignments']['G5-PROJECTOR-RB']
assert a['state'] == 'active' and a['round'] == 8
p = TASKDIR / 'artifacts/orchestration/work/G5-PROJECTOR-RB/round8-integrated/read-acknowledgement.json'
ar = ref(p); assert ar['sha256'] == '76ee1c1be45f3bd825fc8bab2d721656d5f7b5449d26b79dbc3bbafc9e34ec3f'
ack = json.loads(p.read_bytes())
assert ack['task_revision_observed'] == 1313 and ack['task_hash_at_read'] == hashlib.sha256(raw).hexdigest()
assert ack['assignment_id'] == a['assignment_id'] and ack['native_id'] == a['native_id']
assert ack['role'] == a['role']
assert all(ack['own_assignment_read_scope'][k] == a[k] for k in ack['own_assignment_read_scope'] if k != 'fit')
assert set(ack['own_assignment_read_scope']['fit']) == {'objective', 'reads', 'writes', 'stop'}
assert all(a['fit'][k] == v for k, v in ack['own_assignment_read_scope']['fit'].items())
assert [x['reference'] for x in ack['direct_context']] == a['context']
contract = json.loads((ROOT / ack['contract']['path']).read_bytes())
common = json.loads((ROOT / a['context'][2]['path']).read_bytes())
assert [x['reference'] for x in ack['common_selected_inputs']] == common['selected_inputs']
assert len(ack['direct_context']) == 26 and len(ack['common_selected_inputs']) == 52
guidance = {x['reference']['path']: x for x in ack['guidance']}
assert set(contract['required_reads']) <= set(guidance)
assert all(x['read_scope'] in ['fresh_complete_content', 'retained_exact_prior_complete_content_fresh_hash'] for x in ack['guidance'])
prior = json.loads((ROOT / ack['prior_read_provenance']['path']).read_bytes())
old_selected = {json.dumps(x['reference'], sort_keys=True): x for x in prior['common_selected_inputs']}
for x in ack['common_selected_inputs']:
    old = old_selected[json.dumps(x['reference'], sort_keys=True)]
    assert x['retained_read_scope'] == old['read_scope'] and x['prior_provenance'] == ack['prior_read_provenance']
    assert x['whole_file_current_hash_verified'] is True
old_guidance = {x['reference']['path']: x for x in prior['guidance']}
for x in ack['guidance']:
    assert x['prior_read_scope'] == old_guidance[x['reference']['path']]['read_scope']
assert ack['writing_order'] == ['.agents/skills/communication/SKILL.md', '.agents/skills/communication-physics-writing/SKILL.md', '.agents/skills/communication-physics-writing/references/lean-typst-publication.md']
assert not ack['substantive_audit_started'] and not ack['canonical_writes'] and not ack['nested_agents']
assert ack['public_admission_or_checkpoint_calls'] == ack['native_calls'] == ack['draft_builds'] == 0
hb = ack['historical_owner_binding']
assert hb['producer_task_revision'] == 1310
assert hb['manager_live_path_observation']['path'] == str((TASKDIR / 'task.json').relative_to(ROOT))
assert hb['manager_live_path_observation']['sha256'] == hb['immutable_admission']['sha256']
assert (ROOT / hb['owned_terminal']['path']).read_bytes() == (ROOT / hb['registered_terminal']['path']).read_bytes()
historical_ref = hb['manager_live_path_observation']; resolved = hb['immutable_admission']
seen = {}
def walk(v):
    if isinstance(v, dict):
        if isinstance(v.get('path'), str) and isinstance(v.get('sha256'), str):
            r = {'path': v['path'], 'sha256': v['sha256']}
            actual = resolved if r == historical_ref else r
            data = (ROOT / actual['path']).read_bytes()
            assert hashlib.sha256(data).hexdigest() == r['sha256'], r
            seen[(r['path'], r['sha256'])] = len(data)
        for child in v.values(): walk(child)
    elif isinstance(v, list):
        for child in v: walk(child)
walk(ack); walk(ar)
assert (TASKDIR / 'task.json').read_bytes() == raw
preimage = BASE / 'projector-final-RB-four-module-round8-read-task1313-preimage.json'
with preimage.open('xb') as f: f.write(raw)
result = dict(status='passed_required_reading_only', task_revision=1313, task_sha256=hashlib.sha256(raw).hexdigest(),
    acknowledgement=ar, actual_writer=dict(chunk_id='6c86f9', exit_code=0, session_id=None,
        attribution='Actual same-native message reported completed synchronous writer; manager did not consume its tool session or invent an independently observed shell return.'),
    contract=ack['contract'], role=a['role'], baseline=a['baseline'], context_count=26,
    guidance_count=len(guidance), selected_count=52, reference_count=len(seen), reference_bytes=sum(seen.values()), mismatches=[],
    historical_live_path_resolution=dict(original=historical_ref, exact_immutable_producer_admission=resolved,
        scope='Explicit historical13010 producer observation in acknowledgment, not a current live-file hash or reviewer admission.'),
    raw_current_read_preimage=ref(preimage), prior_reading=ack['prior_read_provenance'],
    current_before_use_limits=ack['before_use_limits'], diagnostics=ack['read_diagnostics'],
    retained_first_assessment=ack['mapped_first_assessment'], exposure_disclosure=ack['exposure_disclosure'],
    reading_scope='Complete acknowledgment metadata/direct26context/guidance12/native/lower/readlimits read in36b864/8b3d2a/d1b3a9/1c0fd6; all52selected retained modes read and matched to exact prior rows in54a973. Explicit own-assignment fields equal current canonical values, all selected/current refs rehashed; historical live-path1310 resolves only to exact public producer admission. No semantic/native validation or current reviewer admission inferred.',
    manager_caller_failure=ref(BASE / 'projector-final-RB-four-module-round8-read-inspector-caller-failure.json'),
    next_gate='Commit assignment.reads, then genuine current reviewer public admission/checkpoints and NEW substantive release.')
result['historical_live_path_resolution']['scope'] = 'Explicit historical1310 producer observation in acknowledgment, not a current live-file hash or reviewer admission.'
out = BASE / 'projector-final-RB-four-module-round8-read-inspection.json'
with out.open('x') as f: json.dump(result, f, indent=2); f.write('\n')
print(json.dumps(dict(inspection=ref(out), references=len(seen), bytes=sum(seen.values()), preimage=ref(preimage))), flush=True)
