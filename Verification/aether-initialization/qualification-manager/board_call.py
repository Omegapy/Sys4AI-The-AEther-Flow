from event_call import *
def board(operation,payload=None,*,save,policy_id="DELIVERY-POLICY"):
    task=json.loads(T.read_text()); ar=task['orchestration']['artifacts'][policy_id]
    cmd=[PYTHON,str(ROOT/'.agents/skills/collaborate/scripts/collaborate.py'),'--project-root',str(ROOT),'--task-path',str(T.relative_to(ROOT)),'--assignment',MANAGER,'--actor',ACTOR,'--execution',EXECUTION,'--generation','1','--policy-path',str(T.parent.relative_to(ROOT)/ar['path']),'--policy-sha256',ar['sha256'],operation]
    if payload is not None:
        path=E/(save+'-payload.json');path.write_text(json.dumps(payload,indent=2)+'\n');cmd+=['--payload-file',str(path.relative_to(ROOT))]
    run=subprocess.run(cmd,text=True,capture_output=True);(E/(save+'.json')).write_text(run.stdout)
    value=json.loads(run.stdout);print(json.dumps(value))
    if run.returncode:raise RuntimeError(run.stdout+run.stderr)
    return value
if __name__=='__main__':
    board('delivery',{'operation_id':'observed-delivery-v1','mid':'AETHER-DELIVERY.delivery-interface-v1','state':'notified','recipient':MANAGER,'evidence':'Observed the exact immutable notice ID and source hash eca354f14788fb8f340aa799944d5cb2986fbbabd5d6ce79aa515dad67d452f1 in the actual native worker mailbox handoff.','native_receipt':None,'receipt_version':2},save='delivery-notified')
    board('acknowledge',{'operation_id':'read-delivery-v1','mid':'AETHER-DELIVERY.delivery-interface-v1','state':'acknowledged','evidence':'Read the exact notice through the scoped helper and directly inspected its linked result, checks, implementation and current boundary proof.','native_receipt':None},save='delivery-acknowledged')
    board('snapshot',{'operation_id':'delivery-handoff-snapshot','selected_ids':['AETHER-DELIVERY.delivery-interface-v1']},save='delivery-snapshot')
