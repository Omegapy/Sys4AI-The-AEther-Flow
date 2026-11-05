"""Inspect actual RB admission/checkpoints and issue its first substantive release."""
from pathlib import Path
import datetime
import hashlib
import json

ROOT = Path.cwd()
BASE = ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5'
TASK = ROOT / 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
WORK = TASK.parent / 'artifacts/orchestration/work/G5-FOUNDATIONS-RB/round3'

def ref(path):
    return {'path': path.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}

def save(name, value):
    path = BASE / name
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    return ref(path)

summary_path = WORK / 'admission-checkpoint-summary.json'
assert ref(summary_path)['sha256'] == '48f770c39f3c863339b578b1a9f8dcccedafa39b8c518a6712ba78ada6da67c6'
summary = json.loads(summary_path.read_bytes())
task_ref = ref(TASK)
assert task_ref['sha256'] == summary['task_sha256'] == '1e1a32308caf71a0e7fb3f2e05536600ef5f793aca15f4be476846171e26ab72'
state = json.loads(TASK.read_bytes())
assert state['revision'] == summary['task_revision'] == 1391 and state['status'] == 'open'
o = state['orchestration']
assert o['manager_id'] == 'MANAGER-G5' and o['execution_id'] == 'EXEC-LEAN-TYPST-20261010' and o['generation'] == 5
a = o['assignments']['G5-FOUNDATIONS-RB']
st = o['subtasks']['FOUNDATIONS']
assert a['state'] == 'active' and a['native_id'] == '/root/migration_manager_g5/foundations_rb' and a['role_reads']
assert a['round'] == st['round'] == 3
assert a['baseline'] == st['digest'] == '474c9923906f3d65f21695fd9f4d616c4b9d40e2f0d24b82ed21542c900df111'
assert summary['native_jobs'] == summary['canonical_writes'] == 0
assert summary['scientific_audit_or_verdict'] is False and summary['first_assessment_written'] is False
assert summary['known_live_job_handles'] == []
assert summary['actual_outer_terminals'][0]['chunk'] == '7978b4' and summary['actual_outer_terminals'][0]['exit_code'] == 1
assert [(x['terminal_chunk'], x['exit_code']) for x in summary['actual_outer_terminals'][1:]] == [('5153a5', 0), ('b400ff', 0)]
checked = {}

def walk(value):
    if type(value) is dict:
        if type(value.get('path')) is str and type(value.get('sha256')) is str:
            path = ROOT / value['path']
            binding = {key: value[key] for key in ('path', 'sha256')}
            assert ref(path) == binding
            checked[binding['path']] = {**binding, 'bytes': path.stat().st_size}
        for item in value.values():
            walk(item)
    elif type(value) is list:
        for item in value:
            walk(item)

walk(summary)
start = json.loads((ROOT / summary['public_start_summary']['path']).read_bytes())
interface = json.loads((ROOT / summary['public_interface_summary']['path']).read_bytes())
observation = json.loads((ROOT / summary['public_admission_observation']['path']).read_bytes())
for value in (start, interface, observation):
    walk(value)
    assert value['binding'] == summary['binding']
assert start['task_unchanged'] == interface['task_unchanged'] == observation['task_before'] == task_ref
assert observation['snapshot_exact_current_bytes'] is True
assert [x['interface'] for x in observation['calls']] == [
    'source_records.admitted_scope', 'native_delivery.snapshot', 'source_records.retained_scope',
    'source_records.task_record(binding, admission)', 'collaboration_task.Context.current']
assert observation['calls'][0]['returned_scope'] == WORK.parent.relative_to(ROOT).as_posix()
assert observation['calls'][1]['returned_reference'] == summary['public_snapshot']
assert observation['calls'][2]['returned_scope'] == observation['calls'][0]['returned_scope']
assert observation['calls'][3]['observed_revision'] == 1391 and observation['calls'][4]['actual_return'] is None
assert observation['context_binding']['native_id'] == a['native_id']
assert (ROOT / summary['public_snapshot']['path']).read_bytes() == TASK.read_bytes()
processes = []
for result in (start, interface):
    for kind in ('list', 'digest'):
        coverage = result['checkpoint'][kind]
        assert coverage['total'] == 0 and coverage['complete_permitted_coverage'] is True
        assert len(coverage['pages']) == 1
        page_ref = coverage['pages'][0]['result']
        page = json.loads((ROOT / page_ref['path']).read_bytes())
        assert page['offset'] == page['remaining'] == page['returned'] == page['total'] == 0 and page['items'] == []
        execution_ref = coverage['pages'][0]['execution']
        execution = json.loads((ROOT / execution_ref['path']).read_bytes())
        assert execution['exit_code'] == 0 and execution['process_joined'] is True and execution['stderr'] == ''
        assert json.loads(execution['stdout']) == page
        processes.append(execution_ref)
    pending = json.loads((ROOT / result['pending']['result']['path']).read_bytes())
    assert pending == {'persistence_is_delivery': False, 'remaining': 0, 'requests': [], 'wake': False}
    execution_ref = result['pending']['execution']
    execution = json.loads((ROOT / execution_ref['path']).read_bytes())
    assert execution['exit_code'] == 0 and execution['process_joined'] is True and execution['stderr'] == ''
    assert json.loads(execution['stdout']) == pending
    processes.append(execution_ref)
