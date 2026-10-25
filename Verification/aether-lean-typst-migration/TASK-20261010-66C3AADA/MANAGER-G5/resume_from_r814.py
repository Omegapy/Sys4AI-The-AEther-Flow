"""Resume only the same paused execution under the explicit October17 instruction."""
from operate import *
from track_progress import call, progress, PLAN

s = state()
assert s['revision'] == 814 and s['status'] == 'paused' and s['orchestration']['stage'] == 'stopped'
assert s['orchestration']['writer'] == '/root/migration_manager_g5' and s['orchestration']['generation'] == 5
assert ref(str((BASE / 'PAUSED-HANDOFF-r814.json').relative_to(ROOT)))['sha256'] == '8c1c160ad4b25199cae3fe4add55c9fd6bb8879d45222b3be3624f6d7f1324e0'
checkpoint = json.loads((BASE / 'PAUSED-HANDOFF-r814.json').read_bytes())
refs = {}
def visit(value):
    if isinstance(value, dict):
        if set(value) == {'path', 'sha256'}:
            refs[(value['path'], value['sha256'])] = value
        else:
            for item in value.values(): visit(item)
    elif isinstance(value, list):
        for item in value: visit(item)
visit(checkpoint)
for item in s['orchestration']['assignments']['MANAGER-G5']['context']:
    refs[(item['path'], item['sha256'])] = item
for item in refs.values(): assert ref(item['path']) == item
preflight = json.loads((BASE / 'resume-r814-read-only-preflight.json').read_bytes())
assert all(x['returncode'] == 0 for x in preflight['checks'])
cfg = preflight['safe_settings_inspection']
assert cfg['default_subagent_model'] is None and cfg['default_subagent_reasoning_effort'] is None
assert not cfg['custom_config_files'] and not cfg['project_config_present']
inspection = ref(save('resume-r814-authority-inspection.json', {
    'checkpoint': ref(str((BASE / 'PAUSED-HANDOFF-r814.json').relative_to(ROOT))),
    'references_reopened': len(refs), 'bytes': sum((ROOT / x['path']).stat().st_size for x in refs.values()),
    'mismatches': [], 'preflight': ref(str((BASE / 'resume-r814-read-only-preflight.json').relative_to(ROOT))),
    'actual_native_identity': 'Direct collaboration.list_agents reports same /root/migration_manager_g5 running after root followup; no replacement or settings override.',
    'settings': s['orchestration']['settings'],
    'current_settings_evidence': cfg,
    'curator': {'attribution': 'Root performed the single real-return session-start on2026-10-17; manager performed only scoped awareness.',
                'state': 'pending_owner/runtime_unavailable', 'model_calls': 0, 'canonical_writes': 0,
                'snapshot_sha256': '36f29775b0386183d7697c74ca42dfe49025a7baee1e3c1c9cdf8e3f6a0a6c63',
                'pending_event': 'evt-5e2d48ab425aec30d1f93335c5fb23334f20520b8c7ce2b052738811e0d3ff97'},
    'recovery_route': 'Current native_delivery.promote617-635 reopens the pending candidate/review, performs its full science/final checks, creates a new immutable edition, then commits the current pointer. There is no public continuation from the interrupted edition. Preserve it and retry only through this existing operation after current owner admission; no native build/proof/qualification repeat or manual pointer.'
}))
reason = 'Human explicitly resumed full PLAN-20261010-626FC890 on2026-10-17; same MANAGER-G5 generation5 and exact inherited settings. Root completed the single return-session Curator checkpoint.'

def task_call(name, args, payload):
    argv = [PYTHON, str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'), '--project-root', str(ROOT), '--format', 'json', *args]
    run = subprocess.run(argv, input=json.dumps(payload), capture_output=True, text=True)
    save(name + '-exec.json', {'argv': argv, 'returncode': run.returncode, 'stdout': run.stdout, 'stderr': run.stderr})
    result = json.loads(run.stdout)
    if run.returncode: raise RuntimeError(run.stdout + run.stderr)
    save(name + '-receipt.json', result)
    print(json.dumps({'operation': name, 'status': result['status'], 'revision': state()['revision']}), flush=True)
    return result

response = {'work_completed': ['Exact paused checkpoint, authority, native identity and inherited settings revalidated.'],
            'verification_evidence': [inspection['path'] + ' SHA256 ' + inspection['sha256']],
            'user_response_summary': 'Resuming the same full migration with all original scope preserved.',
            'current_summary': 'Original013 scientific promotion remains incomplete; actual successful build/pages and interrupted edition are preserved.',
            'next_step': 'Complete same-owner pilot admission and supported pure promotion retry, then final freshness and current verification before original014.',
            'blockers': [], 'open_questions': [], 'relevant_files': []}
task_call('resume-r814-execution', ['orchestrate', TASK, '--expected-revision', str(s['revision'])],
          {'event': {'event_id': 'G5-815', 'actor': '/root/migration_manager_g5', 'execution_id': 'EXEC-LEAN-TYPST-20261010',
                     'generation': 5, 'kind': 'execution.resume', 'data': {'settings': s['orchestration']['settings'], 'reason': reason}},
           'response': response})
s = state()
task_call('resume-r814-task', ['record-response', TASK, '--expected-revision', str(s['revision'])],
          {**response, 'actor': '/root/migration_manager_g5', 'execution_id': 'EXEC-LEAN-TYPST-20261010',
           'generation': 5, 'status_after': 'open', 'status_reason': reason})
show = call(['show', PLAN]); meta = show['plan']
assert meta['revision'] == 246 and show['data']['canonical']['status'] == 'paused'
receipt = call(['set-status', PLAN, '--expect-revision', str(meta['revision']), '--expect-sha256', meta['sha256'],
                '--status', 'in_progress', '--reason', reason, '--confirmed'])
save('resume-r814-plan-receipt.json', receipt)
progress('update-task', 'TASK-013', {'patch': {'status': 'in_progress', 'pause_reason': None},
         'summary': 'Resume original013 under explicit user continuation. Preserved intermediate edition is not current acceptance; genuine promotion, freshness and all original criteria remain required.'})
for name, argv in [('task', [PYTHON, str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'), '--project-root', str(ROOT), '--format', 'json', 'validate', TASK]),
                   ('plan', [PYTHON, str(ROOT / '.agents/skills/to-implementation-plan/scripts/plan_state.py'), '--project-root', str(ROOT), 'validate', PLAN])]:
    run = subprocess.run(argv, capture_output=True, text=True)
    save('resume-r814-' + name + '-validation.json', json.loads(run.stdout))
    if run.returncode: raise RuntimeError(run.stdout + run.stderr)
s = state(); meta = call(['show', PLAN])['plan']
print(json.dumps({'task_revision': s['revision'], 'task_status': s['status'], 'stage': s['orchestration']['stage'],
                  'writer': s['orchestration']['writer'], 'plan_revision': meta['revision'], 'plan_status': meta['plan_status'],
                  'inspection': inspection}), flush=True)
