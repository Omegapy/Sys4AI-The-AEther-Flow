"""Commit one already-sent same-owner material handoff through the public owner."""
from team import *

tag = sys.argv[1]
assert tag in ('A', 'B')
aid = 'G5-PROJECTOR-R' + tag
s = state(); a = s['orchestration']['assignments'][aid]
assert s['orchestration']['subtasks']['PROJECTOR']['round'] == 6
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
assert set(owner.candidate_set(s['orchestration'],'PROJECTOR',s,ROOT,TASKDIR))=={'G5-CANDIDATE-PROJECTOR-A-R6','G5-CANDIDATE-PROJECTOR-B-R6'}
assert a['state'] == 'completed' and a['round'] == 5
observed = json.loads((BASE / 'projector-reviewers-round6-native-inheritance-observation.json').read_bytes())
assert observed['retained_terminal_observations'][aid] == a['observations'][-1]
assert any(row['agent_name'] == a['native_id'] and (row['agent_status'] == 'completed' or isinstance(row['agent_status'], dict) and 'completed' in row['agent_status']) for row in a['observations'][-1]['receipt']['result']['agents'])
p = json.loads((BASE / ('inputs-handoff-' + aid + '-round6-pending.json')).read_bytes())
sent = json.loads((BASE / ('projector-reviewers-round6-material-send-' + tag + '.json')).read_bytes())
assert sent['native_id'] == a['native_id'] and sent['artifact_sha256s'] == [r['sha256'] for r in p['context']]
assert sent['tool'] == 'collaboration.send_message'
for r in p['context']:
    assert ref(r['path']) == r, r
catalog = json.loads(subprocess.check_output([PYTHON, '.agents/skills/manage-subagent-roles/scripts/role_catalog.py', '--repo-root', str(ROOT), 'list', '--format', 'json'], text=True))
selected = next(r for r in catalog['valid_roles'] if r['name'] == p['role']['name'])
assert selected['agents_sha256'] == p['role']['agents_sha256'] and selected['role_sha256'] == p['role']['role_sha256']
assert catalog == json.loads((ROOT / p['role']['catalog']['path']).read_bytes())
catalog_path = BASE / ('projector-reviewers-round6-current-catalog-' + tag + '.json')
with catalog_path.open('x') as f:
    json.dump(catalog, f, indent=2); f.write('\n')
p['runtime']['available_slots'] = 2 if tag == 'A' else 1
p['runtime']['evidence'] = [ref(BASE / 'projector-reviewers-round6-native-inheritance-observation.json'), ref(catalog_path), ref(BASE / ('projector-reviewers-round6-material-send-' + tag + '.json'))]
p['receipt'] = sent
request = {
    'label': 'projector-reviewers-round6-inputs-' + tag.lower() + '-oct18', 'kind': 'assignment.inputs', 'data': p,
    'summary': 'Commit exact already-sent current inputs for the same distinct mapped projector reviewer ' + tag + '.',
    'evidence': ['Current exact role catalog and all context hashes rechecked. Actual send_message preceded this call. Prior actual completed observation is retained separately from current roster omission; inherited settings and exact sole write root remain unchanged.'],
    'current_summary': 'The original six-role PROJECTOR round6 retains exact science and native history while genuine adapter-bound current evidence is refreshed. No substantive work is released by this input event.',
    'next_step': 'After both current mapped input events finish, wake the same reviewers for exact required reads, then commit read admissions and checkpoints before substantive release. Preserve each current first assessment before other verdicts.'
}
path = BASE / ('projector-reviewers-round6-inputs-' + tag.lower() + '-request-oct18.json')
with path.open('x') as f:
    json.dump(request, f, indent=2); f.write('\n')
r = subprocess.run([PYTHON, '-B', '-u', str(BASE / 'native_reader_event.py'), str(path)])
raise SystemExit(r.returncode)
