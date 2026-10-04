from closeout_owner import *
import copy,stat,datetime
s=call(['show',PLAN]);p=s['data']['canonical'];assert p['revision']==101 and p['status']=='in_progress'
assert sum(t['status']=='completed' for t in p['tasks'])==12
assert sum(q['status']=='satisfied' for q in p['requirements'])==53
original=json.loads((E/'approved-plan-revision3.json').read_text());proj=json.loads((E/'approved-plan-scope-projection.json').read_text())
def projection(plan):
 answer={}
 for k,template in proj.items():
  if k in ('requirements','tasks','phases'):
   answer[k]=[{field:item[field] for field in template[i]} for i,item in enumerate(plan[k])]
  else:answer[k]=plan[k]
 return answer
assert projection(p)==proj
for key in ['constraints','guidance','preserved_paths']:
 assert p['project'][key]==original['project'][key]
base=json.loads((ROOT/'Verification/aether-initialization/setup/protected-files.json').read_text())['files']
observed={}; differences=[]
for name,prior in base.items():
 f=TARGET/name;assert not f.is_symlink(),name; st=f.stat();assert stat.S_ISREG(st.st_mode),name
 now={'sha256':sha(f),'size':st.st_size,'mode':oct(stat.S_IMODE(st.st_mode))};observed[name]=now
 if now!=prior:differences.append({'path':name,'original':prior,'current':now})
plan_dir=Path(OP['initial_live_target']['path']).parent.relative_to(Path('Projects/Sys4AI-The-AEther-Flow'))
for d in differences:
 name=d['path'];assert name=='README.md' or name.startswith(str(plan_dir)+'/') or name=='Implementation_Plans/INDEX.md' or (name.startswith('aether-flow-ontology/') and name.endswith('.pdf')),name
# Inspect every protected path, preserving exact plan locator and baseline membership.
protected=[]
for pat in p['project']['preserved_paths']:
 if pat=='aether-flow-ontology/**/*.tex': names=[n for n in base if n.startswith('aether-flow-ontology/') and n.endswith('.tex')];current=[str(x.relative_to(TARGET)) for x in (TARGET/'aether-flow-ontology').rglob('*.tex')]
 elif pat=='aether-flow-ontology/**/README.md':names=[n for n in base if n.startswith('aether-flow-ontology/') and n.endswith('/README.md')];current=[str(x.relative_to(TARGET)) for x in (TARGET/'aether-flow-ontology').rglob('README.md')]
 elif pat.endswith('/'):
  names=[n for n in base if n.startswith(pat)];current=[str(x.relative_to(TARGET)) for x in (TARGET/pat).rglob('*') if x.is_file()]
 else:names=[pat];current=[pat] if (TARGET/pat).is_file() else []
 assert set(names)==set(current),(pat,'membership changed')
 assert all(observed[n]==base[n] for n in names),(pat,'bytes/mode changed')
 rows=[{'path':n,**observed[n]} for n in sorted(names)]
 digest=hashlib.sha256(json.dumps(rows,sort_keys=True,separators=(',',':')).encode()).hexdigest()
 protected.append({'locator':pat,'files':len(rows),'membership_unchanged':True,'bytes_sizes_modes_unchanged':True,'manifest_sha256':digest,'manifest':rows})
# Reuse prior admitted source/PDF observations and compare their exact current bytes.
hist=json.loads((E/'final-preservation-v5.json').read_text())
for row in hist['changed_originals']:assert observed[row['path']]==row['after'],row['path']
bib=TARGET/'aether-flow-ontology/aether_flow_manuscript-sets/TeX/shared/references.bib';assert sha(bib)=='7ec27f2077e97eb1cf2648e3714dbe459db956443debbf6c2ad98f027aeb8962'
child=TARGET/'Tasks/Task-qualify-the-aether-flow-physics-research-workflow-2026-10-02--B64A749D/task.json';assert sha(child)=='888c5d1f36b4eea51471d7b9df0c6fabdde1e85875577a10f1c7a0967f75c122'
for dest,source in OP['report_sources'].items():assert sha(ROOT/dest)==source['sha256']
assert sha(E/'approved-plan-revision3.json')==OP['approved_plan']['sha256']
cutoff=max(x['timestamp'] for collection in (p['tasks'],p['requirements']) for item in collection for x in item['evidence'])
now=datetime.datetime.now(datetime.timezone.utc).isoformat().replace('+00:00','Z');assert datetime.datetime.fromisoformat(now.replace('Z','+00:00'))>datetime.datetime.fromisoformat(cutoff.replace('Z','+00:00'))
record={'observed_at':now,'after_evidence_cutoff':cutoff,'plan_preinspection':s['plan'],'original_files_compared':len(base),'unchanged_originals_at_inspection':len(base)-len(differences),'authorized_original_differences':differences,'protected_paths':protected,'bibliography':ref(bib),'child_completed309':ref(child),'approved_plan_snapshot':ref(E/'approved-plan-revision3.json'),'approved_projection_preserved':True,'constraints_guidance_preserved_paths_preserved':True,'source_collection_checks':'Earlier exact scoped comparisons reused; no source-collection or reference-project sweep.','inspection_scope':'One bounded comparison of the178 original target files, exact eight protected locators and authorized README/PDF/bibliography/managed-plan exceptions; no scientific test, build or browser operation.','managed_plan_exception':'Only owner-authored status/evidence/inspection/history and deterministic projections/index differ; exact original plan3 and semantic projection retained.'}
dump(OUT/'final-protected-path-inspection.json',record)
project=copy.deepcopy(p['project']);facts=[]
for row in protected:
 facts.append({'evidence_locator':row['locator'],'fact':f"Preserved {row['files']} original regular files at this exact protected locator: unchanged bytes, sizes, modes and membership; observed manifest SHA256 {row['manifest_sha256']}. Full bounded comparison is retained in Verification/aether-initialization/final-publication/final-protected-path-inspection.json.",'observed_at':now})
facts.append({'evidence_locator':'Verification/aether-initialization/final-publication/final-protected-path-inspection.json','fact':'The bounded final target comparison preserves original scientific source, TRD, licenses and Git state. Authorized differences retain operational README, nine admitted canonical PDFs and managed-plan administrative bookkeeping; the restored16-entry bibliography matches its exact authoritative digest. Approved plan3 and semantic scope remain preserved, child309 stays completed and byte-identical. The two reviewed final reports remain exact. Historical browser and auxiliary-summary limits remain explicitly retained.','observed_at':now})
project['baseline_facts']+=facts;project['inspected_at']=now
mutate('final-inspection',['update',PLAN],{'patch':{'project':project},'summary':'Append final protected-path observations strictly after all current implementation evidence; preserve approved scope and initial facts.','authority_basis':AUTH,'material_change':False})
post=call(['show',PLAN]);assert projection(post['data']['canonical'])==proj
print(json.dumps({'final':post['plan'],'protected':len(protected),'original_unchanged':len(base)-len(differences),'original_changed':len(differences),'inspection':ref(OUT/'final-protected-path-inspection.json')},indent=2))
