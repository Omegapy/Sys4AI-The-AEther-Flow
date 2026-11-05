"""Conditional first distinct Foundations senior reservation; no mutation or wake."""
from team import *
import datetime
import sqlite3
import tomllib

sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner


def main():
    assert len(sys.argv) == 2, 'Supply the currently assessed senior role name.'
    role_name = sys.argv[1]
    aid, sid, prefix = 'G5-FOUNDATIONS-SEN', 'FOUNDATIONS', 'foundations-SEN-round3-'
    s = state()
    o = s['orchestration']
    st = owner.current_subtask(o, sid, s, ROOT, TASKDIR)
    assert o['writer'] == '/root/migration_manager_g5'
    assert o['stage'] == 'active' and o['generation'] == 5 and s['status'] == 'open'
    assert st['round'] == 3 and st['baseline']['category'] == 'extra-complex'
    assert len(st['baseline']['slots']) == 6 and len(st['baseline']['criteria']) == 3
    assert aid not in o['assignments'], 'An existing assignment/native requires its supported continuation, never replacement.'
    slot = next(x for x in st['baseline']['slots'] if x['slot'] == 'SENIOR')
    assert slot['function'] == 'senior'
    cids = owner.candidate_set(o, sid, s, ROOT, TASKDIR)
    assert set(cids) == {'G5-CANDIDATE-FOUNDATIONS-A-R3', 'G5-CANDIDATE-FOUNDATIONS-B-R3'}
    reviews = owner.review_set(o, sid, cids, ROOT, TASKDIR)
    assert set(reviews) == {'G5-REVIEW-FOUNDATIONS-A-R3', 'G5-REVIEW-FOUNDATIONS-B-R3'}

    def keep(name, value):
        path = BASE / name
        with path.open('x') as f:
            json.dump(value, f, indent=2)
            f.write('\n')
        return ref(path)

    def completed(value):
        return value == 'completed' or isinstance(value, dict) and set(value) == {'completed'}

    roster_ref = ref(BASE / (prefix + 'native-roster.json'))
    roster = json.loads((ROOT / roster_ref['path']).read_bytes())
    assert roster['receipt']['tool'] == 'collaboration.list_agents'
    age = (datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.fromisoformat(roster['observed_at'])).total_seconds()
    assert 0 <= age <= 180
    entries = roster['receipt']['result']['agents']
    assert len({x['agent_name'] for x in entries}) == len(entries)
    for actor in ('/root', o['writer']):
        present = [x for x in entries if x['agent_name'] == actor]
        assert len(present) == 1 and present[0]['agent_status'] == 'running'
    active = sum(not completed(x['agent_status']) for x in entries)
    assert roster['total_slots'] == 4 and roster['available_slots'] == 4 - active > 0
    retained = []
    for check_id in ('G5-FOUNDATIONS-A', 'G5-FOUNDATIONS-B', 'G5-FOUNDATIONS-RA', 'G5-FOUNDATIONS-RB'):
        a = o['assignments'][check_id]
        assert a['state'] == 'completed' and a['round'] == 3 and a['baseline'] == st['digest']
        receipt = a['observations'][-1]['receipt']
        assert receipt['tool'] == 'collaboration.list_agents'
        matching = [x for x in receipt['result']['agents'] if x['agent_name'] == a['native_id']]
        assert len(matching) == 1 and completed(matching[0]['agent_status'])
        present = [x for x in entries if x['agent_name'] == a['native_id']]
        assert not present or len(present) == 1 and completed(present[0]['agent_status'])
        retained.append(dict(assignment_id=check_id, native_id=a['native_id'], receipt=copy.deepcopy(receipt)))

    context_ref = ref(BASE / 'foundations-round3-senior-material-context.json')
    context = json.loads((ROOT / context_ref['path']).read_bytes())
    assert context['kind'] == 'current_foundations_senior_material_context'
    assert context['round'] == 3 and context['baseline'] == st['digest']
    candidates = {x: artifact_ref('G5-FOUNDATIONS-' + x + '-R3-CANDIDATE') for x in 'AB'}
    findings = {x: artifact_ref('G5-FOUNDATIONS-R' + x + '-R3-REVIEW') for x in 'AB'}
    assert context['candidates'] == candidates and context['reviews'] == findings
    barrier_ref = context['first_assessment_barrier']
    assert ref(barrier_ref['path']) == barrier_ref
    barrier = json.loads((ROOT / barrier_ref['path']).read_bytes())
    assert barrier['status'] == 'both_current_immutable_first_assessments_preserved'
    assert barrier['round'] == 3 and barrier['baseline'] == st['digest']
    assert context['candidate_contents_held_through_both_reviewer_launches'] is True
    assert context['all_material_findings_and_disclosures_included'] is True
    assert context['material_refs']
    for r in [*candidates.values(), *findings.values(), *context['material_refs']]:
        assert ref(r['path']) == r

    database = pathlib.Path('/Users/alex.omegapy/.codex/state_5.sqlite')
    con = sqlite3.connect(database.as_uri() + '?mode=ro', uri=True)
    con.row_factory = sqlite3.Row
    rows = [dict(con.execute('SELECT id,source,model,reasoning_effort FROM threads WHERE id=?', (tid,)).fetchone())
            for tid in ('01a12668-55c4-7ab3-a040-31cc870dd8b3', '01a12735-fd3b-72c0-9878-0ae247bda68b')]
    con.close()
    assert all(x['model'] == 'gpt-6-astra' and x['reasoning_effort'] == 'xhigh' for x in rows)
    parent = json.loads(rows[1]['source'])['subagent']['thread_spawn']
    assert parent['parent_thread_id'] == rows[0]['id'] and parent['agent_path'] == '/root/migration_manager_g5'
    config = pathlib.Path('/Users/alex.omegapy/.codex/config.toml')
    raw = config.read_bytes()
    cfg = tomllib.loads(raw.decode())
    agents = cfg.get('agents', {})
    assert agents.get('default_subagent_model') is None and agents.get('default_subagent_reasoning_effort') is None
    assert not any(isinstance(v, dict) and v.get('config_file') for v in agents.values())
    assert not (ROOT / '.codex/config.toml').exists()

    run = subprocess.run([PYTHON, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                          '--repo-root', str(ROOT), 'list', '--format', 'json'], capture_output=True, text=True)
    assert run.returncode == 0 and not run.stderr
    catalog = json.loads(run.stdout)
    assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
    chosen = next(x for x in catalog['valid_roles'] if x['name'] == role_name)
    assert chosen['valid']
    role_read_ref = ref(BASE / (prefix + 'role-read-observation.json'))
    role_read = json.loads((ROOT / role_read_ref['path']).read_bytes())
    assert role_read['role_name'] == role_name and role_read['function'] == 'senior'
    assert role_read['full_agents_read'] is True and role_read['full_role_read'] is True
    assert role_read['agents_sha256'] == chosen['agents_sha256'] and role_read['role_sha256'] == chosen['role_sha256']
    assert role_read['fit_rationale'] and role_read['alternatives']
    for path, digest in ((chosen['agents_file'], chosen['agents_sha256']), (chosen['role_file'], chosen['role_sha256'])):
        assert ref(path)['sha256'] == digest

    packet_ref = next(x for x in st['baseline']['inputs'] if x['path'].endswith('inputs-G5-FOUNDATIONS-round3.json'))
    assert packet_ref['sha256'] == '872bc3a9e9779ee4242a1dab5128beb9b2cdfc3ec8338ba7fb7cf211fb216dbd'
    assert ref(packet_ref['path']) == packet_ref
    packet = json.loads((ROOT / packet_ref['path']).read_bytes())
    for r in packet['selected_inputs']:
        assert ref(r['path']) == r
    instruction_path = BASE / 'foundations-senior-instructions-preparation.md'
    instruction_ref = ref(instruction_path)
    assert instruction_ref['sha256'] == 'adef33a69f3a144a5b75834776c0fb979a1319fc17e50809af57422447458c58'
    instructions = instruction_path.read_text()
    policy_ref = artifact_ref('G5-POLICY-FOUNDATIONS')
    assert ref(policy_ref['path']) == policy_ref
    policy = json.loads((ROOT / policy_ref['path']).read_bytes())
    work = str((TASKDIR / 'artifacts/orchestration/work' / aid).relative_to(ROOT))
    assert policy['participants'][aid]['namespace'] == work + '/collaboration'

    retained_ref = keep(prefix + 'manager-retained-terminal-receipts.json', retained)
    catalog_ref = keep(prefix + 'catalog.json', catalog)
    settings_ref = keep(prefix + 'inheritance-settings.json', dict(
        observed_at=datetime.datetime.now(datetime.timezone.utc).isoformat(), rows=rows,
        effective_model='gpt-6-astra', effective_effort='xhigh', config_sha256=hashlib.sha256(raw).hexdigest(),
        global_default=dict(model=cfg.get('model'), effort=cfg.get('model_reasoning_effort')),
        agent_overrides={}, project_override=False,
        inheritance='Actual full-history spawn inherits the current parent model and reasoning effort without override. This is prelaunch evidence, not a child receipt.',
        context='All current candidates and mapped passes are now explicitly supplied after their real first-assessment barrier and stops. Preserve historical exposure and any current limits; no pristine-context claim. Full roster and raw retained terminal receipts remain manager-only runtime evidence.'))
    role = dict(name=role_name, agents_path=chosen['agents_file'], role_path=chosen['role_file'],
                agents_sha256=chosen['agents_sha256'], role_sha256=chosen['role_sha256'], catalog=catalog_ref)
    extra = [settings_ref, *candidates.values(), *findings.values(), instruction_ref, context_ref, barrier_ref]
    bl = st['baseline']
    raw_reads = bl['reads'] + [str((TASKDIR / 'task.json').relative_to(ROOT)), work, str(BASE.relative_to(ROOT))]
    raw_reads += [x['path'] for x in [baseline_ref(sid), *bl['inputs'], *extra]]
    reads = [p for p in dict.fromkeys(raw_reads) if not any(p != q and p.startswith(q.rstrip('/') + '/') for q in raw_reads)]
    deliverable = ('Immutable coherent Foundations synthesis, full contribution/material disposition and finite distinct-implementer contract, '
                   'all three original criteria separately at proposal scope, current native research_draft with all-page review/freshness, '
                   'and actual process/writer terminal handoff. Independent targets and later integrated scientific/nonvacuity/formal acceptance remain separate.')
    stop = 'Complete current coherent synthesis and real terminal handoff, or an exact material conflict requiring the originating owner; optional expansion is not a stopping prerequisite.'
    contract = dict(task_id=TASK, execution_id='EXEC-LEAN-TYPST-20261010', generation=5,
        assignment_id=aid, subtask=sid, slot='SENIOR', function='senior', round=3, role=role,
        baseline=baseline_ref(sid), inputs=bl['inputs'], additional_context=extra, objective=bl['objective'],
        perspective=slot['perspective'], reads=reads, writes=[work], protected=bl['protected'], criteria=bl['criteria'],
        deliverable=deliverable, stop=stop,
        required_reads=['SOUL.md', 'ROLE.md', 'SPECS.md', role['agents_path'], role['role_path'],
                        'Policies/physics-research.md', 'Policies/physics-publication.md', '.agents/skills/communication/SKILL.md',
                        '.agents/skills/communication-physics-writing/SKILL.md',
                        '.agents/skills/communication-physics-writing/references/lean-typst-publication.md', '.agents/skills/collaborate/SKILL.md'],
        instructions=instructions + '\nCurrent exact R3 candidate/review sets, both substantive immutable first assessments and all attributable material disclosures are supplied in the material context. Preserve the original-solver complete-export outcomes and exact decimal 2000000000 native initial_qualification limit, separate 128MiB PDF limit and all other protections. Actual previously observed failures stay failures. No automatic cap increase, qualification-only substitute or new arbitrary unchanged-work campaign.\n',
        admission='Required reads only after actual reservation/native receipt. Truthfully distinguish fresh full, retained exact and bounded/before-use reads. Committed reads, genuine current public admission, collaboration checkpoints and NEW substantive release precede synthesis/native work.',
        scope='Distinct first senior, fixed own namespace, all63 selected/41 home-owner/21 open-owner duties and all33 requirements/34 units/nine papers. No canonical/shared/runtime/profile/knowledge/Git mutation, target approval, final reviewer-owned acceptance, nested delegation or external distribution.')
    contract_ref = keep('contract-' + aid + '-round3.json', contract)
    all_context = [baseline_ref(sid), *bl['inputs'], *extra, contract_ref]
    for r in all_context:
        assert ref(r['path']) == r
    fit = dict(objective='Coherent complete current Foundations synthesis under the unchanged original015 baseline.',
        capabilities=['Mathematical and physical synthesis of independent full-scope proposals',
                      'Exact source/model/proof correspondence and unresolved-obligation disposition',
                      'Native research exposition and finite independent implementation/acceptance contract'],
        reads=reads, writes=[work], deliverable=deliverable, tools=['exec_command', 'view_image'],
        skills=['communication', 'communication-physics-writing', 'collaborate'],
        authority='Authorized full plan within the current senior evidence grant; no canonical owner or final acceptance authority.',
        risk='Silent weakened premise, incomplete selected inventory, stale native evidence or proposal-origin operative trust.',
        stop=stop, rationale=role_read['fit_rationale'])
    runtime = dict(tools=['spawn_agent', 'list_agents', 'send_message', 'followup_task', 'interrupt_agent'], depth=3,
                   available_slots=roster['available_slots'], evidence=[settings_ref, roster_ref, retained_ref, catalog_ref, role_read_ref])
    data = dict(assignment_id=aid, subtask_id=sid, slot='SENIOR', role=role, fit=fit,
                runtime=runtime, settings=o['settings'], context=all_context)
    owner.validate_event_data('assignment.reserve', data)
    prepared = keep(prefix + 'reservation-prepared.json', dict(kind='assignment.reserve', data=data, contract=contract_ref,
        reason='Actual current complete candidate/mapped-pass sets, both immutable first assessments, full material context and stopped original owners permit the first distinct senior. Reserve through the sole owner, observe actual terminal, spawn once with inherited settings, record actual receipt, then reads/current checkpoints/new release. Preparation itself grants no launch or work.'))
    assert state()['revision'] == s['revision']
    print(json.dumps(dict(contract=contract_ref, prepared=prepared, settings=settings_ref, task_revision=s['revision'])), flush=True)


if __name__ == '__main__':
    main()
