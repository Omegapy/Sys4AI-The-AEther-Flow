"""Bounded one-purpose preparation of the approved installed packed Biber cache."""
from pathlib import Path
import hashlib,json,os,resource,signal,subprocess,sys,time
ROOT=Path.cwd();WORK=ROOT/'Verification/aether-initialization/TASK-20261002-B64A749D/work/AETHER-DELIVERY'
sys.path.insert(0,str(ROOT/'tools/physics'))
from source_records import admitted_scope,local_path
from run_confined import rss_bytes
BINDING={'task_path':'Tasks/Task-qualify-the-aether-flow-physics-research-workflow-2026-10-02--B64A749D/task.json','assignment':'AETHER-DELIVERY','actor':'/root/aether_manager_g2/qualification/delivery','execution':'EXEC-AETHER-QUALIFICATION-20261002','generation':1}
admitted_scope(BINDING)
exe=Path('/Users/alex.omegapy/texlive/2026/bin/universal-darwin/biber');sha=hashlib.sha256(exe.read_bytes()).hexdigest()
cache=local_path(ROOT/'control_records/physics/biber-cache'/sha/'par');cache.mkdir(parents=True,exist_ok=True)
exe=local_path(cache.parent/'binary/biber',regular=True)
number=sys.argv[1];out=local_path(WORK/('cache-prepare-v2-'+number+'.stdout'));err=local_path(WORK/('cache-prepare-v2-'+number+'.stderr'))
policy='(version 1)(deny default)(allow sysctl-read)(allow file-read-metadata)'
policy+='(allow process-exec (literal '+json.dumps(str(exe))+'))'
for p in [Path('/System/Library'),Path('/usr/lib'),Path('/Users/alex.omegapy/texlive/2026')]:policy+='(allow file-read* (subpath '+json.dumps(str(p))+'))'
policy+='(allow file-read* file-write* (subpath '+json.dumps(str(cache))+'))'
for p in [exe,Path('/'),Path('/dev/random'),Path('/dev/urandom'),Path('/dev/null'),WORK,out,err]:policy+='(allow file-read* (literal '+json.dumps(str(p))+'))'
for p in [out,err,Path('/dev/null')]:policy+='(allow file-write-data (literal '+json.dumps(str(p))+'))'
if len(sys.argv)>2:
 extra=local_path(cache/sys.argv[2],regular=True)
 policy+='(allow process-exec (literal '+json.dumps(str(extra))+'))'
else:extra=None
env={'PATH':'/usr/bin:/bin','LANG':'en_US.UTF-8','HOME':str(cache),'PAR_GLOBAL_TEMP':str(cache),'PAR_TEMP':str(cache),'TMPDIR':str(cache)}
command=['/usr/bin/sandbox-exec','-p',policy,str(exe),'--cache']
def bounds():
 resource.setrlimit(resource.RLIMIT_FSIZE,(192<<20,192<<20));resource.setrlimit(resource.RLIMIT_CORE,(0,0))
start=time.monotonic();peak=0;maximum=256<<20;reason=None
with out.open('xb') as stdout,err.open('xb') as stderr:
 proc=subprocess.Popen(command,cwd=WORK,env=env,stdin=subprocess.DEVNULL,stdout=stdout,stderr=stderr,start_new_session=True,preexec_fn=bounds)
 while proc.poll() is None:
  rss=rss_bytes(proc.pid);peak=max(peak,rss or 0)
  files=[p for p in cache.rglob('*') if p.is_file()];size=sum(p.stat().st_size for p in files)
  if time.monotonic()-start>30 or peak>2<<30 or size>maximum or out.stat().st_size+err.stat().st_size>131072:
   reason='time_memory_cache_or_diagnostic_limit';os.killpg(proc.pid,signal.SIGKILL);break
  time.sleep(.01)
 code=proc.wait(timeout=5)
files=[p for p in cache.rglob('*') if p.is_file()];size=sum(p.stat().st_size for p in files)
receipt={'command':command,'environment':env,'binding':BINDING,'biber_sha256':sha,'cache':str(cache.relative_to(ROOT)),'extra_executable':str(extra) if extra else None,'exit_code':code,'stop_reason':reason,'terminal_reaped':True,'peak_rss_bytes':peak,'seconds':time.monotonic()-start,'cache_files':len(files),'cache_bytes':size,'stdout':out.read_text(errors='replace'),'stderr':err.read_text(errors='replace'),'scope':'Fixed trusted Biber --cache only; no source input or production document, no network or fork grant; writes restricted to the declared new cache subtree and exact evidence streams.'}
(WORK/('cache-prepare-v2-'+number+'.json')).write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:receipt[k] for k in ['exit_code','stop_reason','terminal_reaped','cache','cache_files','cache_bytes','stdout','stderr']}))
