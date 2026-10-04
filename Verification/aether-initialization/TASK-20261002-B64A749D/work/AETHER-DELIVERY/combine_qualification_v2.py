"""One exact handoff comparison; not a general runtime-proof reuse service."""
from pathlib import Path
import ast,hashlib,json,sys
ROOT=Path.cwd();WORK=ROOT/'Verification/aether-initialization/TASK-20261002-B64A749D/work/AETHER-DELIVERY'
sys.path.insert(0,str(ROOT/'tools/physics'))
from source_records import admitted_scope
from run_confined import boundary_context,verify_tool_pin,verify_biber_cache
binding={'task_path':'Tasks/Task-qualify-the-aether-flow-physics-research-workflow-2026-10-02--B64A749D/task.json','assignment':'AETHER-DELIVERY','actor':'/root/aether_manager_g2/qualification/delivery','execution':'EXEC-AETHER-QUALIFICATION-20261002','generation':1}
admitted_scope(binding)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
ref=lambda p:{'path':str(p.relative_to(ROOT)),'sha256':sha(p)}
old=WORK/'run-confined-before-runtime-v2.py';current=ROOT/'tools/physics/run_confined.py'
assert sha(old)=='ff011b977f052340443ae4ad7d3769ce14485d046c5624c1b616f58d92519aaf'
proof=WORK/'boundary-72537100890583/result.json';assert sha(proof)=='4e05619e8c4bba6b8a3b8ed927066bc423598a271dbef09a7b8d2ce72d064438'
class ExcludeBiber(ast.NodeTransformer):
 def visit_If(self,node):
  if ast.dump(node.test,include_attributes=False)==ast.dump(ast.parse("tool == 'biber'",mode='eval').body,include_attributes=False):return None
  return self.generic_visit(node)
def parts(path):
 result={}
 for node in ast.parse(path.read_text()).body:
  if isinstance(node,ast.FunctionDef) and node.name in ('rss_bytes','digest','verify_tool_pin','boundary_context','recorder_launch'):
   result[node.name]=ast.dump(node,include_attributes=False)
  elif isinstance(node,ast.ClassDef) and node.name=='Session':
   for f in node.body:
    if isinstance(f,ast.FunctionDef):result['Session.'+f.name]=ast.dump(ExcludeBiber().visit(f),include_attributes=False)
  elif isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id in ('MAXIMA','POLL_SECONDS') for t in node.targets):
   result[node.targets[0].id]=ast.dump(node,include_attributes=False)
 return result
before,after=parts(old),parts(current);assert before==after
profile_path=ROOT/'control_records/physics/tool-profile.json';profile=json.loads(profile_path.read_text());prior_profile=json.loads((WORK/'profile-at-handoff.json').read_text());general=json.loads(proof.read_text());launch_path=WORK/'biber-launch-v2-1.json';launch=json.loads(launch_path.read_text())
assert boundary_context(prior_profile)==boundary_context(profile)==general['boundary_context_sha256']
assert general['status']=='passed' and general['runner_sha256']==sha(old)
assert launch['status']=='passed' and launch['exit_code']==0 and launch['terminal_reaped_with_wait4'] is True and launch['source_runner_sha256']==sha(current)
assert '(allow network' not in launch['command'][2] and '(allow process-fork' not in launch['command'][2]
assert '(allow file-write-data (literal ' in launch['command'][2] and '(allow file-write* (subpath' not in launch['command'][2]
for tool in profile['tools']:verify_tool_pin(tool)
verify_biber_cache(profile['biber_cache'])
receipt={'schema_version':1,'status':'passed','owner':binding,'runner_sha256':sha(current),'boundary_context_sha256':boundary_context(profile),'prior_general_boundary':ref(proof),'prior_runner':ref(old),'current_runner':ref(current),'comparison_script':ref(Path(__file__).resolve()),'unchanged_paths':{name:hashlib.sha256(value.encode()).hexdigest() for name,value in before.items()},'comparison_method':'Parse both exact Python sources and compare ASTs including every Session initialization and run statement, fixed limits, RSS sensor, tool pins and recorder helper, excluding only exact if tool == biber branches. No statement of the actual Python denial/timeout launch path is omitted. Actual previous context matches current selected Python/sandbox pins, common runtime roots and limits.','new_biber_launch':ref(launch_path),'cache_metadata':ref(Path(profile['biber_cache']['path']).parent/'cache.json'),'limits':'The previous denial/timeout executions remain bound to the old runner. Current production admission combines exact unchanged-code/context inspection with the current Biber launch and unchanged current cache inventory. No old run is claimed to have executed current code; no production manuscript was built.'}
p=WORK/'combined-qualification-v2.json'
with p.open('x') as output:output.write(json.dumps(receipt,indent=2)+'\n')
profile.update(status='boundary_qualified',qualified_runner_sha256=sha(current),boundary_evidence=ref(p));profile_path.write_text(json.dumps(profile,indent=2)+'\n')
print(json.dumps({'receipt':ref(p),'dependencies_ready':profile['dependencies_ready'],'status':profile['status']}))
