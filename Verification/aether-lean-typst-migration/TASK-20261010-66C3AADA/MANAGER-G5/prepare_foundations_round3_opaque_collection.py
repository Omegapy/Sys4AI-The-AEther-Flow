"""Bind actual stopped solver metadata for the existing opaque collector; no events."""
from team import *
import argparse
import datetime


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--a-terminal-sha256', required=True)
    parser.add_argument('--b-terminal-sha256', required=True)
    args = parser.parse_args()
    s = state()
    o = s['orchestration']
    st = o['subtasks']['FOUNDATIONS']
    assert s['status'] == 'open' and o['stage'] == 'active'
    assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
    assert st['round'] == 3 and st['digest'] == '474c9923906f3d65f21695fd9f4d616c4b9d40e2f0d24b82ed21542c900df111'
    task_ref = ref(TASKDIR / 'task.json')
    owners = {}
    observations = []
    for letter, expected in [('A', args.a_terminal_sha256), ('B', args.b_terminal_sha256)]:
        aid = 'G5-FOUNDATIONS-' + letter
        a = o['assignments'][aid]
        assert a['state'] == 'active' and a['round'] == 3 and a['baseline'] == st['digest']
        assert not any(c['assignment_id'] == aid for c in o['candidates'].values())
        rr = ref(BASE / ('foundations-' + letter + '-round3-terminal-observation.json'))
        assert rr['sha256'] == expected
        row = json.loads((ROOT / rr['path']).read_bytes())
        assert row['kind'] == 'opaque_current_solver_terminal_observation'
        assert row['assignment_id'] == aid and row['round'] == 3 and row['baseline'] == st['digest']
        assert row['native_id'] == a['native_id'] == '/root/migration_manager_g5/foundations_' + letter.lower()
        assert row['candidate_body_parsed'] is False
        assert row['all_handles_terminal'] is True and row['writes_stopped'] is True
        writer = row['actual_final_writer']
        assert writer['exit_code'] == 0 and writer['terminal_chunk']
        assert writer['observation_source'] == 'actual_originating_owner_tool_return'
        receipt = row['native_receipt']
        assert receipt['tool'] == 'collaboration.list_agents'
        matches = [x for x in receipt['result']['agents'] if x['agent_name'] == a['native_id']]
        assert len(matches) == 1
        status = matches[0]['agent_status']
        assert status == 'completed' or isinstance(status, dict) and set(status) == {'completed'}
        candidate = row['candidate']
        assert set(candidate) == {'path', 'sha256'}
        path = ROOT / candidate['path']
        owned = TASKDIR / 'artifacts/orchestration/work' / aid / 'round3'
        assert path.resolve().is_relative_to(owned.resolve()) and path.is_file() and not path.is_symlink()
        assert ref(path) == candidate and path.stat().st_size == row['candidate_bytes'] <= 250000
        evidence = [rr, *row['terminal_evidence']]
        for r in evidence:
            assert set(r) == {'path', 'sha256'} and ref(r['path']) == r
        owners[aid] = {k: copy.deepcopy(row[k]) for k in
                       ['native_id', 'candidate', 'candidate_bytes', 'native_receipt',
                        'actual_final_writer', 'all_handles_terminal', 'writes_stopped']}
        owners[aid]['terminal_evidence'] = evidence
        observations.append(rr)
    assert ref(TASKDIR / 'task.json') == task_ref and state()['revision'] == s['revision']
    metadata = dict(kind='opaque_current_solver_terminal_observations',
        at=datetime.datetime.now(datetime.timezone.utc).isoformat(), round=3, baseline=st['digest'],
        task_revision=s['revision'], task=task_ref, owners=owners, terminal_observations=observations,
        coverage='Actual stopped returns and final writer outcomes, exact candidate sizes/hashes and administrative references only. Candidate bodies remain unparsed and all scientific/layout assessment remains later.',
        next='Run only the existing six serial collection events with actual terminal/revision checks. After any partial commit, reconcile and continue only missing events. Launch both first mapped reviewers before manager private inspection; preserve both substantive first assessments before comparative feedback.')
    out = BASE / 'foundations-round3-candidate-terminal-observations.json'
    with out.open('x') as f:
        json.dump(metadata, f, indent=2)
        f.write('\n')
    print(json.dumps(dict(metadata=ref(out), task_revision=s['revision'], candidate_bodies_read=False)), flush=True)


if __name__ == '__main__':
    main()
