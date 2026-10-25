from team import *
import time
assert state()['revision']==1205
for slot in ['A','B']:
 p=BASE/('foundations-'+slot+'-round2-cap-stop-spec.json');before=state()['revision']
 argv=[PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(p)];start=time.monotonic();r=subprocess.run(argv,capture_output=True,text=True)
 out=BASE/('foundations-'+slot+'-round2-cap-stop-outer.json')
 with out.open('x') as f:json.dump(dict(argv=argv,returncode=r.returncode,seconds=time.monotonic()-start,stdout=r.stdout,stderr=r.stderr),f,indent=2);f.write('\n')
 print(json.dumps(dict(slot=slot,returncode=r.returncode,record=ref(out),revision=state()['revision'])),flush=True)
 assert r.returncode==0 and state()['revision']==before+1
print(json.dumps(dict(status='both_scoped_stops_recorded_goal_continues',revision=state()['revision'])),flush=True)
