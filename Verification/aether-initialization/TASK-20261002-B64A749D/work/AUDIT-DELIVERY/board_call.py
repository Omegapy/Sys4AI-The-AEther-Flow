"""Bounded delivery evidence helper; no Task mutations."""
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path('/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow')
WORK = Path(__file__).parent
BINDING = json.loads((WORK / 'binding.json').read_text())

def board(operation, save, payload=None):
    task = json.loads((ROOT / BINDING['task_path']).read_text())
    assignment = task['orchestration']['assignments']['AUDIT-DELIVERY']
    policy = next(x for x in assignment['context'] if x['path'].endswith('/AUDIT-POLICY-V2.json'))
    command = [sys.executable, str(ROOT / '.agents/skills/collaborate/scripts/collaborate.py'), '--project-root', str(ROOT)]
    for key in ('task_path', 'assignment', 'actor', 'execution', 'generation'):
        command.extend(['--' + key.replace('_', '-'), str(BINDING[key])])
    command.extend(['--policy-path', policy['path'], '--policy-sha256', policy['sha256'], operation])
    if payload is not None:
        path = WORK / (save + '-request.json')
        with path.open('x') as stream:
            json.dump(payload, stream, indent=2)
            stream.write('\n')
        command.extend(['--payload-file', str(path.relative_to(ROOT))])
    else:
        command.extend(['--items', '20'])
    result = subprocess.run(command, capture_output=True, text=True)
    with (WORK / (save + '.json')).open('x') as stream:
        stream.write(result.stdout)
    if result.returncode:
        raise RuntimeError(result.stdout + result.stderr)
    return json.loads(result.stdout)
