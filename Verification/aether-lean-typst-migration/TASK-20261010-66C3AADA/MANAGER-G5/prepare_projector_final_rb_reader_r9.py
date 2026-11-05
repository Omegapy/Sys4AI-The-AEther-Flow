"""Prepare the same final reviewer only after actual stopped R9 positive evidence."""
from team import *
import datetime, sqlite3, tomllib
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def keep(name, value):
    p = BASE / name
    with p.open('x') as f:
        json.dump(value, f, indent=2); f.write('\n')
    return ref(p)

def completed(value):
    return value == 'completed' or isinstance(value, dict) and set(value) == {'completed'}

def read(r):
    assert ref(r['path']) == r, r
    return json.loads((ROOT / r['path']).read_bytes())

def main():
    task_before = ref(TASKDIR / 'task.json'); s = state(); o = s['orchestration']; st = o['subtasks']['PROJECTOR']
    aid = 'G5-PROJECTOR-RB'; a = o['assignments'][aid]
    assert o['writer'] == '/root/migration_manager_g5' and o['stage'] == 'active' and o['generation'] == 5
    assert st['round'] == 9 and st['baseline']['category'] == 'extra-complex'
    assert len(st['baseline']['criteria']) == 3 and len(st['baseline']['slots']) == 6
    acceptance_id = 'G5-ACCEPTANCE-PROJECTOR-R9'
    sy = owner.acceptance_current(o, acceptance_id, s, ROOT, TASKDIR)
    assert sy['assignment_id'] == 'G5-PROJECTOR-SEN' and sy['round'] == 9
    assert set(sy['candidate_ids']) == {'G5-CANDIDATE-PROJECTOR-A-R9', 'G5-CANDIDATE-PROJECTOR-B-R9'}
    assert set(sy['review_ids']) == {'G5-REVIEW-PROJECTOR-A-R9', 'G5-REVIEW-PROJECTOR-B-R9'}
    assert a['state'] == 'completed' and a['native_id'] == '/root/migration_manager_g5/projector_rb' and a['function'] == 'reviewer'
    terminal = artifact_ref('G5-PROJECTOR-IMPL-R9-POSITIVE')
    inspection = ref(BASE / 'projector-positive-reader-r9-manager-inspection.json'); iv = read(inspection)
    assert iv['status'] == 'passed_first_stage_handoff_only'
    inspected_terminal = iv['terminal_handoff']
    assert ref(inspected_terminal['path']) == inspected_terminal and ref(terminal['path']) == terminal
    assert inspected_terminal['sha256'] == terminal['sha256']
    assert (ROOT/inspected_terminal['path']).read_bytes() == (ROOT/terminal['path']).read_bytes()
    read(terminal)
    positive = iv['positive_handoff']; d = read(positive)
    assert d['acceptance'] == acceptance_id and d['round'] == 9 and d['task_revision'] == read(d['owner']['admission'])['revision']
    assert d['owner']['baseline'] == st['digest'] and d['owner']['binding']['assignment'] == 'G5-PROJECTOR-IMPL'
    assert len(d['runs']) == 4 and d['qualification_reruns'] == 0  # Four complete associated native runs; no new-invocation count inferred.
    assert not d['formal_acceptance_claimed'] and not d['independent_reviews_authored']
    assert d['all_native_processes_terminal'] and not d['remaining_native_processes']
    assert [x['criterion'] for x in d['criteria']] == st['baseline']['criteria']
    assert set(d['runs']) == {'compile', 'export', 'trusted_lookup', 'replay'} and len(d['exports']) == 2
    assert set(d['typed']) == {'input-closure', 'target-match', 'axiom-audit', 'kernel-recheck'}
    canonical = ref('aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean')
    assert canonical == d['source'] and canonical['sha256'] == 'f4d497498c00c2e56772f1a985a9ffaaaab91e86010407d07cd21f6ba7f326da'
    prefix = 'projector-final-RB-reader-round9-'
    roster_ref = ref(BASE / (prefix + 'native-roster.json')); roster = read(roster_ref)
    assert roster['receipt']['tool'] == 'collaboration.list_agents'
    entries = roster['receipt']['result']['agents']
    age = (datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.fromisoformat(roster['observed_at'])).total_seconds()
    assert 0 <= age <= 180 and roster['total_slots'] == 4
    assert len({x['agent_name'] for x in entries}) == len(entries)
    assert {'/root', '/root/migration_manager_g5'} <= {x['agent_name'] for x in entries if not completed(x['agent_status'])}
    active = sum(not completed(x['agent_status']) for x in entries)
    assert roster['available_slots'] == 4 - active > 0
    retained = []
    for check_id in ['G5-PROJECTOR-A', 'G5-PROJECTOR-B', 'G5-PROJECTOR-RA', aid, 'G5-PROJECTOR-SEN', 'G5-PROJECTOR-IMPL']:
        ca = o['assignments'][check_id]
        assert ca['state'] == 'completed' and ca['round'] == 9 and ca['baseline'] == st['digest']
        receipt = ca['observations'][-1]['receipt']; assert receipt['tool'] == 'collaboration.list_agents'
        rr = [x for x in receipt['result']['agents'] if x['agent_name'] == ca['native_id']]
        assert len(rr) == 1 and completed(rr[0]['agent_status'])
        live = [x for x in entries if x['agent_name'] == ca['native_id']]
        assert not live or len(live) == 1 and completed(live[0]['agent_status'])
        retained.append({'assignment_id': check_id, 'native_id': ca['native_id'], 'receipt': copy.deepcopy(receipt)})
    retained_ref = keep(prefix + 'retained-terminal-receipts.json', retained)
    con = sqlite3.connect('file:/Users/alex.omegapy/.codex/state_5.sqlite?mode=ro', uri=True); con.row_factory = sqlite3.Row
    rows = [dict(con.execute('SELECT id,source,model,reasoning_effort FROM threads WHERE id=?', (i,)).fetchone()) for i in ['01a12668-55c4-7ab3-a040-31cc870dd8b3', '01a12735-fd3b-72c0-9878-0ae247bda68b']]
    found = con.execute("SELECT id,source,model,reasoning_effort FROM threads WHERE json_valid(source) AND json_extract(source,'$.subagent.thread_spawn.agent_path')=?", (a['native_id'],)).fetchall()
    assert len(found) == 1; rows.append(dict(found[0])); con.close()
    assert all(x['model'] == 'gpt-6-astra' and x['reasoning_effort'] == 'xhigh' for x in rows)
    native = json.loads(rows[-1]['source'])['subagent']['thread_spawn']
    assert native['parent_thread_id'] == rows[1]['id'] and native['agent_path'] == a['native_id'] and native['depth'] == 2
    cfg = pathlib.Path('/Users/alex.omegapy/.codex/config.toml'); raw = cfg.read_bytes(); settings = tomllib.loads(raw.decode()); agents = settings.get('agents', {})
    assert agents.get('default_subagent_model') is None and agents.get('default_subagent_reasoning_effort') is None
    assert not any(isinstance(v, dict) and v.get('config_file') for v in agents.values()) and not (ROOT / '.codex/config.toml').exists()
    settings_ref = keep(prefix + 'native-settings.json', {'at': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'rows': rows, 'model': 'gpt-6-astra', 'effort': 'xhigh', 'config_sha256': hashlib.sha256(raw).hexdigest(), 'overrides': False, 'global_default': {'model': settings.get('model'), 'effort': settings.get('model_reasoning_effort')}, 'scope': 'Actual same-native settings and fresh capacity. Omitted completed handles rely only on genuine exact retained canonical terminal receipts.'})
    run = subprocess.run([PYTHON, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py', '--repo-root', str(ROOT), 'list', '--format', 'json'], capture_output=True, text=True)
    assert run.returncode == 0 and not run.stderr
    cat = json.loads(run.stdout); assert cat['index_status'] == 'current' and not cat['invalid_roles']
    cr = keep(prefix + 'catalog.json', cat); role = copy.deepcopy(a['role']); role['catalog'] = cr
    chosen = next(x for x in cat['valid_roles'] if x['name'] == role['name'])
    for pk, hk, fk in [('agents_path', 'agents_sha256', 'agents_file'), ('role_path', 'role_sha256', 'role_file')]:
        assert chosen['valid'] and role[pk] == chosen[fk] and ref(role[pk])['sha256'] == role[hk] == chosen[hk]
    work = str((TASKDIR / 'artifacts/orchestration/work' / aid).relative_to(ROOT))
    assert a['fit']['writes'] == [work]
    policy = read(artifact_ref('G5-POLICY-PROJECTOR')); assert policy['participants'][aid]['namespace'] == work + '/collaboration'
    prep = BASE / 'projector-final-rb-reader-round9-conditional-instructions.md'
    assert ref(prep)['sha256'] == '1c69814d99336b924bc480e5bbe48fcf50e781b4b4e9819451a01179e5590865'
    paragraphs = prep.read_text().split('\n\n'); assert paragraphs[1].startswith('This is conditional preparation only.')
    paragraphs[1] = 'The same distinct implementer is actually stopped and canonically reconciled. Its registered terminal handoff ' + terminal['sha256'] + ' and exact positive handoff ' + positive['sha256'] + ' bind all four complete Native R12 associations, exact retained/new invocation attribution and two current integrated declaration exports. The passed manager inspection and genuine current G5-ACCEPTANCE-PROJECTOR-R9 are supplied. These are observed results, not planned paths. Actual material input commitment, required read acknowledgement, current admission/checkpoints and NEW substantive release still precede work.'
    instructions = '\n\n'.join(paragraphs); ip = BASE / 'projector-final-rb-reader-round9-instructions.md'
    with ip.open('x') as f: f.write(instructions)
    extra = [settings_ref, artifact_ref(sy['artifact_id']), artifact_ref('G5-PROJECTOR-B-R9-CANDIDATE'), artifact_ref('G5-PROJECTOR-RB-R9-REVIEW'), artifact_ref('G5-PROJECTOR-RB-R8-INTEGRATED-REVIEW'), terminal, positive, inspection, iv['actual_native_terminal'], *d['exports'], *d['typed'].values(), d['resources'], ref(prep), ref(ip)]
    for rr in [*st['baseline']['inputs'], *extra]: assert ref(rr['path']) == rr
    prior_contracts = [r for r in a['context'] if r['path'] == str((BASE / 'contract-G5-PROJECTOR-RB-reader-round9.json').relative_to(ROOT))]
    assert len(prior_contracts) == 1
    contract = read(prior_contracts[0])
    contract.update(role=role, baseline=baseline_ref('PROJECTOR'), inputs=st['baseline']['inputs'], additional_context=extra, round=9, objective=st['baseline']['objective'], criteria=st['baseline']['criteria'], writes=[work], instructions=instructions, scope='Same distinct original RB owns current integrated scientific/nonvacuity review and its own evidence/draft only; no canonical Task/Plan/protected source/profile/Git edits, nested agent, implementer impersonation or final formal acceptance.', perspective='Same distinct current mapped reviewer performs genuine final integrated-source scientific/nonvacuity review. Preserve earlier first assessments and historical/current distinctions; no new initial-independence claim.', deliverable='Immutable current integrated scientific/nonvacuity leaves, complete attributable review and current all-page native research_draft handoff. Later same-implementer full formal, causal-negative/restoration and resource acceptance remain.', stop='Complete the current integrated review/draft or return a concrete mandatory defect; every owned process terminal and writes stopped before the same implementer final phase.')
    cp = keep('contract-G5-PROJECTOR-RB-integrated-reader-round9.json', contract)
    fit = copy.deepcopy(a['fit']); fit.update(writes=[work], deliverable=contract['deliverable'], stop=contract['stop'], rationale=contract['perspective'])
    out = keep(prefix + 'handoff-prepared.json', {'assignment_id': aid, 'role': role, 'fit': fit, 'runtime': {'tools': ['spawn_agent', 'list_agents', 'send_message', 'followup_task', 'interrupt_agent'], 'depth': 3, 'available_slots': roster['available_slots'], 'evidence': [settings_ref, roster_ref, retained_ref, cr]}, 'context': [baseline_ref('PROJECTOR'), *st['baseline']['inputs'], *extra, cp], 'reason': 'Actual stopped R9 positive current-reader/typed handoff with exact native applicability and current acceptance require genuine same-RB integrated reviews. Exact material message precedes inputs and same-native continuation. Fresh paired-role reads remain manager pre-event duty.'})
    assert state() == s and ref(TASKDIR / 'task.json') == task_before
    print(json.dumps({'contract': cp, 'instructions': ref(ip), 'prepared': out, 'positive_handoff': positive, 'writes': [work]}), flush=True)

if __name__ == '__main__':
    main()
