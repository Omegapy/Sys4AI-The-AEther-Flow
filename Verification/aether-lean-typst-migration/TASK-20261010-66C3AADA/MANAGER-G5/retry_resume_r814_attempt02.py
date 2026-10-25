"""One identical ordinary retry after measured conformant read-only diagnosis."""
import ast
from operate import *
s=state()
assert s['revision']==814 and s['status']=='paused' and s['orchestration']['stage']=='stopped'
assert ref(str((TASKDIR/'task.json').relative_to(ROOT)))['sha256']=='7c37bccae44c9506d5c44c456b160a86b11c78dc45719e794356b3ce54cde4f3'
inspection=ref(str((BASE/'resume-r814-authority-inspection.json').relative_to(ROOT)))
source=BASE/'resume_from_r814.py'
for n in ast.parse(source.read_text()).body:
 if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name) and n.targets[0].id in {'reason','response'}:
  exec(compile(ast.Module(body=[n],type_ignores=[]),str(source),'exec'))
 elif isinstance(n,ast.FunctionDef) and n.name=='task_call':
  exec(compile(ast.Module(body=[n],type_ignores=[]),str(source),'exec'))
 elif isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=='task_call' and n.value.args[0].value=='resume-r814-execution':
  n.value.args[0].value='resume-r814-execution-attempt02'
  exec(compile(ast.Module(body=[n],type_ignores=[]),str(source),'exec'));break
