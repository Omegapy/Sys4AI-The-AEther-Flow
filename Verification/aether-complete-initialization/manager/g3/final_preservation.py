"""Run only after implementation and its last required operation evidence are frozen."""
from task_ops import *
from datetime import datetime,timezone
baseline=json.loads((ROOT/'Verification/aether-complete-initialization/baseline.json').read_text());groups={};checked=0
for prefix,entries in baseline['protected_paths'].items():
 mismatches=[{'path':p,'expected':d,'actual':ref(p)['sha256'] if (ROOT/p).is_file() else None} for p,d in entries.items() if not (ROOT/p).is_file() or ref(p)['sha256']!=d]
 current_paths=sorted([p.relative_to(ROOT).as_posix() for p in (ROOT/prefix).rglob('*') if p.is_file()]) if (ROOT/prefix).is_dir() else [prefix]
 additions=sorted(set(current_paths)-set(entries));groups[prefix]={'checked':len(entries),'matches':not mismatches and not additions,'mismatches':mismatches,'added_paths':additions};checked+=len(entries)
assert all(r['matches'] for r in groups.values()),groups
old=Path('Tasks/Task-qualify-the-aether-flow-physics-research-workflow-2026-10-02--B64A749D');old_state=json.loads((ROOT/old/'task.json').read_text());artifacts=[]
for aid,a in old_state['orchestration']['artifacts'].items():
 p=old/a['path'];actual=ref(p);assert actual['sha256']==a['sha256'];artifacts.append({'artifact_id':aid,**actual})
plan=Path('Implementation_Plans/Plan_aether-flow-complete-sys4ai-initialization_2026-10-04_7B06B457/plan.json');p=json.loads((ROOT/plan).read_text());assert ref(plan)['sha256']==baseline['plan']['sha256'];assert len(p['requirements'])==33 and sum(len(r['acceptance_criteria']) for r in p['requirements'])==97
result={'schema_version':1,'observed_at':datetime.now(timezone.utc).isoformat(),'scope':'Final exact protection inspection after last required implementation operation and verification evidence. Scientific deliveries unchanged; retained all-page observations are historical and retain their original limits.','checked_files':checked,'all_match':True,'protected':groups,'prior_task':{'task_id':old_state['task_id'],'revision':old_state['revision'],'status':old_state['status'],'artifact_count':len(artifacts),'all_artifacts_match':True,'artifacts':artifacts},'plan':{'id':p['plan_id'],'revision':p['revision'],'status':p['status'],'requirements':33,'criteria':97,'phases':len(p['phases']),'tasks':len(p['tasks']),'source':ref(plan)}}
save('Verification/aether-complete-initialization/final-preservation.json',result);print('Final preserved',checked,'files and',len(artifacts),'prior registered artifacts')
