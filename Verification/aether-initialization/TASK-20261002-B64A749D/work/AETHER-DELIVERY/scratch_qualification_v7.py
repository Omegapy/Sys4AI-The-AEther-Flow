"""Exact changed-scratch qualification using the one real Biber integration."""
from pathlib import Path
import ast,hashlib,json
ROOT=Path.cwd();W=ROOT/'Verification/aether-initialization/TASK-20261002-B64A749D/work/AETHER-DELIVERY'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();ref=lambda p:{'path':str(p.relative_to(ROOT)),'sha256':sha(p)}
old=W/'run-confined-before-scratch-v7.py';new=ROOT/'tools/physics/run_confined.py'
assert sha(old)=='a10698287bb16b87bca7807661f6f61257a76da4652dcc966ebbdc2b9a36defb'
variables={'scratch','scratch_peak_bytes','scratch_peak_entries','scratch_reservation','scratch_cleanup'}
class NonBiberPath(ast.NodeTransformer):
 def visit_If(self,node):
  if ast.dump(node.test,include_attributes=False)==ast.dump(ast.parse("tool == 'biber'",mode='eval').body,include_attributes=False):return None
  return self.generic_visit(node)
 def visit_Assign(self,node):
  targets={t.id for t in node.targets if isinstance(t,ast.Name)}
  if targets and targets<=variables:
   assert isinstance(node.value,ast.Constant) and node.value.value in (None,0)
   return None
  return self.generic_visit(node)
 def visit_BinOp(self,node):
  node=self.generic_visit(node)
  if isinstance(node.right,ast.Name) and ((isinstance(node.op,ast.Sub) and node.right.id=='scratch_reservation') or (isinstance(node.op,ast.Add) and node.right.id=='scratch_peak_bytes')):return node.left
  return node
 def visit_Dict(self,node):
  pairs=[(k,v) for k,v in zip(node.keys,node.values) if not isinstance(k,ast.Constant) or k.value!='scratch']
  node.keys=[k for k,v in pairs];node.values=[v for k,v in pairs];return self.generic_visit(node)
def methods(path):
 tree=ast.parse(path.read_text());items={}
 for node in tree.body:
  if isinstance(node,ast.ClassDef) and node.name=='Session':
   for f in node.body:
    if isinstance(f,ast.FunctionDef):items['Session.'+f.name]=ast.dump(NonBiberPath().visit(f),include_attributes=False)
  elif isinstance(node,ast.FunctionDef) and node.name in ('rss_bytes','verify_tool_pin','boundary_context','recorder_launch','verify_biber_cache'):
   items[node.name]=ast.dump(node,include_attributes=False)
 return items
before,after=methods(old),methods(new);assert before==after,[k for k in before if before[k]!=after.get(k)]
profile_path=ROOT/'control_records/physics/tool-profile.json';profile=json.loads(profile_path.read_text());(W/'profile-before-scratch-v7.json').write_bytes(profile_path.read_bytes());previous=ROOT/profile['boundary_evidence']['path'];assert sha(previous)==profile['boundary_evidence']['sha256'] and profile['qualified_runner_sha256']==sha(old)
actual=W/'biber-real-input-v7.json';observed=json.loads(actual.read_text());run=observed['run'];assert run['status']=='passed' and run['exit_code']==0 and run['source_runner_sha256']==sha(new) and run['terminal_reaped_with_wait4'] is True and run['scratch']['cleanup']=='removed_after_terminal_reap';assert not Path(run['scratch']['path']).exists();assert '(allow network' not in run['command'][2] and '(allow process-fork' not in run['command'][2]
guard=W/'scratch-guard-check-v7.json';assert json.loads(guard.read_text())['passed']
proof={'schema_version':1,'status':'passed','runner_sha256':sha(new),'boundary_context_sha256':json.loads(previous.read_text())['boundary_context_sha256'],'predecessor_qualification':ref(previous),'predecessor_runner':ref(old),'actual_changed_boundary':ref(actual),'scratch_guard_check':ref(guard),'comparison_script':ref(Path(__file__).resolve()),'unchanged_non_biber_code':{k:hashlib.sha256(v.encode()).hexdigest() for k,v in before.items()},'comparison_scope':'Exact Session class projection for tool != biber: only Biber branches, scratch variables initialized to None/zero, their algebraically zero accounting terms and the new scratch diagnostic field are removed. All remaining statements match the previous runner AST; RSS, pinning, recorder and cache validators match exactly. Historical denial/timeout/recorder runs remain bound to prior code.','scratch_enforcement':run['scratch'],'runtime_context':'No selected binaries, trusted package/map/cache files, common runtime read roots, timeout/RSS or production limits changed. Only the dedicated current job-local Biber scratch write grant and its accounting/cleanup were added.','limits':'Aggregate scratch size and entry limits are sampled with stop/reap on observed excess; per-file RLIMIT_FSIZE is a kernel limit. This is not claimed to be a hard filesystem quota. No scientific document was compiled in this correction.'}
p=W/'scratch-qualification-v7.json'
with p.open('x') as f:f.write(json.dumps(proof,indent=2)+'\n')
profile.update(qualified_runner_sha256=sha(new),boundary_evidence=ref(p));profile_path.write_text(json.dumps(profile,indent=2)+'\n');print(json.dumps({'proof':ref(p),'runner':ref(new),'profile':ref(profile_path)}))
