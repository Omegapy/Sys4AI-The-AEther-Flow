"""Reopen the installed capacity companions and run the live guard without dispatch."""

from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
import json
import sys
import time

from run import APP, ENGINE, HELPER, PLAN, POLICY, REVISION, ROOT, SELECTOR, STAGE, TASK, encoded, exact, guards, owners, ref, save, sha

sys.path.insert(0, str((ROOT / ENGINE).parent))
sys.path.insert(0, str(ROOT / '.agents/skills/collaborate/scripts'))
import ontology_guards
from collaboration_install import assess_project
from collaboration_task import provider_profile, task_module
from project_app_work import owner_read

expected = sys.argv[1]
installation = 'control_records/collaboration-installation.json'
manifest = json.loads((STAGE / 'candidate-manifest.json').read_bytes())
adoption_ref = ref(STAGE / 'manager-adoption-result.json')
assert adoption_ref['sha256'] == 'ff64085a17900db477f8d988389593e9c1cb1679abc47acecf89d840ee9ef59a'
adoption = json.loads(exact(adoption_ref))
outcomes = {}
error = None

try:
    assert ref(installation)['sha256'] == expected
    for binding in adoption['postimages'] + adoption['guard_records'] + [adoption['task'], adoption['plan']]:
        exact(binding)
    history = ref(f'control_records/collaboration-installation-history/{adoption["collaboration_installation_pre_renewal"]["sha256"]}.json')
    assert exact(history) == exact(adoption['installed']['retained_installation'])
    installation_status = assess_project(ROOT)
    assert installation_status['enabled'] and installation_status['owner_profile'] == 'current'
    assert provider_profile(ROOT)[0] == 'current'
    outcomes['installation'] = {'record': ref(installation), 'preserved_prior': history, 'status': installation_status}

    folder = (ROOT / TASK).parent
    provider = task_module(ROOT)
    state, raw = provider.read_task_json(folder)
    assert sha(raw.encode('utf-8')) == adoption['task']['sha256'] and state['revision'] == REVISION
    assert not provider.validate_state_shape(state, folder, raw)
    policy = provider.capacity_policy(folder)
    assert [policy['state_max_bytes'], policy['intent_max_bytes']] == manifest['new_limits']
    outcomes['task_provider'] = {'owner': ref(HELPER), 'policy': ref(POLICY), 'canonical_bytes': len(raw.encode('utf-8')),
                                 'selected_state_bytes': policy['state_max_bytes'], 'selected_intent_bytes': policy['intent_max_bytes']}

    app = SimpleNamespace(root=ROOT, package_root=ROOT / guards.ONTOLOGY, project_id='sys4ai-the-aether-flow')
    start = time.monotonic()
    continuation = owner_read(app, 'task', 'continue', SELECTOR)['continuation']
    assert continuation['revision'] == REVISION and continuation['task_id'] == SELECTOR
    assert continuation['canonical_bytes'] == len(raw.encode('utf-8')) and continuation['sha256'] == adoption['task']['sha256']
    assert 'orchestration' not in continuation
    outcomes['application'] = {'compatibility': ref(APP), 'revision': REVISION, 'canonical_bytes': continuation['canonical_bytes'],
                               'sha256': continuation['sha256'], 'seconds': time.monotonic() - start}

    owner = owners.load(ROOT / HELPER, 'intermediate_capacity_actual_installed_owner')
    decision = guards.measure(ROOT, ontology_guards, owner, 'LIVEPOSTRENEWAL1753')
    outcomes['actual_live_guard'] = decision
    assert decision['status'] == 'conformant', decision
    assert ref(TASK) == adoption['task'] and ref(PLAN) == adoption['plan']
except Exception as exc:
    error = {'type': type(exc).__name__, 'code': getattr(exc, 'code', None), 'message': str(exc)}

value = {
    'status': 'failed' if error else 'live_selected_capacity_and_guard_verified',
    'at': datetime.now(timezone.utc).isoformat(), 'adoption': adoption_ref, 'outcomes': outcomes,
    'actual_task': ref(TASK), 'actual_plan': ref(PLAN), 'owner_dispatches': 0, 'error': error,
}
name = 'live-selected-adoption-refusal.json' if error else 'live-selected-adoption-verification.json'
print(json.dumps({'evidence': save(name, encoded(value)), 'result': value}), flush=True)
assert error is None
