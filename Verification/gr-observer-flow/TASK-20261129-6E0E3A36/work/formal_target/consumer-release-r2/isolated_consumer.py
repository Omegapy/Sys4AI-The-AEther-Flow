"""Reproduce the public Lean audit on macOS with an isolated, read-only consumer tree.

From the actual project root, run `.venv/bin/python -I -B <this file> --inputs
<consumer-inputs.json> --out <a new result directory>`. The parent reads the
release selection. Only the five public files and declared tool installation and
binary library roots enter the tested consumer. No source export is rewritten.
"""
from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import ctypes
import errno
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import sysconfig
import tempfile
import time


def digest(path):
    with Path(path).open('rb') as src:
        return hashlib.file_digest(src,'sha256').hexdigest()


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def write(path, data):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('x') as stream:
        json.dump(data,stream,indent=2,ensure_ascii=False,sort_keys=True)
        stream.write('\n')


def dylib_operands(std, exe):
    binaries = [exe]
    for name in ['_hashlib','_bz2','_lzma','_posixsubprocess','zlib','_socket','select','binascii','fcntl','math','_random','unicodedata']:
        binaries.extend((std/'lib-dynload').glob(name+'.*.so'))
    requested=set(); seen=set()
    while binaries:
        current=binaries.pop()
        if current in seen: continue
        seen.add(current)
        raw=subprocess.check_output(['/usr/bin/otool','-L',str(current)],text=True)
        for line in raw.splitlines()[1:]:
            dep=Path(line.strip().split(' (compatibility version',1)[0]); real=dep.resolve()
            if str(dep).startswith('/opt/homebrew/') and real.exists():
                requested.update([dep,real]); binaries.append(real)
    return sorted(requested)


def policy(consumer, scratch, installation, roots, python):
    std=Path(sysconfig.get_path('stdlib')).resolve()
    framework=next(parent for parent in python.parents if parent.name.endswith('.framework'))
    app=python.parent.parent/'Resources/Python.app/Contents/MacOS/Python'
    files=[*dylib_operands(std,python),Path('/dev/null'),Path('/dev/random'),Path('/dev/urandom'),Path('/dev/zero'),Path('/')]
    dirs=[consumer,scratch,installation,*roots,framework,Path('/System/Library'),Path('/usr/lib'),Path('/System/Cryptexes/OS/System/Library/dyld').resolve(),Path('/System/Cryptexes/OS/usr/lib').resolve()]
    executables=[python,app,installation/'bin/lean',installation/'bin/leanchecker']
    rules=['(version 1)','(deny default)','(deny file-link file-clone)','(allow sysctl-read)','(allow process-fork)']
    ancestors={parent for item in [*dirs,*files,*executables] for parent in item.parents}
    for d in sorted(ancestors): rules.append(f'(allow file-read-metadata (literal {json.dumps(str(d))}))')
    for d in dirs: rules.append(f'(allow file-read* (subpath {json.dumps(str(d))}))')
    for f in files: rules.append(f'(allow file-read* (literal {json.dumps(str(f))}))')
    rules.append(f'(allow file-read* file-write* (subpath {json.dumps(str(scratch))}))')
    for exe in executables: rules.append(f'(allow process-exec (literal {json.dumps(str(exe))}))')
    return '\n'.join(rules)+'\n'


libproc=ctypes.CDLL('/usr/lib/libproc.dylib'); libc=ctypes.CDLL(None,use_errno=True)


def children(pid):
    buf=(ctypes.c_int * 32)();libproc.proc_listchildpids(pid,buf,ctypes.sizeof(buf))
    return [i for i in buf if i>0]


def process_path(pid):
    buf=ctypes.create_string_buffer(4096)
    if libproc.proc_pidpath(pid,buf,len(buf))<=0: return ''
    return os.fsdecode(buf.value)


