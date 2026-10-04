from task_ops import *
commands={
'roles':[PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root',str(ROOT),'validate','--format','json'],
'plans':[PYTHON,'.agents/skills/to-implementation-plan/scripts/plan_state.py','--project-root',str(ROOT),'validate'],
'trds':[PYTHON,'.agents/skills/to-trd/scripts/trd.py','--project-root',str(ROOT),'validate'],
'family':[PYTHON,'tools/physics/validate_research.py','--family','Research/manuscript-family.json'],
'research':[PYTHON,'tools/physics/validate_research.py','Research/Problems/source-boundary-audit/research-manifest.json']}
import concurrent.futures

def run(item):
 name,cmd=item;p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True);v={'command':cmd,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr};save(OUT/('final-validator-'+name+'.json'),v);return name,p.returncode
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:r=dict(pool.map(run,commands.items()))
save(OUT/'final-retained-validators-summary.json',{'status':'passed' if not any(r.values()) else 'failed','exit_codes':r,'evidence':[ref(OUT/('final-validator-'+n+'.json')) for n in r],'scope':'Read-only roles, plan/TRD catalogs and preserved family/research current source/output/dependency integrity. No lifecycle changes or new visual/scientific claim.'});print(r)
