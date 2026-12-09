#!/usr/bin/env python3
"""Curator policy validation and summary-first registered log access."""
import argparse
import json
import os
from pathlib import Path
import secrets
import stat
from curator_files import parent_descriptor
from curator_logs import DEFAULTS,MAXIMA,LogService,register_log,_json
from curator_policy import PolicyError, decision, inspect_policy, load_policy


def read_registry(path):
    path=Path(path).absolute()
    with parent_descriptor('/',str(path).lstrip('/')) as (parent,name):
        fd=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=parent)
        with os.fdopen(fd,'rb') as source:
            before=os.fstat(source.fileno())
            if not stat.S_ISREG(before.st_mode) or before.st_nlink!=1 or before.st_size>1000000:raise PolicyError('log_registry','Expected a bounded regular private registry.')
            raw=source.read(1000001);after=os.fstat(source.fileno());current=os.stat(name,dir_fd=parent,follow_symlinks=False)
            identity=lambda value:(value.st_dev,value.st_ino,value.st_size,value.st_mtime_ns)
            if len(raw)>1000000 or identity(before)!=identity(after) or identity(after)!=identity(current):raise PolicyError('log_registry','Registry changed during read.')
    value=_json(raw.decode('utf-8'))
    if (type(value) is not dict or set(value)!={'schema_version','cursor_key','logs'} or value['schema_version']!=1
            or type(value['cursor_key']) is not str or len(value['cursor_key'])!=64 or type(value['logs']) is not dict):
        raise PolicyError('log_registry','Unknown registry schema.')
    return value


def log_command(args):
    path=Path(args.registry).absolute()
    try:registry=read_registry(path)
    except FileNotFoundError:
        if args.command!='log-register':raise
        registry={'schema_version':1,'cursor_key':secrets.token_hex(32),'logs':{}}
    service=LogService(registry['logs'],cursor_key=bytes.fromhex(registry['cursor_key']))
    if args.command=='log-register':
        handle=args.handle or 'log-'+secrets.token_hex(12)
        if handle in registry['logs']:raise PolicyError('log_registered','Existing handles cannot be rebound; explicitly select a new handle.')
        registry['logs'][handle]=register_log(args.root,args.path,actor=args.actor,format=args.format)
        LogService(registry['logs'],cursor_key=bytes.fromhex(registry['cursor_key']))
        raw=json.dumps(registry,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
        if len(raw)>1000000:raise PolicyError('log_registry','Registry exceeds its 1000000-byte bound.')
        with parent_descriptor('/',str(path).lstrip('/')) as (parent,name):
            temp='.'+name+'.'+secrets.token_hex(8)
            fd=os.open(temp,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=parent)
            try:
                with os.fdopen(fd,'wb') as target:target.write(raw);target.flush();os.fsync(target.fileno())
                os.replace(temp,name,src_dir_fd=parent,dst_dir_fd=parent)
            finally:
                try:os.unlink(temp,dir_fd=parent)
                except FileNotFoundError:pass
        return {'state':'registered','handle':handle,'format':args.format,'hash_scope':registry['logs'][handle]['identity'].get('hash_scope','stat_identity_only')}
    if args.command=='log-list':return service.discover()
    options={key:getattr(args,key) for key in (*DEFAULTS,'cursor') if getattr(args,key,None) is not None}
    if args.command=='log-summary':return service.summary(args.handle,options=options)
    options.update({key:getattr(args,key) for key in ('mode','literal','start_line','lines','projection') if getattr(args,key,None) is not None})
    return service.query(args.handle,options)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands=parser.add_subparsers(dest='command',required=True)
    commands.add_parser('validate').add_argument('--policy',required=True)
    register=commands.add_parser('log-register');register.add_argument('--registry',required=True)
    register.add_argument('--root',required=True);register.add_argument('--path',required=True)
    register.add_argument('--actor');register.add_argument('--format',choices=('native-jsonl','text'),default='native-jsonl');register.add_argument('--handle')
    commands.add_parser('log-list').add_argument('--registry',required=True)
    for name in ('log-summary','log-query'):
        command=commands.add_parser(name);command.add_argument('--registry',required=True);command.add_argument('--handle',required=True);command.add_argument('--cursor')
        for key in DEFAULTS:command.add_argument('--'+key.replace('_','-'),type=int,help='Default '+str(DEFAULTS[key])+', maximum '+str(MAXIMA[key]))
        if name=='log-query':
            command.add_argument('--mode',choices=('search','excerpt'),default='search');command.add_argument('--literal')
            command.add_argument('--start-line',type=int);command.add_argument('--lines',type=int);command.add_argument('--projection',choices=('events','tool_output'))
    args = parser.parse_args()
    try:
        if args.command.startswith('log-'):
            result=log_command(args)
            print(json.dumps(result,sort_keys=True,separators=(',',':'),ensure_ascii=False));return 0
        result=inspect_policy(load_policy(args.policy))
        result['valid'] = True
    except (PolicyError, OSError,ValueError,UnicodeError) as exc:
        result = decision('unavailable' if isinstance(exc, OSError) or getattr(exc, 'code', '').endswith('_unavailable') else 'blocked', getattr(exc, 'code', 'read_failed'))
        result['valid'] = False
    print(json.dumps(result, indent=2))
    return 0 if result['valid'] and result.get('state') not in ('held','blocked','unavailable') else 2


if __name__ == '__main__':
    raise SystemExit(main())
