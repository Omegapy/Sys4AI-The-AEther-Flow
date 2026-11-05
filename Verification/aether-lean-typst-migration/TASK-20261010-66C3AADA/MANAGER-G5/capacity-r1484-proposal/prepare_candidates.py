"""Prepare exact selected-capacity candidates only; never publish installed bytes."""
from pathlib import Path
import ast
import copy
import difflib
import hashlib
import json

STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
TASK = '.agents/skills/agent-task/scripts/task_state.py'
POLICY = '.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json'
OLD_TASK = '68fda1b3ce16b0154d5254954de52df7bc2440176531f095fb9f9c6e313c6e57'
OLD_POLICY = 'ec2a45ee65a4b584af4776c915a0df8de351285f9738f5ef88a24b012846bbc7'
def sha(b): return hashlib.sha256(b).hexdigest()
def ref(p): return {'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p.read_bytes())}
def write(p,raw):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as f:f.write(raw)
    return ref(p)
def enc(v): return (json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode()
old_policy=(ROOT/POLICY).read_bytes();old_task=(ROOT/TASK).read_bytes()
assert sha(old_policy)==OLD_POLICY and sha(old_task)==OLD_TASK
policy=json.loads(old_policy);new_policy=copy.deepcopy(policy)
new_policy['exceptions'][0].update(state_max_bytes=8000000,intent_max_bytes=9000000)
assert {k:v for k,v in new_policy['exceptions'][0].items() if k not in ('state_max_bytes','intent_max_bytes')} == {k:v for k,v in policy['exceptions'][0].items() if k not in ('state_max_bytes','intent_max_bytes')}
policy_bytes=enc(new_policy);new_pin=sha(policy_bytes)
final_task=old_task.decode().replace(OLD_POLICY,new_pin)
assert old_task.decode().count(OLD_POLICY)==1
bridge=old_task.decode().replace('MIGRATION_CAPACITY_POLICY_SHA256 = "'+OLD_POLICY+'"',
    'MIGRATION_CAPACITY_POLICY_SHA256 = "'+OLD_POLICY+'"\nMIGRATION_CAPACITY_SUCCESSOR_SHA256 = "'+new_pin+'"')
needle='    if len(raw) > 16_384 or hashlib.sha256(raw).hexdigest() != expected:\n'
assert bridge.count(needle)==1
bridge=bridge.replace(needle,'    accepted = {expected}\n    if task_id == "TASK-20261010-66C3AADA":\n        accepted.add(MIGRATION_CAPACITY_SUCCESSOR_SHA256)\n    if len(raw) > 16_384 or hashlib.sha256(raw).hexdigest() not in accepted:\n')
changes=[]
def change(path,raw,edition='final'):
    old=(ROOT/path).read_bytes();pre=STAGE/'preimages'/path
    if not pre.exists():write(pre,old)
    candidate=write(STAGE/edition/path,raw)
    if path.endswith('.py'):ast.parse(raw)
    delta=''.join(difflib.unified_diff(old.decode().splitlines(True),raw.decode().splitlines(True),fromfile='installed/'+path,tofile=edition+'/'+path))
    diff=write(STAGE/'diffs'/(str(len(changes))+'.diff'),delta.encode())
    changes.append({'target':path,'edition':edition,'preimage':ref(pre),'candidate':candidate,'diff':diff,'bytes':len(raw)})
change(POLICY,policy_bytes)
change(TASK,bridge.encode(),'bridge')
change(TASK,final_task.encode())
adapter='.agents/skills/collaborate/scripts/collaboration_task.py'
source=(ROOT/adapter).read_text();assert source.count(OLD_TASK)==source.count(OLD_POLICY)==1
next_adapter=source.replace(OLD_TASK,sha(final_task.encode())).replace(OLD_POLICY,new_pin)
change(adapter,next_adapter.encode())
def profiles(text):
    tree=ast.parse(text)
    return next(ast.literal_eval(x.value) for x in tree.body if isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='OWNER_PROFILES' for t in x.targets))
old_profiles=sha(json.dumps(profiles(source),sort_keys=True,separators=(',',':')).encode())
new_profiles=sha(json.dumps(profiles(next_adapter),sort_keys=True,separators=(',',':')).encode())
installer='.agents/skills/collaborate/scripts/collaboration_install.py';text=(ROOT/installer).read_text();assert text.count(old_profiles)==1
change(installer,text.replace(old_profiles,new_profiles).encode())
app='.agents/skills/ontology/assets/project-app/owner-compatibility.json';text=(ROOT/app).read_text()
assert text.count(OLD_TASK)==text.count(OLD_POLICY)==1
change(app,text.replace(OLD_TASK,sha(final_task.encode())).replace(OLD_POLICY,new_pin).encode())
contract='.agents/skills/agent-task/references/task-system-contract.md';text=(ROOT/contract).read_text()
anchor='Schema version 1 contains these fields in this order:\n'
assert text.count(anchor)==1
addition='''### Selected migration capacity extension after revision 1484

The exact reviewed successor for this same Task permits 8,000,000 canonical
state bytes and 9,000,000 intent bytes. The 6,000,000/7,000,000 edition above is
retained predecessor evidence. Original revision-268 identity, event-prefix,
history, writer, execution and manager bindings remain unchanged, as do the
1,000,000-byte formatting cutoff, other Task/default limits and all guard budgets.
This numeric bound is not a guarantee that future full-guard timing or all
remaining work will fit; actual finite owner/compatibility evidence governs.
No automatic later increase or history deletion is permitted.

'''
change(contract,text.replace(anchor,addition+anchor).encode())
test='.agents/skills/agent-task/tests/test_migration_task_capacity_exception.py';text=(ROOT/test).read_text()
assert '6000000' in text and '7000000' in text
change(test,text.replace('6000000','8000000').replace('7000000','9000000').encode())
# Exact unchanged support for isolated imports/tests, never an installed copy.
for edition in ('bridge','final'):
    for path in ('.agents/skills/agent-task/scripts/orchestration_state.py',
                 '.agents/skills/agent-task/scripts/native_observations.py',
                 '.agents/skills/agent-task/assets/task-capacity-exceptions.json',
                 '.agents/skills/agent-task/tests/test_task_capacity_exception.py'):
        write(STAGE/edition/path,(ROOT/path).read_bytes())
write(STAGE/'bridge'/POLICY,old_policy)
manifest={'status':'staged_only_unvalidated','changes':changes,'old_policy_pin':OLD_POLICY,'successor_policy_pin':new_pin,
    'bridge_helper':ref(STAGE/'bridge'/TASK),'final_helper':ref(STAGE/'final'/TASK),
    'proposal':ref(STAGE/'proposal.json'),'task_preimage':ref(STAGE/'task-r1484.json'),
    'unprepared':'Exact guard adapter/bootstrap/config bridge/final companions depend on actual finite verification records; no setup grant or publication prepared yet.',
    'preservation':'No installed/canonical file changed; no native/scientific call, guard mutation or reused exceptional recovery.'}
out=write(STAGE/'candidate-manifest.json',enc(manifest))
print(json.dumps({'manifest':out,'changes':len(changes),'policy':new_pin,'bridge':manifest['bridge_helper'],'final':manifest['final_helper']}),flush=True)
