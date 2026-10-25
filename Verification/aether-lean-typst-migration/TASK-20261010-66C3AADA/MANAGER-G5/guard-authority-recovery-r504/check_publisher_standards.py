"""Actual backend and fresh validator in a disposable publisher fixture."""
import test_native_recovery as f
import json,hashlib,shutil,subprocess,sys,time,os
case=f.PublisherTests();case.setUp();start=time.monotonic()
try:
    case.fake_backend.stop();case.fake_fresh.stop()
    origin=f.h.gs.standards_environment()
    shutil.copytree(origin,case.root/'.venv-ontology-standards',symlinks=True,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    result=case.run_apply()
    if result['status']!='complete':raise RuntimeError('fixture_publish_incomplete')
    again=case.run_apply()
    if result!=again:raise RuntimeError('fixture_receipt_replay_changed')
    validator=case.stage/'validate_installation.py'
    cmd=[sys.executable,'-B','-O',str(validator),str(case.root),case.mpath]
    good=subprocess.run(cmd,stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=60)
    if good.returncode!=0:raise RuntimeError(good.stdout+good.stderr)
    p=case.root/case.p.TASK;p.write_bytes(p.read_bytes()+b'\n')
    bad=subprocess.run(cmd,stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=60)
    if bad.returncode==0 or 'guard_stale' not in bad.stderr:raise RuntimeError('optimized_validator_did_not_reject_stale_task')
    out={'status':'passed','fixture_only':True,'authority':'Synthetic fixture native/time/review records; no actual native manager authorization claimed.','backend':'actual-selected-standards','engine_sha256':case.m['changes'][0]['content']['sha256'],'publisher_sha256':case.m['publisher']['sha256'],'validator_sha256':case.m['validator']['sha256'],'actual_fresh_process':True,'receipt_idempotent':True,'optimized_valid':{'exit_code':good.returncode,'observation':json.loads(good.stdout)},'optimized_stale_task':{'exit_code':bad.returncode,'error_code':'guard_stale'},'receipt':result,'elapsed_seconds':time.monotonic()-start,'native_proof_or_PDF_calls':0}
    (f.h.STAGE/'evidence/publisher-standards-results01.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'status':'passed','elapsed_seconds':out['elapsed_seconds'],'fresh_process':True,'optimized_stale_rejected':True}))
finally:case.doCleanups()
