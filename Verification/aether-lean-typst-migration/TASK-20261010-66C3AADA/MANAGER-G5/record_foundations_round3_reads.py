"""Two serial current required-read commitments; no substantive release."""
from team import *
import time
assert state()['revision']==1377
expected={
 'A':('96bbc91a4e28d561c3451a5aa8ccedab82bee5aba65a5538e6ad89f049e446ce','c676f44ecaacb6df9bd8ff65ef0f13e75441bfb554de7c2a674bed5efe617d9b','bd8faa'),
 'B':('e0c0b0c8ab2a8ddeaad838868366839cec35d395ee851f2473c030a7e5f9daca','f0d9d696445622349646e5ab4d5d74e9aeecc9a93b488882fbee5140b85d7688','09ccc2')}
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
for slot,(inspection_sha,ack_sha,chunk) in expected.items():
 s=state();a=s['orchestration']['assignments']['G5-FOUNDATIONS-'+slot]
 assert a['state']=='active' and a['round']==3
 ir=ref(BASE/('foundations-'+slot+'-round3-read-inspection.json'));assert ir['sha256']==inspection_sha
 i=json.loads((ROOT/ir['path']).read_bytes());assert i['status']=='passed_required_read_gate_only' and i['task_revision']==1377
 assert i['acknowledgement']['sha256']==ack_sha and ref(i['acknowledgement']['path'])==i['acknowledgement']
 ack=json.loads((ROOT/i['acknowledgement']['path']).read_bytes())
 assert ack['role']==a['role'] and ack['baseline']['sha256']==a['baseline']
 assert (ack['exact_context'] if slot=='A' else ack['current_own_assignment']['context'])==a['context']
 assert i['contract'] in a['context'] and ref(i['contract']['path'])==i['contract']
 evidence='Actual same-originating solver acknowledgement '+i['acknowledgement']['path']+' SHA256 '+ack_sha+' and actual writer '+chunk+' exit0 inspected. Manager current read inspection '+ir['path']+' SHA256 '+ir['sha256']+' passed all11required paths,9own context refs and155common selected inputs with honest fresh/retained/bounded/before-use coverage. Private partial/source/diagnostic/export/page bodies remain sealed to manager; opaque exact hashes are not semantic reading or a proof pass. Original63selected/41home-owner/21open-owner scope/all3criteria retained. Fresh current public producer/collaboration admission and NEW release remain required.'
 spec=keep('foundations-'+slot+'-round3-reads-spec.json',{'label':'foundations-'+slot+'-round3-reads','kind':'assignment.reads','data':{'assignment_id':a['assignment_id'],'role_reads':{'agents_sha256':a['role']['agents_sha256'],'role_sha256':a['role']['role_sha256'],'evidence':evidence}},'summary':'Record genuine current read acknowledgement for original Foundations '+slot+' under identical full round3 common inputs.','evidence':[evidence],'current_summary':'Original015 complete scientific/native work awaits actual current admission/checkpoint/NEW release; all33requirements/34units/ninepapers retained.','next_step':'Observe both actual read commitment terminals, then same actors obtain current public producer admission and participant checkpoints; do not start proof/native work before NEW release.'})
 start=time.monotonic();r=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),spec['path']],capture_output=True,text=True)
 out=keep('foundations-'+slot+'-round3-reads-wrapper.json',{'argv':r.args,'returncode':r.returncode,'seconds':time.monotonic()-start,'stdout':r.stdout,'stderr':r.stderr})
 print(r.stdout,r.stderr,flush=True);assert r.returncode==0,out
 assert state()['revision']==s['revision']+1
assert state()['revision']==1379
print(json.dumps({'task_revision':1379,'read_commitments':['G5-FOUNDATIONS-A','G5-FOUNDATIONS-B'],'substantive_releases':0}),flush=True)
