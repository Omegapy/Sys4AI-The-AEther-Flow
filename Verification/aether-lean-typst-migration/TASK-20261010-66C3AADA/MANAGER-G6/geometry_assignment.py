"""Reserve an independent Geometry solver or mapped reviewer through the Task owner."""

import json
import subprocess
import sys

from prepare_geometry import PLAN, SID, load, rel
from task_operations import ACTOR, MANAGER, ROOT, TASK, TASK_DIR, artifact, encoded, event, keep, read, ref, state, task_state


ROLES = {'A': 'physics-mathematics-researcher', 'B': 'physics-mathematics-philosophy-researcher',
         'RA': 'physics-mathematics-researcher', 'RB': 'physics-mathematics-philosophy-researcher'}
TOOLS = ['spawn_agent', 'list_agents', 'send_message', 'followup_task', 'interrupt_agent']


def reserve(slot, observed_roster):
    task = state()
    o = task['orchestration']
    revision = task['revision']
    s = o['subtasks'][SID]
    assert (task['status'], o['stage'], s['baseline']['category']) == ('open', 'active', 'extra-complex')
    active = [row for row in observed_roster['agents'] if row['agent_status'] == 'running' or row['agent_status'] == 'pending_init']
    assert any(row['agent_name'] == ACTOR for row in active)
    capacity = 4 - len(active)
    assert capacity > 0
    assignment = f'G6-GEOMETRY-{slot}'
    native = f'{ACTOR}/geometry_{slot.lower()}'
    assert assignment not in o['assignments'] and not any(row['agent_name'] == native for row in observed_roster['agents'])
    baseline = s['baseline']
    logical = next(row for row in baseline['slots'] if row['slot'] == slot)
    function, perspective = logical['function'], logical['perspective']
    baseline_ref = artifact(task, 'baseline_' + s['digest'])
    policy_ref, common_ref, memory_ref = baseline['inputs']
    common = load(common_ref)
    policy = load(policy_ref)
    assert policy['generation'] == 6 and policy['manager'] == 'MANAGER-G6'
    work = rel(TASK_DIR / 'artifacts/orchestration/work' / assignment)
    assert policy['participants'][assignment]['namespace'] == work + '/collaboration'
    release = rel(MANAGER / 'releases' / SID / assignment)
    predecessor = task_state.capacity_policy(TASK_DIR)['successor']['predecessor']
    read(predecessor)
    mapped, target_refs, source_scopes = {}, [], []
    if function == 'reviewer':
        @task_state.orch.versioned
        def current_candidates(value):
            with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(value, TASK_DIR)):
                return task_state.orch.candidate_set(o, SID, value, ROOT, TASK_DIR)

        current = [o['candidates'][cid] for cid in current_candidates(task)]
        assert all(o['assignments'][row['assignment_id']]['state'] == 'completed' for row in current)
        candidate = next(row for row in current if o['assignments'][row['assignment_id']]['slot'] == logical['solver_slot'])
        origin = o['assignments'][candidate['assignment_id']]
        target_refs = [artifact(task, candidate['artifact_id'])]
        source_scopes = origin['fit']['writes']
        assert len(source_scopes) == 1
        mapped = {'mapped_candidate_id': candidate['candidate_id'], 'mapped_candidate': target_refs[0],
                  'mapped_solver_slot': logical['solver_slot'], 'candidate_scope': source_scopes[0],
                  'first_assessment': 'Use only the assigned exact candidate and its cited evidence. Preserve the first assessment before any peer review verdict. Do not read another candidate, peer reviewer output or raw board files.'}

    raw_catalog = subprocess.check_output([sys.executable, '-B', str(ROOT / '.agents/skills/manage-subagent-roles/scripts/role_catalog.py'),
                                           '--repo-root', str(ROOT), 'list', '--format', 'json'], cwd=ROOT)
    catalog = json.loads(raw_catalog)
    assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
    entry = next(row for row in catalog['valid_roles'] if row['name'] == ROLES[slot])
    catalog_ref = keep(f'{assignment}-catalog-r{revision}.json', raw_catalog)
    role = {'name': entry['name'], 'agents_path': entry['agents_file'], 'role_path': entry['role_file'],
            'agents_sha256': entry['agents_sha256'], 'role_sha256': entry['role_sha256'], 'catalog': catalog_ref}
    assert ref(role['agents_path'])['sha256'] == role['agents_sha256']
    assert ref(role['role_path'])['sha256'] == role['role_sha256']
    settings = ref(MANAGER.parent / 'bootstrap-g6/actual-manager-settings.json')
    assert load(settings)['effort'] == 'max' and load(settings)['model'] == 'gpt-6.1-sol'
    runtime = keep(f'{assignment}-runtime-r{revision}.json', encoded({
        'actual_roster': {'tool': 'collaboration.list_agents', 'result': observed_roster}, 'available_slots': capacity,
        'native_depth': 2, 'tools': TOOLS, 'selected_manager_settings': settings,
        'independence': ('Both native solver forks inherit the selected settings and launch before either Geometry solution is released.'
                         if function == 'solver' else 'Both mapped reviewer forks inherit the selected settings and receive only the mapped candidate and common inputs before independent first assessments.'),
    }))

    contract_name = f'{assignment}-contract.json'
    candidate_refs = [catalog_ref, baseline_ref, *baseline['inputs'], *common['source_and_formal_evidence'], *target_refs]
    names = list(dict.fromkeys([*baseline['reads'], *source_scopes, rel(TASK), rel(PLAN), work, release, predecessor['path'], rel(MANAGER / contract_name),
                               *[row['namespace'] for row in policy['participants'].values()], *[r['path'] for r in candidate_refs]]))
    reads = [p for p in names if not any(p != q and p.startswith(q + '/') for q in names)]
    objective = baseline['objective'] if function == 'solver' else 'Independently verify the exact mapped Geometry candidate against all original criteria.'
    deliverable = (baseline['deliverable'] if function == 'solver' else
                   'Immutable mapped first assessment, precise pass or actionable correction, evidence and stopped-process handoff.')
    required = ['SOUL.md', 'AGENTS.md', 'ROLE.md', 'SPECS.md', role['agents_path'], role['role_path'],
                'Policies/physics-research.md', 'Policies/physics-publication.md',
                '.agents/skills/communication/SKILL.md', '.agents/skills/communication-physics-writing/SKILL.md',
                '.agents/skills/communication-physics-writing/references/lean-typst-publication.md', '.agents/skills/collaborate/SKILL.md']
    contract = keep(contract_name, encoded({
        'task_id': task['task_id'], 'execution_id': o['execution_id'], 'generation': 6, 'subtask_id': SID,
        'assignment_id': assignment, 'native_id': native, 'slot': slot, 'function': function,
        'settings': {'model': 'gpt-6.1-sol', 'effort': 'max'}, 'role': role, 'required_reads': required,
        'baseline': baseline_ref, 'inputs': baseline['inputs'], 'common_packet': common_ref, 'memory': memory_ref, 'policy': policy_ref,
        'owner_predecessor': predecessor, 'work': work, 'release_directory': release, 'reads': reads, 'writes': [work],
        'protected': baseline['protected'], 'objective': objective, 'perspective': perspective,
        'criteria': baseline['criteria'], 'deliverable': deliverable, 'stop': baseline['stop'], **mapped,
        'bootstrap': 'Read only until the manager confirms the actual native receipt, exact paired role reads and a current release. Return only identity, input paths/digests and operational status until both independent first proposals are sealed.',
        'collaboration': 'Use the current installed helper under the exact registered policy. Other participant namespaces are usable only through permitted helper-filtered board calls. Keep all four checkpoint receipts and comply with the first-pass seal and exchange stop.',
        'owner_predecessor_access': 'The digest-bound predecessor is only for the existing owner verification and optional digest confirmation. The historical Task body and individual other candidate material are outside the solver reading scope.',
    }))
    fit = {'objective': objective, 'capabilities': [perspective, 'Lean formalization and source-faithful scientific Typst'],
           'reads': reads, 'writes': [work], 'deliverable': deliverable, 'tools': ['exec_command', 'view_image'],
           'skills': ['communication', 'communication-physics-writing', 'collaborate'], 'authority': baseline['authority'],
           'risk': 'Silent premise change, incomplete index transformation or source correspondence, numerical/approximation overclaim, or sibling exposure.',
           'stop': baseline['stop'], 'rationale': perspective}
    after = event(revision, 'assignment.reserve', {'assignment_id': assignment, 'subtask_id': SID, 'slot': slot,
                  'role': role, 'fit': fit, 'runtime': {'tools': TOOLS, 'depth': 2, 'available_slots': capacity, 'evidence': [runtime]},
                  'settings': o['settings'], 'context': [baseline_ref, *baseline['inputs'], *target_refs, contract]},
                  f'Reserved the distinct Geometry {function} {slot}.', f'Fresh live role catalog and exact input contract SHA-256 {contract["sha256"]}.',
                  'Launch the exact reserved agent once, then verify its actual native receipt and paired role reads.')
    assert after['orchestration']['assignments'][assignment]['state'] == 'reserved'
    print(json.dumps({'contract': contract, 'native': native, 'role': role, 'work': work, 'baseline': baseline_ref, **mapped}), flush=True)


if __name__ == '__main__':
    reserve(sys.argv[1], json.load(sys.stdin))
