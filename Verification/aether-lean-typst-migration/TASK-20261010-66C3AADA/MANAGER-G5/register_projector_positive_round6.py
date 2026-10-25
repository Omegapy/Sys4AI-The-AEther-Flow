"""Serial actual first-stage terminal and bounded artifact registration."""
from operate import *
assert state()['revision']==968
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-IMPL/round6-positive'
tr=ref(w/'terminal-handoff.json');assert tr['sha256']=='13dee243090af6af5836bf45a2c1266d0bad66f28a5922d0eaf2876ebc45ef24';d=json.loads((ROOT/tr['path']).read_bytes());ir=ref(BASE/'projector-positive-manager-inspection-round6.json')
roster=json.loads((BASE/'projector-impl-positive-round6-terminal-roster.json').read_bytes())
for label,kind,data in [
 ('projector-impl-r6-positive-terminal-oct20','assignment.observe',{'assignment_id':'G5-PROJECTOR-IMPL','receipt':roster,'changes':[tr,d['positive_handoff'],d['typed_successors']]}),
 ('projector-impl-r6-positive-artifact-oct20','artifact.register',{'artifact_id':'G5-PROJECTOR-IMPL-R6-POSITIVE','assignment_id':'G5-PROJECTOR-IMPL','source_path':tr['path']})]:
 req={'label':label,'kind':kind,'data':data,'summary':'Record actual stopped first-stage integrated positive evidence for genuine same-RB review, without full formal/scientific acceptance.','evidence':[tr['path']+' SHA256 '+tr['sha256'],ir['path']+' SHA256 '+ir['sha256']],'current_summary':'TASK-009 round6 positive lower/typed evidence is current at its limited scope; all original criteria still require genuine integrated RB reviews and sameIMPL positive/causal-negative acceptance.','next_step':'Bind exact stopped positive handoff to SAME G5-PROJECTOR-RB through material message/input/read/checkpoint/release; preserve prior mapped pass.'}
 p=BASE/(label+'-request.json')
 with p.open('x') as f:json.dump(req,f,indent=2);f.write('\n')
 out=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(p)]);assert out.returncode==0,out.returncode
assert state()['revision']==970
print(json.dumps({'revision':970,'artifact':'G5-PROJECTOR-IMPL-R6-POSITIVE','next':'Same finalRB material handoff'}),flush=True)
