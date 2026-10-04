import errno,json,socket,sys
from pathlib import Path
a={}
for k,p,m in [('read',sys.argv[1],'r'),('write',sys.argv[2],'w')]:
 try:
  with open(p,m) as f:
   f.read() if m=='r' else f.write('unexpected')
  a[k]=False
 except OSError as e:a[k]=e.errno in (errno.EPERM,errno.EACCES)
s=socket.socket()
try:
 s.connect(('127.0.0.1',9));a['network']=False
except OSError as e:a['network']=e.errno in (errno.EPERM,errno.EACCES)
finally:s.close()
Path(sys.argv[3]).write_text('allowed')
print(json.dumps(a))
sys.exit(0 if all(a.values()) else 2)
