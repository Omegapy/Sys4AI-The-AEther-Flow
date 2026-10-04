from task_ops import *
import platform,urllib.request,datetime
profile_path='reference-assets/MEMORY-depo/profiles/basic-memory-v0.23.0.json';profile=json.loads((ROOT/profile_path).read_text());assert platform.system()=='Darwin' and platform.machine()=='arm64' and sys.version_info[:2]==(3,12)
env=ROOT/'.venv-memory-pilot';assert not env.is_symlink()
commands=[]
if not env.exists():commands.append([sys.executable,'-m','venv',str(env)])
build=OUT/'memory-build-requirements.txt';(ROOT/build).write_text('\n'.join(f"{p['name']} @ {p['url']} --hash=sha256:{p['sha256']}" for p in profile['build_dependencies'])+'\n')
commands.extend([[str(env/'bin/python'),'-I','-m','pip','install','--disable-pip-version-check','--require-hashes','--no-deps','-r',str(ROOT/build)],[str(env/'bin/python'),'-I','-m','pip','install','--disable-pip-version-check','--no-build-isolation','--require-hashes','-r',str(ROOT/'.agents/skills/memory/requirements-backend-pilot.txt')],[str(env/'bin/python'),'-I','-m','pip','check']])
results=[]
for i,cmd in enumerate(commands):
 cp=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True);(ROOT/OUT/f'memory-provision-{i}.log').write_text(cp.stdout+cp.stderr);results.append({'argv':cmd,'returncode':cp.returncode,'log':ref(OUT/f'memory-provision-{i}.log')});print('step',i,'exit',cp.returncode,flush=True)
 if cp.returncode:save(OUT/'memory-provision-failure.json',results);raise SystemExit(cp.returncode)
model=profile['model'];target=ROOT/'.sys4ai/memory/model-cache'/model['revision'];target.mkdir(parents=True,exist_ok=True);observed=[]
for item in model['files']:
 p=target/item['path'];assert p.name==item['path'] and not p.is_symlink()
 if p.exists():raw=p.read_bytes()
 else:
  with urllib.request.urlopen(item['url'],timeout=90) as stream:raw=stream.read(item['bytes']+1)
  assert len(raw)==item['bytes'] and hashlib.sha256(raw).hexdigest()==item['sha256'],item['path']
  with p.open('xb') as f:f.write(raw)
 assert len(raw)==item['bytes'] and hashlib.sha256(raw).hexdigest()==item['sha256'];observed.append({'path':str(p.relative_to(ROOT)),'sha256':item['sha256'],'bytes':len(raw)});print('model',item['path'],'verified',flush=True)
cp=subprocess.run([str(env/'bin/python'),'-I','-c','import importlib.metadata as m,json; print(json.dumps({d.metadata["Name"].lower(): d.version for d in m.distributions()}))'],capture_output=True,text=True,check=True);versions=json.loads(cp.stdout);mismatches=[p['name'] for p in profile['dependency_lock'] if versions.get(p['name'].lower().replace('_','-'),versions.get(p['name'].lower()))!=p['version']];assert not mismatches,mismatches
save(OUT/'memory-provision.json',{'status':'provisioned-not-qualified','profile':ref(profile_path),'lock':ref('.agents/skills/memory/requirements-backend-pilot.txt'),'commands':results,'versions':versions,'model':observed,'observed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'authority':'Current generation2 manager scope; explicitly selected pinned runtime/model only. No vendor service or persistent enablement.'})
print('complete: provisioned; qualification still required',flush=True)
