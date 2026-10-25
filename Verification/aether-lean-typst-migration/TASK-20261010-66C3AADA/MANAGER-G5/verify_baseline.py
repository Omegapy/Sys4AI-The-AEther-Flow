from team import *
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-BASE'
r=json.loads((w/'result.json').read_bytes());d=json.loads((w/'classified-differences.json').read_bytes());v=json.loads((w/'completed-checks/verification.json').read_bytes());f=json.loads((w/'final-stability.json').read_bytes())
assert r['unresolved']==[] and r['product_files_written']==[] and d['unexplained_difference_count']==0 and d['status']==f['status']=='pass'
assert len(v['family_checks'])==9 and len(v['pdf_copy_checks'])==18
assert all(all(x[k] for k in ('exact_source_and_delivery_hashes','entrypoint_and_dependencies_match','pdf_path_matches','current_delivery_matches')) for x in v['family_checks'])
assert all(x['matches_preserved_hash'] for x in v['pdf_copy_checks']) and v['preserved_inventory_reference_errors']==[]
assert v['bibliography']['entry_count']==16 and v['bibliography']['embedded_byte_identical'] and v['bibliography']['entry_keys_match'] and v['bibliography']['retained_copy_matches']
assert all(x['hash_matches'] and x['locators_match'] and x['citation_keys_match'] and not x['missing_citations'] and x['figure_directives_match'] for x in v['notation_checks'])
assert all(x['hash_matches'] for x in v['active_research_checks']) and v['problem_directories_match']
seen={}
def inspect(obj):
 if isinstance(obj,dict):
  if isinstance(obj.get('path'),str) and isinstance(obj.get('sha256'),str):
   path=obj['path'];actual=ref(path);assert actual['sha256']==obj['sha256'],path;seen[path]=actual
  else:
   for val in obj.values():inspect(val)
 elif isinstance(obj,list):
  for val in obj:inspect(val)
for data in (r,d,v['pdf_copy_checks'],f):inspect(data)
for x in f['checked_refs']:
 if x.get('remains_absent'):assert not (ROOT/x['path']).exists()
report={'status':'passed','result':ref(str((w/'result.json').relative_to(ROOT))),'summary':r['summary'],'exact_refs_reopened':len(seen),'scope':'Current-generation retained inventory validation; source/runtime recapture and broad tests not repeated.','inspection':['Reopened exact result, detailed comparison, all51 classifications and15 additions, final stability and four empty collaboration checkpoints.','Directly rehashed referenced current files, owner bases, retained preimages and all18 PDF pairs; checked9 family coverage,16 bibliography entries,11 notation sources and active problems.','All3 original criteria hold;12 original protected-at-capture plan files are explicitly authorized tracking successors, not falsely unchanged; original science/root authority/TeX/PDF/skill and historical receipts are preserved.'],'criteria':[{k:x[k] for k in ('criterion','evidence')} for x in r['criteria']],'limits':r['limits']}
ip=save('baseline-inspection.json',report)
event('assignment.observe',{'assignment_id':'G5-BASE','receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/baseline_revalidation','agent_status':'completed'}]}},'changes':r['changes']})
event('artifact.register',{'artifact_id':'G5-BASE-RESULT','assignment_id':'G5-BASE','source_path':str((w/'result.json').relative_to(ROOT))})
snap=collab('G5-POLICY-BASELINE','snapshot',{'operation_id':'baseline-final-verification','selected_ids':[]});save('baseline-snapshot-receipt.json',snap)
st=state()['orchestration']['subtasks']['BASELINE'];checks=r['checks']+[ref(ip),snap]
event('result.record',{'result_id':'G5-RESULT-BASE','assignment_id':'G5-BASE','acceptance_id':None,'baseline':st['digest'],'round':st['round'],'artifact_ids':['G5-BASE-RESULT'],'changes':r['changes'],'checks':checks,'limitations':r['limits']})
event('subtask.verify',{'subtask_id':'BASELINE','baseline':st['digest'],'round':st['round'],'result_id':'G5-RESULT-BASE','acceptance_id':None,'artifacts':['G5-BASE-RESULT'],'criteria':report['criteria'],'inspection':[ref(ip),snap]})
print(json.dumps({'manager_inspection':ref(ip),'reopened_refs':len(seen),'revision':state()['revision']}))
