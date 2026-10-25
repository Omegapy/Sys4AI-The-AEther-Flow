"""Actual standards and fresh subprocess through finite publisher, isolated fixture only."""
from pathlib import Path
import json,time,hashlib
from test_publisher import PublisherTests
import test_snapshot_recovery as h
class Actual(PublisherTests):backend_real=True
case=Actual();start=time.monotonic();case.setUp()
try:
 result=case.run_apply()
 assert result['status']=='complete' and result['verification']['semantic_status']=='conformant'
 assert result['verification']['owner_dispatches']==0 and result['verification']['guard_budget_seconds']==5
 assert case.ref(case.p.TASK)==case.m['task']
 again=case.run_apply();assert again==result
 out={'status':'passed','fixture_only':True,'scope':'Actual selected standards backend, real installed owner authority checks on a synthetic stopped Task, actual fresh isolated subprocess and unchanged5-second guard; synthetic native/user approval records confer no production authority. No native proof/PDF or production publication.','publisher':{'path':str((h.STAGE/'publish_recovery.py').relative_to(h.ROOT)),'sha256':hashlib.sha256((h.STAGE/'publish_recovery.py').read_bytes()).hexdigest()},'validator':{'path':str((h.STAGE/'validate_installation.py').relative_to(h.ROOT)),'sha256':hashlib.sha256((h.STAGE/'validate_installation.py').read_bytes()).hexdigest()},'elapsed_seconds':time.monotonic()-start,'actual_receipt':result,'task_unchanged':True,'idempotent_receipt':True}
 p=h.STAGE/'publisher-standards02.json';p.open('x').write(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':'passed','result_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'elapsed_seconds':out['elapsed_seconds'],'fresh':result['verification']}))
finally:case.doCleanups()
