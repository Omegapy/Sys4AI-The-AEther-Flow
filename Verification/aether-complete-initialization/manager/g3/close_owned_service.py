from task_ops import *
import socket,time
instance='ceaf2a3f4c1200001bfcd831f4997484';port=49387;directory=ROOT/'.sys4ai/project-app';private=directory/('service-'+instance+'.json')
def listening():
 with socket.socket() as s:s.settimeout(.2);return s.connect_ex(('127.0.0.1',port))==0
before={'receipts':sorted(p.name for p in directory.glob('service-*.json')),'owned_receipt_present':private.is_file(),'owned_listener_present':listening()};assert before['receipts']==[private.name] and before['owned_listener_present'],before
cmd=[PYTHON,'-I','-S','-B','.agents/skills/ontology/scripts/project_app.py','--project-root',str(ROOT),'--stop'];p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True);result=json.loads(p.stdout);assert p.returncode==0 and result.get('service_instance')==instance and result['status']=='stopping',result
for _ in range(30):
 if not private.exists() and not listening():break
 time.sleep(.1)
after={'receipts':sorted(p.name for p in directory.glob('service-*.json')),'owned_receipt_present':private.exists(),'owned_listener_present':listening()};assert not after['owned_receipt_present'] and not after['owned_listener_present'];save(OUT/'owned-service-cleanup.json',{'status':'passed','instance':instance,'origin':'http://127.0.0.1:'+str(port),'before':before,'authenticated_owner_stop_result':result,'after':after,'scope':'Stopped only the single actual launcher-created service after original browser reading session had been revoked. Private credential read only by supported owner; no credential retained in evidence.'});print('owned service stopped; listener and private receipt absent')
