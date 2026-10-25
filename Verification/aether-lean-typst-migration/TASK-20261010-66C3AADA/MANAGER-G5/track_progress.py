"""Record observed plan progress through the installed owner only."""
from operate import *
PLAN='PLAN-20261010-626FC890'
CMD=[PYTHON,str(ROOT/'.agents/skills/to-implementation-plan/scripts/plan_state.py'),'--project-root',str(ROOT)]
AUTH='Explicit user implementation and continuation of PLAN-20261010-626FC890; exact MANAGER-G5 delegation authorizes plan-helper tracking of observed current evidence, with immutable approved requirements retained.'
def call(args,payload=None):
 r=subprocess.run(CMD+args,input=json.dumps(payload) if payload is not None else None,capture_output=True,text=True);d=json.loads(r.stdout)
 if r.returncode or d['status']!='ok':raise RuntimeError(r.stdout+r.stderr)
 return d
def progress(command,target,payload):
 show=call(['show',PLAN]);p=show['plan'];rev=p['revision']
 save('plan-before-'+str(rev)+'-'+command+'.json',show)
 payload={**payload,'authority_basis':AUTH}
 d=call([command,PLAN,target,'--expect-revision',str(rev),'--expect-sha256',p['sha256'],'--input','-'],payload)
 save('plan-receipt-'+str(rev+1)+'-'+command+'.json',d)
 after=call(['show',PLAN]);save('plan-after-'+str(rev+1)+'.json',after)
 checked=call(['validate',PLAN]);save('plan-validation-'+str(rev+1)+'.json',checked)
 print(json.dumps({'command':command,'target':target,'revision':after['plan']['revision'],'plan_status':after['plan']['plan_status'],'validation':after['plan']['validation_status']}))
if __name__=='__main__':
 initial=call(['show',PLAN])['data']['canonical'];t=next(x for x in initial['tasks'] if x['task_id']=='TASK-001');assert t['status']=='planned'
 progress('update-task','TASK-001',{'patch':{'status':'in_progress'},'summary':'Record the already-authorized baseline inventory work now verified by current generation5 producer.'})
 outcomes=[
  'Current admitted G5-BASE reconciled the original inventory: all9 document identities and destinations,16 bibliography entries,11 notation sources,7 active problem files and classified TeX/build/instruction inventory remain accounted for. It reopened720 transitive inventory references; manager independently checked150 selected references.',
  'All18 original and accepted PDF pairs retain exact hashes. Of6540 protected-at-capture files,6528 remain unchanged and12 are explicitly authorized managed-plan projections with retained original copies; approved TRD and pending Curator event are preserved. Later51 changed,15 added and4 removed generated paths have exact approved successor/predecessor dispositions; no unexplained difference.',
  'No source claim or prior receipt was rewritten by current inventory revalidation. Its sole evidence namespace is exactly admitted to G5-BASE under generation5. Native completion, immutable result, direct manager inspection and all3 canonical BASELINE criteria were committed through282.'
 ]
 for i,(criterion,step,outcome) in enumerate(zip(t['acceptance_criteria'],t['verification_steps'],outcomes)):
  progress('record-evidence','TASK-001',{'evidence_type':'inspection','result_status':'passed','description':'Criterion: '+criterion+' Planned verification step: '+step,'locator_or_command':'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/baseline-inspection.json; Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/G5-BASE-RESULT.json','observed_result':outcome,'verification_level':'static_checks_passed','observation_source':'agent','summary':'Record exact baseline criterion '+str(i+1)+' and its classified verification observation.'})
 progress('update-task','TASK-001',{'patch':{'status':'completed'},'summary':'Baseline inventory and preservation criteria are supported by current admitted worker and direct manager checks.'})
