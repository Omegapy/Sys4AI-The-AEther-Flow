"""Adopt the reviewed selected capacity at the verified Dynamics boundary."""

from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
import json
import sys

from geometry_initial_stop import latest_roster
from prepare_sustained_capacity import (ACTOR as IMPLEMENTER_NATIVE, ENGINE, ENGINE_SHA, FIXED, HELPER, INTENT, MANAGER,
                                        PLAN, POLICY, ROOT, STAGE, STATE, TARGET, TASK, encoded, exact, guards,
                                        manifest, measure, owners, ref, save, sha)
from task_operations import ACTOR, state


REVIEW = MANAGER.parent / 'bootstrap-g6/task-capacity-sustained-r1955-director-review.json'
REVIEW_SHA = 'fa25136e1046cbfa5767135cb68138ccc48d6d95ac6e3558499ad766efe46824'
INSTALLATION = 'control_records/collaboration-installation.json'


def adopt():
    sys.path.insert(0, str(MANAGER / 'task-capacity-geometry'))
    import adopt as ordinary

    reviewed = ref(REVIEW)
    assert reviewed['sha256'] == REVIEW_SHA
    review = json.loads(exact(reviewed))
    assert review['task_revision'] == FIXED
    ordinary.STAGE, ordinary.REVIEW, ordinary.REVIEW_SHA = STAGE, REVIEW, REVIEW_SHA
    ordinary.REVIEW_REVISION = FIXED
    ordinary.LIMITS = [STATE, INTENT]
    ordinary.COMPLETED = {TARGET}
    task = state()
    head, plan = ref(TASK), ref(PLAN)
    closure = ref(MANAGER / 'dynamics-managed-plan-closure-r492.json')
    completed = json.loads(exact(closure))
    assert completed['task'] == head and completed['plan'] == plan and completed['task_revision'] == task['revision']
    final = json.loads(exact(completed['verification']))
    inspection = json.loads(exact(final['exact_delivery_inspection']))
    assert final['all_owned_processes_stopped'] and not final['material_threads']
    assert task['orchestration']['assignments'][TARGET]['state'] == 'completed'
    assert task['orchestration']['assignments'][TARGET]['native_id'] == IMPLEMENTER_NATIVE
    roster = latest_roster()
    observed = datetime.fromisoformat(roster['observed_at'])
    actual = roster['receipt']['result']['agents']
    assert {row['agent_name'] for row in actual if row['agent_status'] == 'running'} == {'/root', ACTOR}
    assert all(isinstance(row['agent_status'], dict) and set(row['agent_status']) == {'completed'}
               for row in actual if row['agent_name'] not in {'/root', ACTOR})
    assert all(item['guard']['status'] == 'conformant'
               for item in json.loads(exact(ref(STAGE / 'guard-and-app-tests.json')))['observations']['outcomes'])
    before = len(exact(head))
    boundary = save(f'adoption-stopped-boundary-r{task["revision"]}.json', encoded({
        'compatible_stopped': True, 'task': head, 'plan': plan, 'revision': task['revision'],
        'completed': {TARGET: inspection['terminal']}, 'verified_plan_closure': closure,
        'independent_stop_inspection': final['exact_delivery_inspection'],
        'current_canonical_bytes': before, 'current_headroom': manifest()['prior_limits'][0] - before,
        'actual_native_roster': roster,
    }))
    native = {'actor_id': ACTOR, 'actor_kind': 'manager', 'observed_at': observed.isoformat(),
              'expires_at': (observed + timedelta(seconds=300)).isoformat(), 'native_receipt': roster['receipt']}
    ordinary.main(boundary, native)


def reopen(expected_installation, *, stage=STAGE, engine_sha=ENGINE_SHA, limits=(STATE, INTENT), measure_guard=measure):
    sys.path.insert(0, str((ROOT / ENGINE).parent))
    sys.path.insert(0, str(ROOT / '.agents/skills/collaborate/scripts'))
    import ontology_guards as engine
    from collaboration_install import assess_project
    from collaboration_task import provider_profile, task_module
    from project_app_work import owner_read

    evidence = ref(stage / 'manager-adoption-result.json')
    adopted = json.loads(exact(evidence))
    assert adopted['status'] == 'manager_adoption_complete_director_renewal_pending'
    installation = ref(INSTALLATION)
    old = adopted['collaboration_installation_pre_renewal']
    old_retained = ref(f'control_records/collaboration-installation-history/{old["sha256"]}.json')
    assert installation['sha256'] == expected_installation and old_retained['sha256'] == old['sha256']
    assert exact(old_retained) == exact(adopted['installed']['retained_installation'])
    for row in [*adopted['postimages'], *adopted['guard_records'], adopted['task'], adopted['plan']]:
        exact(row)
    assert engine.ENGINE_SOURCE_SHA256 == engine_sha and engine.profile(ROOT)['enabled']
    status = assess_project(ROOT)
    assert status['enabled'] and status['owner_profile'] == provider_profile(ROOT)[0] == 'current'
    owner = task_module(ROOT)
    folder = (ROOT / TASK).parent
    current, text = owner.read_task_json(folder)
    raw = text.encode()
    assert sha(raw) == adopted['task']['sha256'] and not owner.validate_state_shape(current, folder, text)
    selected = owner.capacity_policy(folder)
    assert (selected['state_max_bytes'], selected['intent_max_bytes']) == limits
    assert owner.retained_task_verifications(current, folder) is not None
    app = SimpleNamespace(root=ROOT, package_root=ROOT / guards.ONTOLOGY, project_id='sys4ai-the-aether-flow')
    app_read = owner_read(app, 'task', 'continue', guards.SELECTOR)['continuation']
    assert (app_read['revision'], app_read['canonical_bytes'], app_read['sha256']) == (current['revision'], len(raw), sha(raw))
    assert 'orchestration' not in app_read
    decision = measure_guard(ROOT, engine, owners.load(ROOT / HELPER, 'sustained_actual_owner'), current['revision'], 'LIVE')
    assert ref(TASK) == adopted['task'] and ref(PLAN) == adopted['plan']
    from geometry_board import preserve

    result = preserve(str((stage / 'live-selected-adoption-verification.json').relative_to(MANAGER)), {
        'status': 'exact_live_capacity_verified' if decision['status'] == 'conformant' else 'actual_enabled_guard_refused',
        'at': datetime.now(timezone.utc).isoformat(), 'manager_adoption': evidence,
        'task': ref(TASK), 'plan': ref(PLAN), 'owner': ref(HELPER), 'policy': ref(POLICY),
        'renewed_installation': installation, 'prior_installation': old_retained, 'provider_status': status,
        'guard': decision, 'canonical_state_max_bytes': limits[0], 'transaction_intent_max_bytes': limits[1],
        'owner_dispatches': 0,
    })
    print(json.dumps({'live_adoption': result, 'guard': decision}), flush=True)
    assert decision['status'] == 'conformant'


if __name__ == '__main__':
    if sys.argv[1:] == ['adopt']:
        adopt()
    else:
        assert len(sys.argv) == 3 and sys.argv[1] == 'reopen'
        reopen(sys.argv[2])