def child_params(pid):
    mib=(ctypes.c_int*3)(1,49,pid); size=ctypes.c_size_t(1024*1024); buf=ctypes.create_string_buffer(size.value)
    if libc.sysctl(mib,3,buf,ctypes.byref(size),None,0)!=0: return [],{}
    data=buf.raw[:size.value]; argc=int.from_bytes(data[:4],sys.byteorder); idx=data.find(b'\0',4)
    if idx<0 or not 0<argc<128: return [],{}
    fields=data[idx:].lstrip(b'\0').split(b'\0'); args=[os.fsdecode(s) for s in fields[:argc]]; env={}
    for item in fields[argc:]:
        if b'=' not in item: continue
        key,val=item.split(b'=',1)
        if key in [b'LEAN_PATH',b'LEAN_SYSROOT',b'TMPDIR',b'PATH',b'LANG']: env[os.fsdecode(key)]=os.fsdecode(val)
    return args,env


def sampled_files(pid, roots, install, scratch):
    result=subprocess.run(['/usr/sbin/lsof','-nP','-p',str(pid),'-Fn'],capture_output=True,text=True,timeout=15)
    hits=[]
    for line in result.stdout.splitlines():
        if not line.startswith('n/'): continue
        path=Path(line[1:]); name=path.name
        if not ('.olean' in name or path.suffix=='.lean'): continue
        if any(path.is_relative_to(d) for d in [*roots,install,scratch]): hits.append(str(path))
    return {'pid':pid,'lsof_exit':result.returncode,'paths':sorted(set(hits))}


def execute(args, consumer, scratch, profile, env, *, observed=False, roots=(), install=None, capture=None):
    start=time.monotonic(); calls=[]; pending=[]; sampled=[]; copied=None; seen=set()
    with tempfile.TemporaryFile() as stdout,tempfile.TemporaryFile() as stderr, ThreadPoolExecutor(max_workers=3) as pool:
        proc=subprocess.Popen(['/usr/bin/sandbox-exec','-f',str(profile),*map(str,args)],cwd=consumer,env=env,stdin=subprocess.DEVNULL,stdout=stdout,stderr=stderr,start_new_session=True)
        try:
            while proc.poll() is None:
                if time.monotonic()-start>150: raise TimeoutError('isolated subprocess exceeded 150 seconds')
                if observed:
                    family=[proc.pid, *children(proc.pid)]; family+= [q for parent in family[1:] for q in children(parent)]
                    for child in family:
                        exe=process_path(child)
                        if not exe or (child,exe) in seen or Path(exe).name not in ('lean','leanchecker'): continue
                        av,en=child_params(child)
                        if not av: continue
                        seen.add((child,exe)); calls.append({'pid':child,'executable':exe,'argv':av,'environment':en})
                        pending.append(pool.submit(sampled_files,child,roots,install,scratch))
                        if Path(exe).name=='leanchecker' and copied is None:
                            for item in scratch.glob('gr-observer-lean-*/AEtherFlow/GRBenchmark/VacuumObserverBoost.olean'):
                                capture.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(item,capture)
                                copied={'original_private_path':str(item),'copy_sha256':digest(capture),'bytes':capture.stat().st_size}
                time.sleep(.016 if observed else .10)
            status=proc.wait()
        finally:
            if proc.poll() is None: os.killpg(proc.pid,signal.SIGKILL);proc.wait()
        for fut in pending:
            try: sampled.append(fut.result())
            except subprocess.TimeoutExpired: sampled.append({'lsof_timed_out':True,'paths':[]})
        stdout.seek(0);stderr.seek(0);out=stdout.read().decode(errors='replace');err=stderr.read().decode(errors='replace')
    return {'exit':status,'stdout':out,'stderr':err,'elapsed_seconds':round(time.monotonic()-start,3),'observed_processes':calls,'fresh_object_capture':copied,'sampled_file_access':sampled}


