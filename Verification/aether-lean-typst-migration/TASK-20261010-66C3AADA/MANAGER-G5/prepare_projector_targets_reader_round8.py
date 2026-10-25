"""Prepare only after genuine current Native reader-adoption verification."""
from team import *

def exclusive(name, value):
    path = BASE / name
    with path.open('x') as handle:
        json.dump(value, handle, indent=2)
        handle.write('\n')
    return ref(path)

if __name__ == '__main__':
    s = state()
    aid, sid = 'G5-PROJECTOR-TARGETS', 'PROJECTOR-TARGETS'
    a, st = s['orchestration']['assignments'][aid], s['orchestration']['subtasks'][sid]
    assert a['state'] == 'completed' and st['round'] == 7
    assert s['orchestration']['subtasks']['NATIVE-TRUST']['round'] == 9
    assert ref('tools/physics/formal_check.py')['sha256'] == 'fe946b8a81d68751699b0c72cc59519c7b5aadb1d0272f22892704b8827bbbbe'
    sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
    import orchestration_state as owner
    upstream = []
    for dep in st['baseline']['dependencies']:
        verified = owner.verified_current(s['orchestration'], dep, s, ROOT, TASKDIR)
        if verified['result_id']:
            upstream.extend(artifact_ref(key) for key in s['orchestration']['results'][verified['result_id']]['artifact_ids'])
        upstream.extend(verified['inspection'])
    cat = json.loads(subprocess.check_output([PYTHON, '.agents/skills/manage-subagent-roles/scripts/role_catalog.py', '--repo-root', '.', 'list', '--format', 'json'], text=True))
    cr = exclusive('catalog-G5-PROJECTOR-TARGETS-reader-r8.json', cat)
    selected = next(row for row in cat['valid_roles'] if row['name'] == 'physics-mathematics-researcher')
    role = dict(name=selected['name'], agents_path=selected['agents_file'], role_path=selected['role_file'], agents_sha256=selected['agents_sha256'], role_sha256=selected['role_sha256'], catalog=cr)
    assert all(role[key] == a['role'][key] for key in ['name', 'agents_sha256', 'role_sha256'])
    work = 'Verification/aether-lean-typst-migration/' + TASK + '/work/G5-PROJECTOR-TARGETS'
    instructions = ref(BASE / 'projector-targets-reader-refresh-preparation.md')
    assert instructions['sha256'] == '29018fcf4e30fa476a3da9f6ec96cc38377bde40ed5733577bc39e92c2323103'
    sources = [*upstream, instructions, artifact_ref('G5-PROJECTOR-TARGETS-R7-RESULT'),
               *st['verified'][-1]['inspection']]
    for name in ['manager-assembly-round7.json', 'environment-round7.json', 'native-inventory-round7.json',
                 'question-round7.json', 'source-model-round7.json', 'admissibility-round7.json',
                 'native-chain-round7.json', 'operative-evidence-round7.json', 'preparation-checks-round7.json']:
        sources.append(ref(work + '/' + name))
    for path in ['tools/physics/formal_check.py', 'tools/physics/run_confined.py', 'tools/physics/source_records.py',
                 'tools/physics/records_v2.py', 'tools/physics/schema/formal-runtime-v1.json',
                 'aether-flow-ontology/lean/Tools/Export.lean',
                 'aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean',
                 'control_records/physics/native-profiles/pilot-calibrated-v1-r8.json']:
        sources.append(ref(path))
    sources = list({(r['path'], r['sha256']): r for r in sources}.values())
    b = copy.deepcopy(st['baseline'])
    b.update(objective='Refresh independently owned projector environment and typed target bindings after the reviewed formal-reader correction, retaining exact qualified source/object evidence.',
             deliverable='Genuine pure retained execution/type applicability, exact current environment and pending target/policy assembly with full operative closure and unchanged independent witness/model.',
             authority='Authorized full migration and current Native engineering verification; same original independent target owner with only its existing evidence root.',
             stop='Bounded current typed preparation or exact gate; no native operation, scientific redesign, manager approval or protected-source change.')
    for key in ['reads', 'writes', 'protected']:
        b[key] = list(dict.fromkeys(b[key]))
    assert b['writes'] == [work]
    contract = dict(task_id=TASK, execution_id='EXEC-LEAN-TYPST-20261010', generation=5,
                    assignment_id=aid, subtask=sid, round=8, native_id=a['native_id'], role=role,
                    criteria=b['criteria'], reads=b['reads'], writes=b['writes'], protected=b['protected'], sources=sources,
                    required_reads=['SOUL.md', 'ROLE.md', 'SPECS.md', 'README.md', role['agents_path'], role['role_path'],
                                    '.agents/skills/communication/SKILL.md', '.agents/skills/collaborate/SKILL.md',
                                    'Policies/physics-research.md', 'Policies/physics-publication.md'],
                    instructions=(ROOT / instructions['path']).read_text(),
                    admission='Same actual native identity and inherited settings. Exact material message, committed inputs, actual reads and four collaboration checkpoints precede substantive release. Send acknowledgement and remain in native wait_agent until released.',
                    scope='Pure current applicability and immutable typed successors only; all historical producer attribution and original three criteria remain. No nested delegation, native/PDF/profile/source production, Research/Task/Plan/role/knowledge/Git/external writes.')
    cp = exclusive('contract-G5-PROJECTOR-TARGETS-reader-r8.json', contract)
    b['inputs'] = [artifact_ref('G5-POLICY-PROJECTOR-TARGETS'), cp]
    fit = copy.deepcopy(a['fit'])
    fit.update(reads=b['reads'], writes=b['writes'], objective=b['objective'], deliverable=b['deliverable'], stop=b['stop'],
               rationale='Same independent mathematical target owner; exact retained qualified source/object/type evidence plus new adapter-bound environment, no new proof or runtime campaign.')
    prepared = exclusive('projector-targets-reader-r8-prepared.json', dict(baseline=b, role=role, fit=fit, contract=cp, native_id=a['native_id']))
    print(json.dumps({'contract': cp, 'prepared': prepared, 'sources': len(sources), 'mutation': False, 'native_dispatch': False}), flush=True)
