"""Bind final staged publisher evidence and capture read-only production inspection."""
from pathlib import Path
import json,hashlib,subprocess,sys
B=Path(__file__).resolve().parent;R=B.parents[4]
def ref(p):return {'path':p.relative_to(R).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
def save(path,data):
 with path.open('x') as f:json.dump(data,f,sort_keys=True,indent=2);f.write('\n')
 return ref(path)
actual=json.loads((B/'publisher-standards02.json').read_bytes());assert actual['status']=='passed' and actual['publisher']==ref(B/'publish_recovery.py') and actual['validator']==ref(B/'validate_installation.py')
report=save(B/'publisher-verification02.json',{'schema_version':1,'status':'passed_staged_scope','publisher':ref(B/'publish_recovery.py'),'validator':ref(B/'validate_installation.py'),
 'unit_cases':{'tests':10,'passed':10,'seconds':34.435,'source':ref(B/'test_publisher.py'),'fixture_support':ref(B/'test_snapshot_recovery.py'),'log':ref(B/'publisher-tests03.log'),'scope':'Actual installed authority provider and per-file publication/lock handling in isolated synthetic stopped-Task fixtures. Backend/fresh-process success mocked only in these mechanical cases. Seven interruption boundaries, exact intent/idempotency, path/alias/drift/expiry/approval binding, late adapter drift, selected contract path substitution and actual bounded failure/timeout diagnostic capture tested.'},
 'actual_standards_publisher':{'driver':ref(B/'check_publisher_standards.py'),'result':ref(B/'publisher-standards02.json'),'log':ref(B/'publisher-standards02.log'),'elapsed_seconds':actual['elapsed_seconds'],'scope':'Actual selected standards validation and real fresh -I subprocess with unmodified 5-second guard; isolated synthetic owner, native receipts and user approval are fixtures only. Current production installation/resume timing remains unverified.'},
 'preserved_first_checkpoint':{'publisher':ref(B/'publisher-checkpoint01.py'),'validator':ref(B/'validator-checkpoint01.py'),'manifest':ref(B/'installation-manifest-checkpoint01.json'),'test_source':ref(B/'test_publisher-checkpoint01.py'),'log':ref(B/'publisher-tests01.log'),'scope':'Seven initial mechanical cases passed, before two independent review findings were corrected; superseded by final source and expanded ten-case run.'},
 'final_source_delta':ref(B/'publisher-checkpoint03.diff'),'core_engine_verification':ref(B/'verification.json'),
 'limitations':['No live installation or Task/Plan mutation. No compiler/PDF invocation. No synthetic native receipt is production authority.','Actual post-install production guard duration and canonical resume require explicit new user exception approval, exact independent final review, fresh native/time grant and successful coherent publication.']})
m=json.loads((B/'installation-manifest.json').read_bytes());refs={r['path']:r for r in m['closure']}
def visit(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'}:refs[v['path']]=v
  else:
   for x in v.values():visit(x)
 elif isinstance(v,list):
  for x in v:visit(x)
visit(report);visit(json.loads((B/'publisher-verification02.json').read_bytes()));m['closure']=list(refs.values())
# Only staged verification closure changes; executable and installed targets remain fixed.
(B/'installation-manifest.json').write_text(json.dumps(m,sort_keys=True,indent=2)+'\n')
run=subprocess.run([sys.executable,'-B',str(B/'publish_recovery.py'),'inspect'],capture_output=True,text=True)
inspection=save(B/'production-inspect-final02.json',{'argv':run.args,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr,'manifest':ref(B/'installation-manifest.json'),'publisher':ref(B/'publish_recovery.py')})
assert run.returncode==0 and not run.stderr and json.loads(run.stdout)['mutated'] is False
print(json.dumps({'manifest':ref(B/'installation-manifest.json'),'publisher_verification':report,'inspection':inspection,'publisher':ref(B/'publish_recovery.py'),'validator':ref(B/'validate_installation.py'),'closure_entries':len(refs)}))