PROBE='''import errno,json,os,sys
read,readonly,writable=json.loads(sys.argv[1]); result={}
for mode,paths,flags in [('blocked_read',read,os.O_RDONLY),('blocked_write',readonly,os.O_WRONLY)]:
 result[mode]=[]
 for path in paths:
  try: fd=os.open(path,flags)
  except OSError as exc: result[mode].append([path,exc.errno]); continue
  os.close(fd);result[mode].append([path,0])
with open(writable,'x') as f:f.write('scratch')
os.unlink(writable)
print(json.dumps({'interpreter':sys.executable,'version':sys.version,'prefix':sys.prefix,'base_prefix':sys.base_prefix,'module_path':sys.path,'probe':result}))
'''
LOOKUP='''import Lean
open Lean System

def main : IO Unit := do
  initSearchPath (← findSysroot)
  let env ← importModules #[{module := `AEtherFlow.GRBenchmark.VacuumObserverBoost}] {} 0 (plugins := #[]) (loadExts := false)
  for n in env.header.moduleNames do
    IO.println (toString n ++ "\\t" ++ toString (← findOLean n))
'''


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--inputs',type=Path,required=True);parser.add_argument('--out',type=Path,required=True);args=parser.parse_args()
    project=Path.cwd().resolve(); out=args.out.resolve();out.mkdir(parents=True,exist_ok=False)
    ip=args.inputs.resolve(); check(digest(ip)=='c6be703d7d23113c19e2e1d80f5b6efd602052c935d40bdd3a391146687c65da','changed release inputs'); data=json.loads(ip.read_text());binary=(project/'.venv/bin/python').resolve();check(Path(sys.executable).resolve()==binary,'use selected CPython')
    study_files=['public_lean_wrapper','portable_proof_source','project_audit_source','compiler_profile','selection']
    for key in [*study_files,'pinned_compiler','pinned_fresh_checker','reading_guide']:
        check(digest(project/data[key]['path'])==data[key]['sha256'],key)
    command=data['default_command'];check(' '.join(command) in (project/data['reading_guide']['path']).read_text(),'documented unchanged CLI')
    libraries=data['declared_libraries']; roots=[(project/r).resolve() for r in libraries]; installation=(project/data['installed_compiler_root']).resolve()
    profile_data=json.loads((project/data['compiler_profile']['path']).read_text());check(profile_data['lean_paths']==libraries and len(roots)==8,'package profile')
    names=[r.parts[r.parts.index('packages')+1] for r in roots]; module=Path('AEtherFlow/GRBenchmark/VacuumObserverBoost.olean')
    for allowed in [*roots,installation/'lib/lean']:
        check(not (allowed/'AEtherFlow').exists() and not (allowed/'AEtherFlow.olean').exists(),'old project namespace visible in '+str(allowed))
    with tempfile.TemporaryDirectory(prefix='gr-lean-consumer-',dir='/private/tmp') as temp:
        base=Path(temp).resolve(); consumer=base/'consumer'; scratch=base/'scratch'; capture=base/'captured'/module
        consumer.mkdir();scratch.mkdir();(scratch/'home').mkdir()
        for key in study_files:
            rel=data[key]['path'];target=consumer/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(project/rel,target);check(digest(target)==data[key]['sha256'],'consumer copy '+key)
        # Preserve the documented command but bind it to an isolated venv using the same runtime bytes.
        venv=consumer/'.venv';(venv/'bin').mkdir(parents=True);(venv/'bin/python').symlink_to(binary)
        (venv/'pyvenv.cfg').write_text(f'home = {binary.parent}\ninclude-system-site-packages = false\nversion = {sys.version.split()[0]}\n')
        inst=consumer/data['installed_compiler_root'];inst.parent.mkdir(parents=True);inst.symlink_to(installation,target_is_directory=True)
        for rel,real in zip(libraries,roots):
            mount=consumer/rel;mount.parent.mkdir(parents=True,exist_ok=True);mount.symlink_to(real,target_is_directory=True)
        check(not any((consumer/p).exists() for p in ['Tasks','Verification','aether-flow-ontology/lean/.lake/build','tools/physics']), 'hidden project data mounted')
        env={'PATH':str(venv/'bin'),'HOME':str(scratch/'home'),'TMPDIR':str(scratch),'LANG':'en_US.UTF-8'}
        pol=policy(consumer,scratch,installation,roots,binary); profile=base/'consumer.sb';profile.write_text(pol);(out/'sandbox-used.sb').write_text(pol)
        probes=[str(project/data['public_lean_wrapper']['path']),str(ip),str(project/'Tasks/Task-test-observer-flow-selection-in-general-relativity-2026-11-29--6E0E3A36/task.json'),str(project/'aether-flow-ontology/lean/.lake/build/lib/lean'),str(project/'tools/physics/formal_check.py'),str(project/'Verification/aether-lean-typst-migration/TASK-20261129-6E0E3A36/work/formal_target/native-boost-type-compile-v1/stage'/module)]
        ro=[str(installation/'bin/lean'),str(consumer/data['public_lean_wrapper']['path']),str(roots[names.index('mathlib')]/'Mathlib/Basic/Real/Basic.olean')]
        payload=execute(['.venv/bin/python','-I','-B','-c',PROBE,json.dumps([probes,ro,str(scratch/'write-check')])],consumer,scratch,profile,env)
        write(out/'sandbox-boundary-probe.json',payload);check(payload['exit']==0,'boundary probe '+payload['stderr']);details=json.loads(payload['stdout'])
        for mode,records in details['probe'].items():
            for path,value in records:
                expected = (errno.EPERM,errno.EACCES) if Path(path).exists() or mode=='blocked_write' else (errno.ENOENT,)
                check(value in expected,f'{mode}: {path}: expected {expected}, observed {value}')
        check(str(consumer/'.venv')==details['prefix'],'consumer virtual environment')
        before=[str(x.relative_to(consumer)) for x in consumer.rglob('*.olean')];check(not before,'unexpected consumer project object')
        default=execute(command,consumer,scratch,profile,env,observed=True,roots=roots,install=installation,capture=capture);write(out/'default-observation.json',default)
        check(default['exit']==0,'default failed: '+default['stderr'][-1900:]);check(default['fresh_object_capture'] is not None,'private object missed by monitor')
        import re
        found=re.search(r"'([^']+)' depends on axioms:\s*\[([^\]]+)\]",default['stdout']);check(found and found[1]==data['declaration'],'axiom output');axioms=sorted(x.strip() for x in found[2].split(','));check(axioms==sorted(data['expected_axioms']),'axiom set');check('Fresh kernel replay passed' in default['stdout'],'fresh replay output')
        processes=default['observed_processes'];check(len(processes)==3,'expected the three Lean subprocess observations: '+repr(processes))
        runpaths=next(c['environment']['LEAN_PATH'].split(':') for c in processes if Path(c['executable']).name=='leanchecker');private=Path(runpaths[0]);check(private.is_relative_to(scratch) and runpaths[1:]==[str(consumer/l) for l in libraries],'actual LEAN_PATH');check(all(c['environment']['LEAN_PATH'].split(':')==runpaths and c['environment']['LEAN_SYSROOT']==str(inst) for c in processes),'native search environments');check(any(c['argv'][1:]==['--fresh','AEtherFlow.GRBenchmark.VacuumObserverBoost'] for c in processes),'checker command observation');check(not private.exists(),'wrapper private temporary directory survived')
        # The original project and private capture have no read grant in the default run.
        # An independent second process now opens that captured object in a different scratch.
        supplementary=scratch/'captured'; copied=supplementary/module;copied.parent.mkdir(parents=True);shutil.copyfile(capture,copied);check(digest(copied)==default['fresh_object_capture']['copy_sha256'],'captured object identity')
        reader=scratch/'ReportImports.lean';reader.write_text(LOOKUP);lean_env={'LANG':'en_US.UTF-8','PATH':str(inst/'bin'),'TMPDIR':str(scratch),'LEAN_SYSROOT':str(inst),'LEAN_PATH':':'.join(map(str,[supplementary,*[consumer/x for x in libraries]]))}
        lookup=execute([inst/'bin/lean','--run',reader],consumer,scratch,profile,lean_env);check(lookup['exit']==0,'lookup: '+lookup['stderr']+lookup['stdout'][:1400]);groups=Counter(); lines=[];seen_modules=set()
        for line in lookup['stdout'].splitlines():
            module_name,path=line.split('\t'); resolved=Path(path).resolve();check(module_name not in seen_modules,'duplicate import');seen_modules.add(module_name)
            for label,parent in [('fresh project object',supplementary),('Lean standard library',installation/'lib/lean'),*zip(names,roots)]:
                if resolved.is_relative_to(parent): break
            else: raise ValueError('outside lookup '+str(resolved))
            groups[label]+=1;lines.append(f'{module_name}\t{label}\t{resolved.relative_to(parent)}')
        check(groups['fresh project object']==1 and data['declaration'].rsplit('.',1)[0] in seen_modules and 'Mathlib.Basic.Real.Basic' in seen_modules,'import closure')
        (out/'lean-module-resolution.tsv').write_text('module\troot\tobject_relative_to_root\n'+'\n'.join(sorted(lines))+'\n')
        shutil.rmtree(supplementary);reader.unlink()
        # Each individual omission uses a new wrapper-owned object directory. Only our
        # temporary library alias is changed; the installed library remains read-only.
        controls=[]
        for label,rel,real in zip(names,libraries,roots):
            mount=consumer/rel;mount.unlink();mount.mkdir()
            try: attempt=execute(command,consumer,scratch,profile,env)
            finally: mount.rmdir();mount.symlink_to(real,target_is_directory=True)
            controls.append({'package':label,'kernel_modules_in_supplementary_import':groups[label],'test':'library directory exists but contains no files','result':attempt})
        label='mathlib';idx=names.index(label);mount=consumer/libraries[idx];mount.unlink()
        try: missing=execute(command,consumer,scratch,profile,env)
        finally: mount.symlink_to(roots[idx],target_is_directory=True)
        controls.append({'package':label,'test':'declared directory entirely absent','result':missing})
        check(missing['exit']!=0 and 'FileNotFoundError' in missing['stderr'],'missing-directory preflight control');write(out/'library-controls.json',controls)
        report={'version':1,'kind':'isolated_public_lean_consumer_observation','edition':data['article_edition'],'task':data['task'],'actor':'/root/gr_c02_science_manager/formal_target','consumer_input_sha256':digest(ip),'system':'macOS Darwin arm64','public_files':[data[k] for k in study_files],'public_documentation':data['reading_guide'],'source_pdf':data['source_pdf'],'default_command':command,'cwd':str(consumer),'actual_stdout':default['stdout'],'actual_stderr':default['stderr'],'exit':default['exit'],'declared_module':data['declaration'].rsplit('.',1)[0],'declaration':found[1],'axioms':axioms,'interpreter':{'actual_machine_path':str(binary),'sha256':digest(binary),'version':sys.version,'isolated_venv':details['prefix']},'compiler':data['pinned_compiler'],'checker':data['pinned_fresh_checker'],'fresh_object':default['fresh_object_capture'],'actual_lean_path':runpaths,'actual_lean_sysroot':str(inst),'installed_toolchain':str(installation),'read_only_package_roots':dict(zip(names,map(str,roots))),'direct_import':'Mathlib.Basic.Real.Basic','transitive_import_count':len(lines),'modules_by_root':dict(groups),'individual_empty_library':[{'package':c['package'],'exit':c['result']['exit'],'module_count':c['kernel_modules_in_supplementary_import']} for c in controls[:-1]],'omitted_library_directory':{'package':'mathlib','result':'FileNotFoundError during wrapper directory preflight'},'project_namespace_before_default':before,'exclusion_checks':probes,'sandbox_read_only_checks':ro,'default_process_count':len(processes),'default_sampled_open_file_count':sum(len(sam['paths']) for sam in default['sampled_file_access']),'isolation':'The macOS default-deny inherited Seatbelt policy admits reads only of public consumer copies, the selected installation, eight individual binary library directories, necessary private scratch and system/Python prerequisites. The original worktree and governance evidence cannot be read by the child. A separate boundary probe attempted each named disallowed open under the identical profile. Only private scratch permits writes. Normal network access is denied by the default rule.','limits':['This is an independent consumer packaging test. The assessor originally authored the theorem specification and knew its expected name and three axioms. The exact released proof was supplied for this test. The assessor is separate from both its author and the public integration engineer.','Process arguments and relevant environment were sampled directly from these specific child PIDs. The default-run lsof observations are samples, not a complete syscall trace. The exhaustive module table comes from a second isolated kernel import of a byte-identical copy of the default run’s fresh object. It resolves each transitive imported module using Lean’s own search routine.','Individual empty-directory results measure sensitivity with all other declared roots present in this installed release. They do not establish a globally minimal package set. The separate full-project --records path was not run.'], 'artifacts':{x:digest(out/x) for x in ['sandbox-used.sb','sandbox-boundary-probe.json','default-observation.json','lean-module-resolution.tsv','library-controls.json']},'harness_sha256':digest(Path(__file__).resolve())}
        write(out/'consumer-report.json',report)
        print(json.dumps({'report':str(out/'consumer-report.json'),'sha256':digest(out/'consumer-report.json'),'groups':dict(groups),'controls':report['individual_empty_library']}))

if __name__=='__main__':main()
