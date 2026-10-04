"""Exact metadata comparison plus the actual affected recorder startup evidence."""
from pathlib import Path
import ast,hashlib,json
ROOT=Path.cwd();W=ROOT/'Verification/aether-initialization/TASK-20261002-B64A749D/work/AETHER-DELIVERY'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
ref=lambda p:{'path':str(p.relative_to(ROOT)),'sha256':sha(p)}
old=W/'run-confined-before-recorder-v4.py';new=ROOT/'tools/physics/run_confined.py'
assert sha(old)=='816f2439bfafe3e445760ecf659f33500956d9b5b1bbd5fb349f6575576da802'
s=new.read_text();start=s.index('# Isolated -I -S recorder startup');end=s.index('from source_records import ROOT, local_path, admitted_scope, retained_scope',start)
assert s[:start]+s[end:]==old.read_text()
parts=lambda p:{n.name:ast.dump(n,include_attributes=False) for n in ast.parse(p.read_text()).body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
assert parts(old)==parts(new)
profile_path=ROOT/'control_records/physics/tool-profile.json';profile=json.loads(profile_path.read_text());(W/'profile-before-recorder-v4.json').write_bytes(profile_path.read_bytes())
previous=W/'combined-qualification-v2.json';assert sha(previous)=='0323b10bdaec0ec1608bda1f81e77ffd0eb1eca5bf33c44ffb127dd5e435038c'
assert profile['qualified_runner_sha256']==sha(old)
proof=json.loads(previous.read_text());startup_path=W/'recorder-startup-v4.json';startup=json.loads(startup_path.read_text())
assert startup['source_runner_sha256']==sha(new) and startup['status']=='passed' and startup['exit_code']==0 and startup['terminal_reaped_with_wait4'] is True
helper=ROOT/'tools/physics/source_records.py';assert sha(helper)=='dcbcc467719ac69506892c0c53aa949e99f2015e1bea3e81d67763c280c3a616'
receipt={'schema_version':1,'status':'passed','runner_sha256':sha(new),'boundary_context_sha256':proof['boundary_context_sha256'],'predecessor_qualification':ref(previous),'predecessor_runner':ref(old),'current_runner':ref(new),'pinned_helper':ref(helper),'comparison_script':ref(Path(__file__).resolve()),'comparison':'Removing only the explicit adjacent-helper path/hash/origin admission block reproduces every prior runner byte. Every function and class AST is identical, including all Session policy, launch, monitoring, stop/reap, Biber cache and recorder code. Existing selected runtime/profile context was not changed.','actual_affected_startup':ref(startup_path),'scope':'Current isolated recorder startup observed; unchanged denial/timeout and Biber executions remain attributed to their original runner evidence. No fixture paper, corpus compile, new package, changed confinement permission or repeated unaffected runtime check.'}
p=W/'recorder-qualification-v4.json'
with p.open('x') as f:f.write(json.dumps(receipt,indent=2)+'\n')
profile.update(qualified_runner_sha256=sha(new),boundary_evidence=ref(p));profile_path.write_text(json.dumps(profile,indent=2)+'\n')
print(json.dumps({'proof':ref(p),'runner':ref(new),'profile':ref(profile_path)}))
