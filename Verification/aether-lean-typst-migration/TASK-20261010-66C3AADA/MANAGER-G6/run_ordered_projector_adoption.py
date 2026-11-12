"""Adopt the inspected current ordered Projector target through bounded manager authority."""

from datetime import datetime, timezone
from threading import Event
import argparse
import json
import os
import time

from run_confined import _supervise_native,native_profile
from task_operations import MANAGER,ROOT,TASK,encoded,keep,read,ref,state

FOLDER = 'native-proof-memory-r1697'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('revision',type=int)
    args = parser.parse_args()
    task_ref = ref(TASK)
    task = state()
    assert task['revision'] == args.revision
    inspected = ref(MANAGER/FOLDER/'foundations-ordered-projector-stopped-inspection-r1772.json')
    assert inspected['sha256'] == '629d45f6b1be84334a59cf7b5f7fe270e31e4cb959f86e06189477c9f0830500'
    evidence = json.loads(read(inspected))
    selected = task['orchestration']['subtasks']['FOUNDATIONS-INTEGRATION-TARGETS']
    assert inspected in selected['verified'][-1]['inspection']
    profile = json.loads(read(evidence['release']))['native_profile']
    limits = native_profile(profile)['limits']
    assert (limits['observed_rss_bytes'],limits['total_seconds']) == (8589934592,300)
    name = f'{FOLDER}/manager-ordered-projector-target-r{args.revision}'
    staging = MANAGER / f'{name}-stage'
    staging.mkdir()
    program = MANAGER / 'adopt_foundations_ordered_projector.py'
    argv = [str(ROOT/'.venv/bin/python'),'-B',str(program),str(args.revision),inspected['path'],inspected['sha256']]
    environment = {'PATH':'/usr/bin:/bin','PYTHONPATH':f'{MANAGER}:{ROOT/"tools/physics"}','LANG':'en_US.UTF-8'}
    observations, launched = _supervise_native(argv,environment,cwd=ROOT,staging=staging,limits=limits,
                                                 timeout=limits['total_seconds'],cancel=Event())
    terminal = keep(f'{name}-terminal.json',encoded({
        'status':observations['status'],'at':datetime.now(timezone.utc).isoformat(),'task':task_ref,
        'profile':profile,'limits':limits,'observations':observations,'elapsed_seconds':time.monotonic()-launched,
        'supervisor_pid':os.getpid(),'adoption_script':ref(program),'verified_inspection':inspected,
    }))
    print(json.dumps({'terminal':terminal,'stdout':observations['stdout'],'stderr':observations['stderr']}),flush=True)
    assert ref(TASK) == task_ref
    assert observations['status']=='passed' and observations['exit_code']==0 and observations['terminal_reaped']
    assert observations['descendants_terminal'] and not observations['remaining_processes']


if __name__ == '__main__':
    main()
