from fractions import Fraction as F
import hashlib, json, os, pathlib, shutil, subprocess, sys, tempfile
ROOT=pathlib.Path.cwd()
B=pathlib.Path('Verification/affine-vacuum-coverage/TASK-20261203-26E40CC5')
E=json.loads((B/'implementation/reader-edition-r2.json').read_bytes())
ARCH=json.loads((B/'manager/reading/full-public-current-c42179945409.json').read_bytes())['files']
OLD=json.loads((B/'manager/reading/full-public-original-9f1e46ff1287.json').read_bytes())['files']
PK=pathlib.Path(E['frozen_folder'])
def sh(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def confirm(ref):assert sh(ref['path'])==ref['sha256'],ref;return ref
def run(argv,wd,env):
    result=subprocess.run(argv,cwd=wd,env=env,capture_output=True,text=True,timeout=180)
    assert result.returncode==0,(result.returncode,result.stderr)
    return {'argv':argv,'exit':result.returncode,'stdout':result.stdout,'stderr':result.stderr}
def span_ok(x,lines):
    assert x['span_sha256']==hashlib.sha256(b''.join(lines[x['start_line']-1:x['end_line']])).hexdigest(),x
assert len(E['package_relative_inventory'])==len(ARCH)==32
for row in E['package_relative_inventory']:
    name=row['relative_path']; assert all(confirm(r)['sha256']==row['sha256'] for r in (row['frozen'],row['public'],ARCH[name]))
for ref in OLD.values():confirm(ref)
assert len(OLD)==27
for key in ('native_compile','native_query','native_pdf_run','formal_record','typed_locator','finite_domain_evidence','revision_map'):confirm(E[key])
labels=json.loads(pathlib.Path(E['native_query']['path']).read_bytes())
queries=json.loads(labels['stdout']); assert len(queries)==15 and all(x['matches']==1 for x in queries)
texts=PK.joinpath('note.typ').read_bytes().splitlines(keepends=True)
map_rows=json.loads((PK/'claim-map.json').read_bytes())['claims']
register=json.loads((PK/'results.json').read_bytes())['results']
correspond=json.loads((PK/'correspondence.json').read_bytes())['claims']
issues=json.loads((PK/'edition-corrections.json').read_bytes())['issues']
for x in issues:span_ok(x['r2_passage'],texts)
for claim in map_rows:
    row=next(x for x in register if x['result_id']==claim['result_id'])
    corr=next(x for x in correspond if x['result_id']==claim['result_id'])
    assert row['narrative']==corr['narrative'] and row['narrative']['label']==claim['pdf']['section'] and any(x['label']==row['narrative']['label'] for x in queries)
    for key in ('editable_assumptions','editable_statement','editable_support'):
        items=claim[key] if isinstance(claim[key],list) else [claim[key]]
        for x in items:span_ok(x,texts)
    for ref in claim['scientific_sources']: confirm(ref)
proof=json.loads((PK/'lean/proof-evidence.json').read_bytes());finite=json.loads((PK/'lean/finite-result.json').read_bytes())
signed=json.loads(pathlib.Path(confirm(proof['qualified_formal_record'])['path']).read_bytes())
for key in ('scientific_review','nonvacuity_review'):
 assert signed[key]==proof[key]
 for ref in proof[key]:
    source=json.loads(pathlib.Path(confirm(ref)['path']).read_bytes())
    assert source['decision']=='approved' and source['target']==signed['target'] and source['exports']==signed['exports']
    assert source['owner']['binding']['actor']!='/root/gr_vacuum_science_manager/fidelity'
assert finite['statement']==json.loads(pathlib.Path(confirm(proof['typed_locator'])['path']).read_bytes())
assert proof['actually_used_axioms']==[] and proof['trusted_declarations_permitted_by_policy']==['propext']
assert sh(PK/'lean/AEtherFlow/Finite/ThreeBoosts.lean')==confirm(E['qualified_lean'])['sha256']==confirm(E['project_lean'])['sha256']
assert len(map_rows)==len(register)==len(correspond)==10
lean_bin=ROOT/'.sys4ai/physics/runtime/lean-4.34.0-darwin_aarch64/bin/lean'
with tempfile.TemporaryDirectory(dir=ROOT/B/'independent-fidelity/r2') as temp:
    temp=pathlib.Path(temp); pack=temp/'detached';shutil.copytree(PK,pack);run_tmp=temp/'temporary';run_tmp.mkdir()
    environ={**os.environ,'TMPDIR':str(run_tmp),'PATH':os.pathsep.join([str(lean_bin.parent),os.defpath])}
    arithmetic=run([sys.executable,'-I','-B','reproduce.py'],pack,environ)
    formal=run([sys.executable,'-I','-B','lean/replay.py'],pack,environ)
    assert arithmetic['stdout'].endswith('5 exact outputs reproduced\n')
    assert 'Used axioms: []' in formal['stdout'] and 'Fresh kernel replay passed' in formal['stdout']
    for name,ref in ARCH.items():assert sh(pack/name)==ref['sha256']
    historical=json.loads((pack/'calculations/frozen-oscillator.json').read_bytes())
    row=historical['earlier_geometry_preparation'];today=json.loads((pack/'calculations/family-and-scale.json').read_bytes())['changed_tilt']
    assert 'article_preparation' not in historical
    assert (row['mu'],row['scale'],row['normalization_residual_old_metric'],row['germs_at_mark']['frozen']['positive_density_residual_per_particle'])==('3/2','2','-27/4','1')
    assert (today['original_norm_residual'],today['scaled_norm_residual'],today['Kretschmann_at_mark'],today['frozen_momentum_residual_per_particle'])==('-175/36','0','3/4','2')
    assert set(historical)=={'earlier_geometry_preparation','first_assessment_preparation'}
    historical_r1=json.loads(pathlib.Path(OLD['calculations/frozen-oscillator.json']['path']).read_bytes())
    assert row==historical_r1['article_preparation']
    assert historical_r1['first_assessment_preparation']==historical['first_assessment_preparation']
# A second arithmetic control on a two-component covector, same R2 printed fields.
h=F(4,3);mu=F(5,2);one=F(1);b=(F(1,2),one,0)
d=(F(3,2),*b);chi=tuple(mu*h*t for t in d)
norm=-chi[0]**2+sum(x*x for x in chi[1:])
c2=F(64,27);scaled=c2/h**4
assert norm+mu**2==-F(175,36) and norm/h**2+mu**2==0 and scaled==F(3,4)
report={'checked_files_r1':len(OLD),'checked_files_r2':len(ARCH),'changed_package_files':{n:('new' if n not in OLD else 'changed') for n,r in ARCH.items() if n not in OLD or r['sha256']!=OLD[n]['sha256']},'checked_labels':queries,'scientific_row_ids':[x['result_id'] for x in register],'finite_id':finite['result_id'],'finite_label':finite['narrative']['label'],'issue_ids':[x['issue'] for x in issues],'python':sys.version.split()[0],'pinned_lean':str(lean_bin.relative_to(ROOT)),'working_directory':'A new detached 32-file copy. Temporary Lean build, import and checker environment isolated from the project.','arithmetic':arithmetic,'lean':formal,'field_controls':{'printed_tilt':today,'historical_preparation':row,'independently_contracted':{'chi':list(map(str,chi)),'wrong_norm':str(norm+mu**2),'right_norm':str(norm/h**2+mu**2),'Weyl_square':str(scaled)}}}
print(json.dumps(report,indent=2))
