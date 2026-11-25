"""Reopen two retained structural exports and follow their declaration-dependency edges.

Run from the project root. This reads JSON. It starts no Lean process and gives
no result for today's native producer. Structural types are the named row's
"type" field at the exact JSONL path, SHA-256 and one-based line below.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path.cwd()
CUTOFF = Path('Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/retired-tex-source-qualification/final-current-cutover-observations-r2458.json')
MODULES = {'AEtherFlow.Recovery.LogicalScope', 'AEtherFlow.Recovery.ModelIdentity'}
NAMES = {'Entails','Compatible','Counterexample','Obstruction','empty_class_entails',
         'mixed_example','compatibility_not_entailment','counterexample_refutes',
         'nonentailment_has_counterexample','obstruction_excludes_success',
         'Model','ParameterBundle','Correspondence','transportCorrespondence',
         'observable_ranges_equal','transport_preserves_observable_range',
         'two_parameter_transport_check'}


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def checked(ref):
    path = ROOT / ref['path']
    assert sha(path)==ref['sha256'], path
    return path


def decoded(ref):
    return json.loads(checked(ref).read_bytes())


def inspect():
    index = json.loads(CUTOFF.read_bytes())
    current = {}
    for check in index['current_checks']:
        for selected in check['declarations']:
            mod = selected['module']
            if mod not in MODULES:
                continue
            lo = decoded(selected['export'])
            assert selected['declaration']==lo['declaration']
            native = decoded(lo['run'])
            obj = current.setdefault(mod,dict(raw=native['output'],source=selected['source'],accepted={}))
            assert obj['raw']==native['output'] and obj['source']==selected['source']
            checked(selected['source'])
            checked(lo['elaborated_type'])
            obj['accepted'][selected['declaration']] = dict(kind=selected['declaration_kind'],type=lo['elaborated_type'],route=check['route'])
    results = []
    for mod,inputs in sorted(current.items()):
        with checked(inputs['raw']).open() as f:
            header=json.loads(next(f))
            assert header['module']==mod and header['scope']=='complete-module'
            rows={}
            for line,text in enumerate(f,2):
                row=json.loads(text)
                assert row['name'] not in rows
                rows[row['name']]=(line,row)
        subset=[]
        for name in sorted(header['owned_declarations']):
            if name.rsplit('.',1)[-1] not in NAMES:
                continue
            line,row=rows[name]
            visited=set()
            todo=[name]
            while todo:
                node=todo.pop()
                if node not in visited:
                    visited.add(node)
                    todo.extend(rows[node][1]['dependencies'])
            axioms=sorted(n for n in visited if rows[n][1]['kind']=='axiom')
            subset.append(dict(declaration=name,kind=row['kind'],raw_line=line,elaborated_type_field='type',n_transitive_rows_including_root=len(visited),axioms=axioms,historical_selected=inputs['accepted'].get(name)))
        results.append(dict(module=mod,source_sha_matches_historical=inputs['source'],structural_export=inputs['raw'],selected_declarations=subset))
    return dict(provenance='Retained historical JSON only. Raw SHA-256 values, current selected source identities, and historical selected serialized type references were checked from disk. A graph search from each root follows its structural dependencies. The printed axiom sets concern the individual roots and can be narrower than a whole-module audit.',retained_observation={'path':str(CUTOFF),'sha256':sha(CUTOFF)},modules=results)


if __name__=='__main__':
    print(json.dumps(inspect(),indent=2,ensure_ascii=False))
