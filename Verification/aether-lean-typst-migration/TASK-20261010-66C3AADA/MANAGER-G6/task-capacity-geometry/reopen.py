"""Verify the actual selected Geometry capacity after the Director renewal."""

from datetime import datetime, timezone
import json
from pathlib import Path
import sys
from types import SimpleNamespace


sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from prepare_geometry_capacity import APP, ENGINE, HELPER, POLICY, ROOT, STAGE, TASK, exact, guards, owners, ref, save, sha, encoded

sys.path.insert(0, str((ROOT / ENGINE).parent))
sys.path.insert(0, str(ROOT / '.agents/skills/collaborate/scripts'))
from collaboration_install import assess_project
from collaboration_task import provider_profile, task_module
import ontology_guards
from project_app_work import owner_read


def reopen(expected_installation):
    reference = ref(STAGE / 'manager-adoption-result.json')
    adoption = json.loads(exact(reference))
    assert adoption['status'] == 'manager_adoption_complete_director_renewal_pending'
    installation = ref('control_records/collaboration-installation.json')
    prior = adoption['collaboration_installation_pre_renewal']
    history = ref(f"control_records/collaboration-installation-history/{prior['sha256']}.json")
    assert installation['sha256'] == expected_installation and history['sha256'] == prior['sha256']
    assert exact(history) == exact(adoption['installed']['retained_installation'])
    for item in [*adoption['postimages'], *adoption['guard_records'], adoption['task'], adoption['plan']]:
        exact(item)
    status = assess_project(ROOT)
    assert status['enabled'] and status['owner_profile'] == provider_profile(ROOT)[0] == 'current'
    folder = (ROOT / TASK).parent
    owner = task_module(ROOT)
    current, raw = owner.read_task_json(folder)
    task_bytes = raw.encode('utf-8')
    assert sha(task_bytes) == adoption['task']['sha256'] and not owner.validate_state_shape(current, folder, raw)
    selected = owner.capacity_policy(folder)
    assert (selected['state_max_bytes'], selected['intent_max_bytes']) == (10_000_000, 11_000_000)
    assert owner.retained_task_verifications(current, folder) is not None

    app = SimpleNamespace(root=ROOT, package_root=ROOT / guards.ONTOLOGY, project_id='sys4ai-the-aether-flow')
    continuation = owner_read(app, 'task', 'continue', guards.SELECTOR)['continuation']
    assert (continuation['revision'], continuation['canonical_bytes'], continuation['sha256']) == (
        current['revision'], len(task_bytes), adoption['task']['sha256'])
    assert 'orchestration' not in continuation
    old_request = guards.owner_request

    def request(root, label):
        result = old_request(root, label)
        result['expected_revision'] = current['revision']
        return result

    guards.owner_request = request
    observed = guards.measure(ROOT, ontology_guards, owners.load(ROOT / HELPER, 'geometry_actual_installed_owner'), 'GEOMETRYLIVE')
    result = {'status': 'exact_live_capacity_verified' if observed['status'] == 'conformant' else 'actual_enabled_guard_refused',
              'at': datetime.now(timezone.utc).isoformat(), 'manager_adoption': reference, 'renewed_installation': installation,
              'prior_installation': history, 'provider_status': status, 'actual_task': ref(TASK), 'actual_plan': ref(adoption['plan']['path']),
              'owner': ref(HELPER), 'policy': ref(POLICY), 'app_pins': ref(APP), 'guard': observed, 'owner_dispatches': 0}
    assert result['actual_task'] == adoption['task'] and result['actual_plan'] == adoption['plan']
    suffix = 'verification' if observed['status'] == 'conformant' else 'refusal'
    receipt = save(f'live-selected-adoption-{suffix}.json', encoded(result))
    print(json.dumps({'evidence': receipt, 'guard': observed}), flush=True)
    assert observed['status'] == 'conformant', observed


if __name__ == '__main__':
    reopen(sys.argv[1])
