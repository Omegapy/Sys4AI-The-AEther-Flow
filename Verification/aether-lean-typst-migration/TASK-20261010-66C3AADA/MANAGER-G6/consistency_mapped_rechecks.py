"""Prepare exact corrected Consistency editions for the original mapped reviewers."""

from datetime import datetime, timezone
import json
import subprocess
import sys

from dynamics_solver_admission import aid, contract
from geometry_board import preserve
from prepare_consistency import SID
from prepare_geometry import PLAN, load
from task_operations import MANAGER, ROOT, TASK, artifact, keep, read, ref, state


def prepare(fixed, previous_review_revision=1986):
    task = state()
    o = task['orchestration']
    head, plan = ref(TASK), ref(PLAN)
    assert task['revision'] == fixed and task['status'] == 'open' and o['stage'] == 'active'
    corrected_ref = ref(MANAGER / f'consistency-current-corrected-candidate-set-r{fixed}.json')
    corrected = load(corrected_ref)
    version = 2 if previous_review_revision == 1986 else 3
    earlier = load(ref(MANAGER / f'consistency-mapped-reviews-r{previous_review_revision}.json'))
    assert corrected['task'] == head and corrected['plan'] == earlier['plan'] == plan
    raw = subprocess.check_output([sys.executable, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                                   '--repo-root', str(ROOT), 'list', '--format', 'json'], cwd=ROOT)
    catalog = json.loads(raw)
    assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
    path = MANAGER / f'consistency-recheck-catalog-r{fixed}.json'
    roles = ref(path) if path.exists() else keep(path.name, raw)
    assert read(roles) == raw
    actions = {}
    for origin, proposal in corrected['candidates'].items():
        slot = f'R{origin}'
        assignment = aid(slot, SID)
        actor = o['assignments'][assignment]
        prior = earlier['reviews'][slot]
        revised = load(proposal['artifact'])
        assert actor['state'] == 'completed' and prior['outcome'] == ('rejected' if version == 2 else 'passed')
        assert revised['originating_candidate'] == proposal['previous_candidate'] and revised['supersedes'] == prior['candidate_id']
        assert artifact(task, o['candidates'][proposal['candidate_id']]['artifact_id']) == proposal['artifact']
        prior_handoff = load(prior['artifact'])
        first = prior_handoff['first_assessment']
        details = load(contract(slot, SID))
        assert actor['native_id'] == details['native_id'] and prior_handoff['mapped_candidate'] == proposal['previous_candidate']
        revision_packet = load(revised['packet'])
        assert revision_packet['candidate'] == proposal['previous_candidate']
        shared = revision_packet.get('shared_source_obligations', [])
        lineage = [revised['release'], revised['packet'], revised['retained_admission'], first]
        recovery = {}
        if slot == 'RB':
            deviation = ref(MANAGER / 'consistency-RB-r1980-scope-disposition.json')
            lineage.append(deviation)
            recovery = {'prior_scope_disposition': deviation,
                        'required_scope_reconciliation': 'Use the exact handoff fields provided here and read only the current fitted paths.'}
            if version == 2:
                assert load(deviation)['first_assessment'] == first
            else:
                check = ref(MANAGER / 'consistency-RB-r1996-recheck-scope-verification.json')
                assert load(check)['first_assessment'] == first
                lineage.append(check)
                recovery['previous_scope_verification'] = check
        for item in lineage:
            read(item)
        role = {**actor['role'], 'catalog': roles}
        row = next(r for r in catalog['valid_roles'] if r['name'] == role['name'])
        assert (role['agents_sha256'], role['role_sha256']) == (row['agents_sha256'], row['role_sha256'])
        packet = preserve(f'releases/CONSISTENCY/{assignment}/consistency-mapped-recheck-v{version}-r{fixed}.json', {
            'kind': 'exact_Consistency_mapped_affected_recheck', 'slot': slot, 'assignment': assignment,
            'native_id': actor['native_id'], 'task_before_binding': head, 'plan': plan, 'baseline': details['baseline'],
            'round': 1, 'mapped_candidate_id': proposal['candidate_id'], 'mapped_candidate': proposal['artifact'],
            'previous_candidate': proposal['previous_candidate'], 'previous_review_id': prior['review_id'],
            'previous_review': prior['artifact'], 'first_assessment': first, 'exact_operational_lineage': lineage,
            'scope': details['work'], 'handoff': details['work'] + f'/round1/mapped-recheck-v{version}/CONSISTENCY-{slot}-R1-V{version}-REVIEW-HANDOFF.json',
            'shared_source_obligations': shared,
            'required_handoff_fields': ['task', 'plan', 'binding', 'release', 'packet', 'retained_admission', 'mapped_candidate',
                                        'mapped_candidate_id', 'outcome', 'criteria_findings', 'first_assessment',
                                        'previous_first_assessment', 'board_checkpoints', 'terminal'],
            'required_terminal_fields': ['task', 'plan', 'binding', 'new_native_runs', 'current_matching'],
            'verification': ('Independently recheck the exact affected manuscript and correspondence against the recorded corrections. '
                             'Inspect every exact revised page. Rebind the still-exact formal and ownership evidence and preserve the first assessment. '
                             'Check every stated shared source obligation directly on your mapped current draft. Preserve the edition-specific prior '
                             'corrections. Record a separate current source and page location for each finding. '
                             'The new assessment binds the current candidate and all original criteria with actual scoped pass or rejection.'),
            **recovery,
        })
        context = [*actor['context'], prior['artifact'], proposal['artifact'], packet]
        assert len(context) == len({item['path'] for item in context})
        paths = list(dict.fromkeys([*actor['fit']['reads'], *[item['path'] for item in [*context, *lineage, roles]]]))
        reads = [p for p in paths if not any(p != q and p.startswith(q.rstrip('/') + '/') for q in paths)]
        actions[slot] = {'assignment': assignment, 'native': actor['native_id'], 'role': role, 'context': context,
                         'packet': packet, 'fit': {**actor['fit'], 'reads': reads}}
        if version > 2:
            actions[slot]['stop_identity'] = load(prior_handoff['release'])['native_identity']
    assert actions and ref(TASK) == head and ref(PLAN) == plan
    prepared = preserve(f'consistency-mapped-rechecks-prepared-r{fixed}.json', {
        'task': head, 'plan': plan, 'corrected': corrected_ref, 'at': datetime.now(timezone.utc).isoformat(), 'actions': actions})
    print(json.dumps({'prepared': prepared, 'actions': {slot: {'native': row['native'], 'packet': row['packet'],
                      'context': [item['sha256'] for item in row['context']]} for slot, row in actions.items()}}), flush=True)


if __name__ == '__main__':
    from consistency_mapped_corrections import bind, release

    mode, value, *edition = sys.argv[1:]
    if mode == 'prepare':
        prepare(int(value), int(edition[0]) if edition else 1986)
    elif mode == 'bind':
        bind(int(value), phase='rechecks', version=int(edition[0]) if edition else 2)
    else:
        assert mode == 'release'
        release(ref(value), json.load(sys.stdin), phase='rechecks')