assert len(processes) == 6
assert summary['coverage']['acknowledgments_needed'] == summary['coverage']['native_notifications_needed'] == 0
assert [x['chunk'] for x in summary['actual_content_reads']] == ['c4c4e5', '24cfa3']
contract_path = BASE / 'contract-G5-FOUNDATIONS-RB-round3.json'
assert ref(contract_path)['sha256'] == '8171916bc1ab0284bfc62b0481f40a5d09a237d8e50b8806f664615a7745f28d'
contract = json.loads(contract_path.read_bytes())
for binding in a['context']:
    assert ref(ROOT / binding['path']) == binding
assert contract['criteria'] == st['baseline']['criteria'] and len(contract['criteria']) == 3
assert summary['manager_disposition']['sha256'] == 'dda8a627185a347e28403148bbe18d99dffb8f15a6a6f8d571b409ab81efa276'
inspection = save('foundations-RB-round3-admission-inspection.json', {
    'status': 'passed_current_administrative_gates_only', 'summary': ref(summary_path), 'source': ref(Path(__file__)),
    'task': task_ref, 'revision': 1391, 'checked_references': list(checked.values()), 'mismatches': [],
    'manual_reads': ['9ca322 complete aggregate', '5cb7eb complete corrected admission source',
                     '3c4809 complete interface source', '5d66ad complete correction, public observation, both summaries and all actual page/pending/process records'],
    'actual_terminals': summary['actual_outer_terminals'] + [{'writer': 'aggregate', 'terminal_chunk': 'fbcb31', 'exit_code': 0, 'provenance': 'Actual owner native report received by manager; external to the aggregate.'}],
    'processes': processes,
    'authority': 'Genuine current admitted scope/public snapshot/reopen/Context and both complete permitted checkpoints; retained_scope is historical provenance only.',
    'disclosure': summary['disclosure'], 'disposition': summary['manager_disposition'],
    'disposition_acknowledgment': summary['disposition_read_acknowledgment'],
    'limitations': 'No proof, scientific audit, reviewer verdict or native qualification credit; truncated memory output remains uncharacterized, with no pristine-context claim.'})
release = save('foundations-RB-round3-NEW-substantive-release.json', {
    'kind': 'NEW_substantive_mapped_reviewer_release', 'assignment_id': 'G5-FOUNDATIONS-RB', 'native_id': a['native_id'],
    'task_id': state['task_id'], 'execution_id': o['execution_id'], 'generation': 5, 'round': 3,
    'baseline': st['digest'], 'contract': ref(contract_path), 'current_release_task': task_ref, 'release_revision': 1391,
    'public_admission': summary['public_snapshot'], 'administrative_inspection': inspection,
    'required_read_inspection': ref(BASE / 'foundations-RB-round3-read-inspection.json'),
    'read_acknowledgment': summary['read_acknowledgment'], 'disclosure': summary['disclosure'],
    'disposition': summary['manager_disposition'], 'criteria': contract['criteria'], 'writes': contract['writes'],
    'scope': 'Complete original mapped B review,63selected/41home-owner/21open-owner obligations and original3criteria. Full33requirements/34units/ninepapers remain later.',
    'instructions': [
        'Begin complete assigned-only substantive review under the exact unchanged contract. Fulfill every explicit before-use source/qualification/applicability read before relying on a result or interface.',
        'Preserve a substantive immutable first assessment with actual read scope, concrete reasoning and limitations before other current verdicts or comparative feedback. Send only its exact path/hash and administrative status until the manager confirms the first-assessment barrier.',
        'Examine actual claims/proof attempts, source domains, models/nonvacuity and individually unresolved obligations. Preserve original meaning and all required attempts; no invented laws, weakened theorem or blanket deferral. Proposal-stage review is distinct from integrated scientific/formal acceptance.',
        'Preserve the actual administrative-memory disclosure, exact disposition and acknowledged limitation in first/final returns. No unseen-output or pristine-context claim; historical recall is not scientific evidence or authority to alter current duties.',
        'Reuse exact unchanged successful evidence only where the contract permits and applicability is established; ownership changes alone do not require replay of the long common reader. Retain failures and current uncovered duties individually.',
        'Produce the real current native research_draft review, inspect every page, perform actual promotion/freshness and retain exact terminal evidence. Use genuinely current public producer/native routes at actual use; immutable1391 snapshot is provenance, not a perpetual current lease.',
        'Keep all current limits: native export2,000,000,000decimal bytes,4GiB memory/300seconds/16processes/64KiB diagnostics/4096entries and separatePDF128MiB. No automatic increase, profile workaround or qualification-only substitute.',
        'Complete before-revision and final collaboration checkpoints. Return exact mandatory findings with finite correction scope or current complete review; optional cleanup does not prolong the assignment. Stop actual processes/writes and return immutable final artifacts/actual terminals.'
    ],
    'separation': 'No peer candidate/verdict/private source/diagnostic/export/page access before its permitted gate; no canonical/shared/profile/knowledge/Git write or nested delegation.',
    'timestamp': datetime.datetime.now(datetime.timezone.utc).isoformat()})
assert ref(TASK) == task_ref
print(json.dumps({'inspection': inspection, 'release': release, 'checked_references': len(checked), 'task_revision': 1391}), flush=True)
