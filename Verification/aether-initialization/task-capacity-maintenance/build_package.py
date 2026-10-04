from pathlib import Path
import json,os,subprocess,time,sys
E=Path(__file__).resolve().parent;P=E.parents[2];cwd=P/'.agents/skills/ontology/explorer'
env=dict(os.environ, EXPLORER_PYTHON='/opt/homebrew/bin/python3.12', npm_config_cache=str(E/'npm-cache'), npm_config_update_notifier='false', npm_config_audit='false', npm_config_fund='false')
name=sys.argv[1];command=['/opt/homebrew/bin/npm','run', 'build' if name=='build' else 'package:runtime'];started=time.monotonic();r=subprocess.run(command,cwd=cwd,env=env,capture_output=True,text=True,timeout=120);record=dict(command=command,cwd=str(cwd),elapsed_seconds=round(time.monotonic()-started,3),exit_code=r.returncode,stdout=r.stdout,stderr=r.stderr);(E/(name+'.json')).write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record));sys.exit(r.returncode)
