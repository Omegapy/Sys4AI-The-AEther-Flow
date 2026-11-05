"""Evidence-only predicate staging outside installed owner scope; no adoption."""
from pathlib import Path
import ast
import difflib
import gc
import hashlib
import json
import re
import statistics
import time

ROOT = Path.cwd()
BASE = ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5'
STAGE = BASE / 'orchestration-text-probe-r1388'
SOURCE = ROOT / '.agents/skills/agent-task/scripts/orchestration_state.py'
TASK = ROOT / 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == '4558413785f2135e4103a18dc7d140059af53a27928cabf71beeba13a3d7fcc9'
assert hashlib.sha256(TASK.read_bytes()).hexdigest() == 'fb8cf614d8002b6fea8f10b6c9bbe2674f4c8b055afb25e7f78b5ba3d2002658'
STAGE.mkdir(exist_ok=False)
source = SOURCE.read_text()
tree = ast.parse(source)
text_node = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == 'text')
old = ast.get_source_segment(source, text_node)
old_predicate = "not any(ord(c) < 32 and c not in '\\n\\t' for c in value)"
assert old_predicate in old
new = old.replace(old_predicate, "(not _TEXT_C0.search(value) if type(value) is str else not any(ord(c) < 32 and c not in '\\n\\t' for c in value))")
replacement = "_TEXT_C0 = re.compile(r'[\\x00-\\x08\\x0b-\\x1f]')\n\n\n" + new
assert source.count(old) == 1
candidate = source.replace(old, replacement)
ast.parse(candidate)
for name, data in [('orchestration_state.before.py', source), ('orchestration_state.candidate.py', candidate),
                   ('predicate.diff', ''.join(difflib.unified_diff(source.splitlines(True), candidate.splitlines(True), fromfile='installed/orchestration_state.py', tofile='evidence-only/orchestration_state.py')))]:
    with (STAGE / name).open('x') as stream: stream.write(data)

def load(body):
    nodes = ast.parse(body).body
    chosen = [node for node in nodes if isinstance(node, ast.ClassDef) and node.name == 'OrchestrationError'
              or isinstance(node, ast.FunctionDef) and node.name in {'need', 'text'}
              or isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == '_TEXT_C0' for t in node.targets)]
    namespace = {'re': re}
    exec(compile(ast.fix_missing_locations(ast.Module(body=chosen, type_ignores=[])), '<isolated-text-probe>', 'exec'), namespace)
    return namespace
left, right = load(source), load(candidate)
def observe(namespace, value, nullable=False):
    try:
        result = namespace['text'](value, nullable)
        return ('ok', result)
    except Exception as exc:
        return ('error', type(exc).__name__, getattr(exc, 'code', None), str(exc))

cases = [(f'codepoint-{i}', 'x'+chr(i)+'y', False) for i in range(160)]
cases += [('nullable_none',None,True),('nonnull_none',None,False),('blank',' \n\t',False),('unicode_blank','\u2003',False),
          ('unicode_nonblank','é😀\u200b',False),('surrogate_pair','x\ud83d\ude00',False),
          ('exact_20000','x'*20000,False),('above_20000','x'*20001,False),('wrong_type',[],False)]
class Iterated(str):
    def __iter__(self): return iter('\x00')
class Strange(str):
    def __iter__(self): return iter([1])
class Blank(str):
    def strip(self): return ''
cases += [('subclass_iteration',Iterated('abc'),False),('subclass_error',Strange('abc'),False),('subclass_strip',Blank('abc'),False)]
rows=[]
for name,value,nullable in cases:
    a=observe(left,value,nullable);b=observe(right,value,nullable)
    assert a==b,(name,a,b)
    rows.append({'case':name,'equal':True,'outcome':a})
values=[]
def gather(value):
    if type(value) is str: values.append(value)
    elif type(value) is dict:
        for item in value.values(): gather(item)
    elif type(value) is list:
        for item in value:gather(item)
gather(json.loads(TASK.read_bytes()))
old_outcomes=[observe(left,value) for value in values]
assert old_outcomes==[observe(right,value) for value in values]
samples={'original':[],'candidate':[]}
for i in range(5):
    for label,namespace in ([('original',left),('candidate',right)] if i%2==0 else [('candidate',right),('original',left)]):
        gc.collect();start=time.perf_counter()
        outcomes=[observe(namespace,value) for value in values]
        elapsed=time.perf_counter()-start
        assert outcomes==old_outcomes
        samples[label].append(elapsed)
assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == '4558413785f2135e4103a18dc7d140059af53a27928cabf71beeba13a3d7fcc9'
assert hashlib.sha256(TASK.read_bytes()).hexdigest() == 'fb8cf614d8002b6fea8f10b6c9bbe2674f4c8b055afb25e7f78b5ba3d2002658'
def ref(path):return {'path':str(path.relative_to(ROOT)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
result={'status':'passed_isolated_predicate_probe_only','candidate':ref(STAGE/'orchestration_state.candidate.py'),
        'source':ref(SOURCE),'diff':ref(STAGE/'predicate.diff'),'probe_source':ref(Path(__file__)),
        'finite_cases':rows,'current_task_string_leaf_count':len(values),'current_task_string_leaf_outcomes_equal':True,
        'samples_seconds':samples,'medians':{k:statistics.median(v) for k,v in samples.items()},'task':ref(TASK),
        'authority_boundary':'Staged evidence only under manager BASE. orchestration_state.py is outside the current manager installed write grant. No adoption authority inferred.',
        'limitations':'All current Task string leaves are a workload proxy, not the exact guard text-call sequence. No whole owner/guard/native or scientific invocation and no private candidate body read. No installed source changed.'}
path=STAGE/'probe-result.json'
with path.open('x') as stream:json.dump(result,stream,indent=2);stream.write('\n')
print(json.dumps({'status':result['status'],'finite_cases':len(rows),'string_leaves':len(values),'medians':result['medians'],'result':ref(path)}),flush=True)
