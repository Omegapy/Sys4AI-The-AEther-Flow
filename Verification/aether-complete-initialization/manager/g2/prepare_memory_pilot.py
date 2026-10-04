from task_ops import *
source=Path('/Volumes/P-SSD/AngryOwl/Sys4AI/Verification/project-memory');target=ROOT/OUT/'pilot-work';target.mkdir(exist_ok=True)
changes=[]
for name in ('backend-fixture-run.py','backend-fault-run.py','backend-interruption-run.py','backend-pdf-run.py','backend-url-run.py'):
 original=(source/'pilot-work'/name).read_text();value=original
 if name=='backend-fixture-run.py':
  value=value.replace('DEPOT = Path(__file__).resolve().parents[3]',f'DEPOT = Path({str(ROOT)!r})').replace('"SKILLS-depo/memory/scripts"','".agents/skills/memory/scripts"').replace('"MEMORY-depo/profiles/basic-memory-v0.23.0.json"','"reference-assets/MEMORY-depo/profiles/basic-memory-v0.23.0.json"').replace('ACTOR = "/root/memory_backend"',f'ACTOR = {ACTOR!r}')
 (target/name).write_text(value);changes.append({'source':str(source/'pilot-work'/name),'source_sha256':hashlib.sha256(original.encode()).hexdigest(),'adapted':ref(OUT/'pilot-work'/name)})
(ROOT/OUT/'pilot-query-manifest.json').write_bytes((source/'pilot-query-manifest.json').read_bytes())
save(OUT/'memory-pilot-procedure-adaptation.json',{'source_procedures':changes,'scope':'Fresh child-local isolated actual vendor compatibility observations using child installed adapter/profile/runtime/model. Synthetic fixture source and grant bindings do not authorize or certify the active root. No depot installed environment or learned data copied.','matrix':ref(OUT/'pilot-query-manifest.json')})
