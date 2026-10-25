"""Conditional same-owner pure delivery refresh after Native round 9."""
from team import *

def exclusive(name, value):
    path = BASE / name
    with path.open('x') as handle:
        json.dump(value, handle, indent=2)
        handle.write('\n')
    return ref(path)

if __name__ == '__main__':
    mode = sys.argv[1]
    assert mode in ('owner', 'consumer')
    aid, sid, prior_round, prior_artifact, policy = {
        'owner': ('G5-NATIVE-DELIVERY', 'NATIVE-DELIVERY', 6, 'G5-NATIVE-DELIVERY-R6-RESULT', 'G5-POLICY-NATIVE-DELIVERY'),
        'consumer': ('G5-DELIVERY-CHECK', 'DELIVERY-CHECK', 3, 'G5-DELIVERY-CHECK-R3-RESULT', 'G5-POLICY-DELIVERY-CHECK'),
    }[mode]
    s = state()
    a, st = s['orchestration']['assignments'][aid], s['orchestration']['subtasks'][sid]
    assert a['state'] == 'completed' and st['round'] == prior_round
    assert s['orchestration']['subtasks']['NATIVE-TRUST']['round'] == 9
    assert ref('tools/physics/formal_check.py')['sha256'] == 'fe946b8a81d68751699b0c72cc59519c7b5aadb1d0272f22892704b8827bbbbe'
    sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
    import orchestration_state as owner
    upstream = []
    for dep in st['baseline']['dependencies']:
        v = owner.verified_current(s['orchestration'], dep, s, ROOT, TASKDIR)
        if v['result_id']:
            upstream.extend(artifact_ref(key) for key in s['orchestration']['results'][v['result_id']]['artifact_ids'])
        upstream.extend(v['inspection'])
    cat = json.loads(subprocess.check_output([PYTHON, '.agents/skills/manage-subagent-roles/scripts/role_catalog.py', '--repo-root', '.', 'list', '--format', 'json'], text=True))
    tag = aid + '-reader-r' + str(prior_round + 1)
    cr = exclusive('catalog-' + tag + '.json', cat)
    r = next(row for row in cat['valid_roles'] if row['name'] == 'physics-delivery-engineer')
    role = dict(name=r['name'], agents_path=r['agents_file'], role_path=r['role_file'], agents_sha256=r['agents_sha256'], role_sha256=r['role_sha256'], catalog=cr)
    assert all(role[key] == a['role'][key] for key in ['name', 'agents_sha256', 'role_sha256'])
    b = copy.deepcopy(st['baseline'])
    work = 'Verification/aether-lean-typst-migration/' + TASK + '/work/' + aid
    assert b['writes'] == [work]
    b.update(objective='Revalidate retained delivery evidence through current pure readers after the exact formal-adapter correction.',
             deliverable='Immutable original-criterion applicability result with genuine current admission, exact retained qualification/runtime/native/visual provenance and any actual affected refusal.',
             authority='Current full migration; same original delivery function and evidence-only scope after Native round 9 verification.',
             stop='Current pure applicability evidence or concrete gate; no new build, qualification, producer, promotion or product/source change.')
    for key in ['reads', 'writes', 'protected']:
        b[key] = list(dict.fromkeys(b[key]))
    runtime = ref('control_records/physics/native-delivery-profiles/delivery-r5.json')
    rt = json.loads((ROOT / runtime['path']).read_bytes())
    consumer_root = 'Verification/aether-lean-typst-migration/' + TASK + '/work/G5-DELIVERY-CHECK'
    sources = [*upstream, artifact_ref(prior_artifact), *st['verified'][-1]['inspection'], runtime]
    sources.extend(v for v in rt.values() if isinstance(v, dict) and set(v) == {'path', 'sha256'})
    for path in ['tools/physics/formal_check.py', 'tools/physics/build.py', 'tools/physics/native_delivery.py',
                 'tools/physics/native_pdf.py', 'tools/physics/run_confined.py', 'tools/physics/source_records.py',
                 'tools/physics/records_v2.py', 'tools/physics/schema/native-delivery-v1.json',
                 'tools/physics/schema/artifact-manifest-v2.json',
                 consumer_root + '/round2/manifest.json', consumer_root + '/round3/result.json',
                 consumer_root + '/round3/pure-current-result.json',
                 'Verification/aether-lean-typst-migration/' + TASK + '/work/G5-NATIVE/reader-performance-stage/preimages/formal_check.py',
                 'Verification/aether-lean-typst-migration/' + TASK + '/work/G5-NATIVE/reader-performance-stage/formal-check-stage02.diff']:
        sources.append(ref(path))
    sources = list({(r['path'], r['sha256']): r for r in sources}.values())
    instructions = [
        'Same original function/native actor and exact inherited settings. Preserve all original criteria, exact whole-workroot grant and four collaboration checkpoints. Read complete new inputs, acknowledge actual hashes and remain in native wait_agent until committed reads and explicit release. No nested delegation or canonical Task/Plan/role/knowledge/Git/external writes.',
        'Only new immutable own evidence is writable. Preserve every prior source, admission, qualification, profile, manifest, candidate, accepted record, pointer, PDF, page, native run and review byte. The sole installed change is the exact reviewed formal adapter plus its added focused test. Attribute old source pins to preserved preimages; never label old source references current or edit old records.',
        'This is pure applicability. Forbid native/producer/process entry. No new profile, boundary test, compiler, export, replay, build, query, render, page review, promotion, publication, tests or source mutation. Genuine current reader refusal must be reported exactly, not ignored or worked around.',
        'Use current real provider admission and capture/reopen the exact current Task. Validate retained native/PDF qualifications and runtime through installed readers. Keep historical producer/consumer admissions as original provenance and current admission as a separate lease. The current consumer must actually demonstrate disjoint qualification/profile/check writes; the qualification producer cannot claim independent consumption of its own writable evidence.',
        'Reopen the retained R2 engineering draft through the actual public freshness reader and its exact original manifest/composition/native run/accounting/page-review/promotion chain. It carries no accepted scientific formal result. Establish the exact changed-adapter input relationship from real files and current readers; do not infer applicability merely because it is an engineering draft. The original three native operations and one all-page review remain retained observations, never new runs.',
        'Preserve the original candidate-versus-promotion-versus-family-publication checks, format-neutral historical v1 behavior and existing nineteen lifecycle fixtures with exact unchanged-source attribution. Do not repeat those fixtures. Preserve the original engineering bibliography limitation; current shared native-YAML and scientific/corpus delivery are separately owned.',
        'Return every original criterion with exact current checks and truthful original native/visual attribution, immutable full result and small reference leaf, four checkpoint records and actual terminal state. A new own evidence result is the actual change; no product change is fabricated. Send a bounded native notice without claiming a board-store post outside the grant. Stop all helper processes and writes after handoff.',
    ]
    if mode == 'owner':
        instructions.append('You remain the original delivery mechanics/qualification owner. Inspect the historical distinct consumer with its retained subject and report that the separately rebound current consumer is still a manager integration condition. Do not impersonate that consumer or change its records.')
    else:
        instructions.append('You remain the distinct original engineering consumer. Pass your genuine current binding to runtime qualification consumption and prove nonoverlap, then perform the public retained-record read. Preserve current pointer and accepted record exactly; no new promotion is required or authorized by this applicability check.')
    cp = exclusive('contract-' + tag + '.json', dict(task_id=TASK, execution_id='EXEC-LEAN-TYPST-20261010', generation=5,
        assignment_id=aid, subtask=sid, round=prior_round + 1, native_id=a['native_id'], role=role,
        criteria=b['criteria'], reads=b['reads'], writes=b['writes'], protected=b['protected'], sources=sources,
        runtime=runtime, instructions=instructions,
        required_reads=['SOUL.md', 'ROLE.md', 'SPECS.md', 'README.md', role['agents_path'], role['role_path'],
                        '.agents/skills/communication/SKILL.md', '.agents/skills/collaborate/SKILL.md',
                        'Policies/physics-research.md', 'Policies/physics-publication.md']))
    b['inputs'] = [artifact_ref(policy), cp]
    fit = copy.deepcopy(a['fit'])
    fit.update(reads=b['reads'], writes=b['writes'], objective=b['objective'], deliverable=b['deliverable'], stop=b['stop'],
               rationale='Same original ' + mode + '; genuine current pure applicability under preserved engineering/runtime evidence, no new native operation.')
    prepared = exclusive(tag + '-prepared.json', dict(baseline=b, role=role, fit=fit, contract=cp, native_id=a['native_id']))
    print(json.dumps({'contract': cp, 'prepared': prepared, 'sources': len(sources), 'mutation': False, 'native_dispatch': False}), flush=True)
