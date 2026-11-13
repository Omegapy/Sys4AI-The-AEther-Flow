"""Apply the reviewed remaining migration capacity at the stopped Relativistic boundary."""

from datetime import datetime, timedelta
from functools import partial
import json
import sys

from adopt_sustained_capacity import reopen
from geometry_initial_stop import latest_roster
from prepare_remaining_capacity import ENGINE_SHA, FIXED, INTENT, MANAGER, PLAN, STAGE, STATE, TASK, encoded, exact, measure, ref, save
from task_operations import ACTOR, state


REVIEW = MANAGER.parent / 'bootstrap-g6/task-capacity-remaining-director-review.json'
REVIEW_SHA = 'b366aa8eead2a85ade299b1e55fb09e82e558c68663f53d2375a1cf8d33cfbcb'
IMPLEMENTER = 'G6-RELATIVISTIC-IMPL'


def adopt():
    sys.path.insert(0, str(MANAGER / 'task-capacity-geometry'))
    import adopt as ordinary

    ordinary.STAGE, ordinary.REVIEW, ordinary.REVIEW_SHA = STAGE, REVIEW, REVIEW_SHA
    ordinary.REVIEW_REVISION, ordinary.LIMITS, ordinary.COMPLETED = FIXED, [STATE, INTENT], {IMPLEMENTER}
    task = state()
    head, plan = ref(TASK), ref(PLAN)
    closure = ref(MANAGER / 'relativistic-managed-plan-closure-r498.json')
    complete = json.loads(exact(closure))
    assert complete['task'] == head and complete['plan'] == plan and complete['task_revision'] == task['revision']
    final = json.loads(exact(complete['verification']))
    delivery = json.loads(exact(final['exact_delivery_inspection']))
    assert final['all_owned_processes_stopped'] and not final['material_threads']
    selected = task['orchestration']['assignments'][IMPLEMENTER]
    assert selected['state'] == 'completed' and selected['native_id'] == ACTOR + '/relativistic_impl'
    roster = latest_roster()
    observed = datetime.fromisoformat(roster['observed_at'])
    status = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert {name for name, value in status.items() if value == 'running'} == {'/root', ACTOR}
    assert all(isinstance(value, dict) and set(value) == {'completed'}
               for name, value in status.items() if name not in {'/root', ACTOR})
    boundary = save(f'adoption-stopped-boundary-r{task["revision"]}.json', encoded({
        'compatible_stopped': True, 'task': head, 'plan': plan, 'revision': task['revision'],
        'completed': {IMPLEMENTER: delivery['terminal']}, 'verified_plan_closure': closure,
        'independent_stop_inspection': final['exact_delivery_inspection'],
        'current_canonical_bytes': len(exact(head)), 'actual_native_roster': roster,
    }))
    native = {'actor_id': ACTOR, 'actor_kind': 'manager', 'observed_at': observed.isoformat(),
              'expires_at': (observed + timedelta(seconds=300)).isoformat(), 'native_receipt': roster['receipt']}
    documentation = ref(STAGE / 'documentation-edition.json')
    ordinary.main(boundary, native, verified_closure=('TASK-019', 19), documentation=documentation)


if __name__ == '__main__':
    if sys.argv[1:] == ['adopt']:
        adopt()
    else:
        assert len(sys.argv) == 3 and sys.argv[1] == 'reopen'
        actor = ACTOR + '/relativistic_impl'
        selected, = [row for row in latest_roster()['receipt']['result']['agents'] if row['agent_name'] == actor]
        status = selected['agent_status']
        assert isinstance(status, dict) and set(status) == {'completed'}
        observed = partial(measure, assignment=IMPLEMENTER, actor=actor, status=status)
        reopen(sys.argv[2], stage=STAGE, engine_sha=ENGINE_SHA, limits=(STATE, INTENT), measure_guard=observed)
