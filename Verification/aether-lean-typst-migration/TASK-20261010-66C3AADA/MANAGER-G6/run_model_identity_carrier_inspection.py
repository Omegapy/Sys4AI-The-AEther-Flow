"""Run the manager's exact strict carrier inspection under the qualified bounds."""

from datetime import datetime, timezone
from threading import Event
import json
import os
import sys
import time

from check_model_identity_carrier import check, load
from run_confined import _supervise_native, native_profile
from task_operations import MANAGER, ROOT, TASK, encoded, keep, ref

FOLDER = 'native-proof-memory-r1697'
PREFIX = f'{FOLDER}/manager-model-identity-carrier-r1755-strict'
RELEASE = MANAGER / 'releases/FOUNDATIONS-INTEGRATION-TARGETS/G6-FOUNDATIONS-INTEGRATION-TARGETS/model-identity-dependent-carrier-r1755.json'
NATIVE = MANAGER.parent / 'work/G6-FOUNDATIONS-INTEGRATION-TARGETS/model-identity-carrier-r1755/v1-native-result.json'


def bindings():
    release, native, task = ref(RELEASE), ref(NATIVE), ref(TASK)
    assert release['sha256'] == 'e439da69e878268c000a5dbadced4796f546eb32c7fcf3f989b0192169778317'
    assert native['sha256'] == 'ca0657b82907e73cbff6c20d7584432ff087124090739523f28530ea783bb6ed'
    assert task['sha256'] == '5de9c8cd2a75fd4608e242e4a7dd09ae9c213a5bf9b3d390f830b04e33c65b9d'
    return release, native, task


def worker():
    release, native, _ = bindings()
    observed = check(load(native), load(release))
    result = keep(f'{PREFIX}-comparison.json', encoded({
        'status': 'exact_current_carrier_and_retained_witness_compare', 'release': release,
        'native': native, **observed,
    }))
    print(json.dumps(result), flush=True)


def supervise():
    release, native, task = bindings()
    prior = ref(MANAGER / f'{PREFIX}-terminal.json')
    assert prior['sha256'] == 'be94815e5a4124207ce917dc073c8df92ab8bb7c04d7e848e18c66ac9328620c'
    profile = load(release)['native_profile']
    limits = native_profile(profile)['limits']
    assert (limits['observed_rss_bytes'], limits['total_seconds']) == (8589934592, 300)
    staging = MANAGER / f'{PREFIX}-stage-v2'
    staging.mkdir()
    argv = [str(ROOT / '.venv/bin/python'), '-B', str(MANAGER / 'run_model_identity_carrier_inspection.py'), 'worker']
    environment = {'PATH': '/usr/bin:/bin', 'PYTHONPATH': str(MANAGER) + ':' + str(ROOT / 'tools/physics'),
                   'LANG': 'en_US.UTF-8'}
    observation, started = _supervise_native(argv, environment, cwd=ROOT, staging=staging, limits=limits,
                                              timeout=limits['total_seconds'], cancel=Event())
    terminal = keep(f'{PREFIX}-terminal-v2.json', encoded({
        'status': observation['status'], 'at': datetime.now(timezone.utc).isoformat(), 'task': task,
        'supervisor_pid': os.getpid(), 'profile': profile, 'limits': limits, 'observations': observation,
        'elapsed_seconds': time.monotonic()-started, 'release': release, 'native': native,
        'script': ref(__file__), 'prior_supervisor_refusal': prior,
    }))
    print(json.dumps({'terminal': terminal, 'status': observation['status'], 'stdout': observation['stdout'],
                      'stderr': observation['stderr'], 'errors': observation['errors']}), flush=True)
    assert ref(TASK) == task
    assert observation['status'] == 'passed' and observation['exit_code'] == 0 and observation['terminal_reaped']
    assert observation['descendants_terminal'] and not observation['remaining_processes']


if __name__ == '__main__':
    if sys.argv[1:] == ['worker']:
        worker()
    else:
        supervise()
