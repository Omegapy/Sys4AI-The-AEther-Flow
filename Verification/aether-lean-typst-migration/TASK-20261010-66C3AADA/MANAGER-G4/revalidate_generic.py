"""Prepare fresh retained revalidation through the installed Task owner only."""
from prepare import *

def prepare_revalidation(sid, aid, instructions, extra=(), extra_reads=()):
 old=copy.deepcopy(state()['orchestration']['subtasks'][sid]['baseline'])
 pp=policy(sid,{aid:'worker'})
 # Retain every original criterion and all old immutable selected inputs inside
 # one exact packet; direct live delivered changes remain in result/verification.
 inputs=[r for r in old['inputs'] if 'POLICY-' not in r['path']]
 current=state()['orchestration'];prior=[r for r in current['results'].values() if current['assignments'][r['assignment_id']]['subtask_id']==sid]
 sources=[]
 for result in prior:
  for ident in result['artifact_ids']:
   sources.append(artifact_ref(ident))
 packet=save('inputs-'+aid+'.json',{'original_baseline':old,'retained_results':sources,'extra_current_inputs':list(extra),'instructions':instructions,'meaning':'Retained previous evidence is historical input; revalidate current actual files under this new admitted producer. Do not recapture inventory, reprovision tools, or rewrite correct files just for new provenance. Full original criteria retain their exact meaning.'})
 bl=copy.deepcopy(old);bl['objective']='Revalidate retained '+sid+' against current files and generation4 ownership.'
 bl['inputs']=[pp,ref(packet)];bl['rationale']='One accountable worker checks unchanged retained implementation and current owner compatibility.'
 bl['deliverable']='Current exact file/check evidence for all retained criteria.';bl['authority']='Approved migration; revalidation only within exact evidence grant.';bl['stop']='All retained criteria verified or exact defect reported.'
 bl['writes']=['Verification/aether-lean-typst-migration/'+TASK+'/work/'+aid]
 raw_reads=list(dict.fromkeys(old['reads']+list(extra_reads)))
 bl['reads']=[p for p in raw_reads if not any(p!=q and p.startswith(q.rstrip('/')+'/') for q in raw_reads)]
 event('subtask.revise',{'subtask_id':sid,'baseline':bl,'reason':'Generation4 current producer and refreshed upstream verification; preserve full original criteria and retained outputs.'})
 reserve(sid,aid,'WORKER','project-sub-agent','Bounded exact retained-code/owner verification.',instructions=instructions+' Report role/SOUL/contract read hashes first and wait for recording. Complete four collaboration checkpoints. Write result.json with concise evidence for each original criterion, direct current live changes and check refs, read hashes and limitations. No product mutations; report any necessary fix to manager first. No nested agents.',available_slots=2)
