"""Reopen both candidate calculations and change the shared dimensionless operating point."""
from fractions import Fraction as F
from pathlib import Path
from importlib import util
import argparse
import hashlib
import json
import sys

CANDIDATE_SCRIPTS = {
    'geometry': ('calculate.py','6631f3a9e8d3ce6825e762ad3e68e73e871bee615f3eed556cfffd3a3ab67e1c'),
    'measurement': ('measurement.py','348503c13af7c54f527b7cb6d61aad5300d4603e29141b0996f0c81794434812')
}

def load_module(path,name,expected):
    sha=hashlib.sha256(path.read_bytes()).hexdigest()
    if sha != expected:
        raise ValueError('Different source for '+name)
    spec=util.spec_from_file_location('candidate_'+name,path)
    mod=util.module_from_spec(spec)
    sys.modules[spec.name]=mod
    spec.loader.exec_module(mod)
    return mod

def separates(row):
    return F(row['incremental']['finite'][1]) < F(row['direct']['finite'][0])

def run(work_root):
    codes={name:load_module(work_root/name/f,name,h) for name,(f,h) in CANDIDATE_SCRIPTS.items()}
    results={}
    for b in (F(1,64),F(1,36),F(1,25),F(1,16)):
        out={}
        for name,mod in codes.items():
            row={}
            for law in ('incremental','direct'):
                if name=='geometry':
                    A,B=[mod.run_preparation(law,2*v) for v in (b,4*b)]
                    zero=(B['r0']/A['r0']).show(11); obs=(B['S']/A['S']).show(11)
                else:
                    A,B=[mod.prepare(v,law,mod.DA) for v in (b,4*b)]
                    zero=mod.show_interval(mod.ratio(B['emission_rate'],A['emission_rate']))
                    obs=mod.show_interval(mod.ratio(B['normalized_observed_S'],A['normalized_observed_S']))
                row[law]={'R0':zero,'finite':obs}
            row['certified_disjoint_via_these_bounds']=separates(row)
            out[name]=row
        a,bound=[row['direct']['R0'] for row in out.values()]
        assert max(F(a[0]),F(bound[0]))<=min(F(a[1]),F(bound[1]))
        results[str(b)]=out
    for name in codes:
        assert not results['1/64'][name]['certified_disjoint_via_these_bounds']
        assert results['1/16'][name]['certified_disjoint_via_these_bounds']
    return results

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('work_root',type=Path,help='The Task artifacts/orchestration/work directory')
    args=p.parse_args()
    print(json.dumps({'normalized_bias':'b = lambda B^2/rho at first field, 4b at doubled field',
        'original_shared_pair':['1/16','1/4'],'case':'The observers retain their distinct distance, scalar rate, frequency and tolerances in each calculation. A pair of overlapping outer intervals leaves the particular enclosure inconclusive.',
        'readouts':run(args.work_root)},sort_keys=True,indent=2))
if __name__=='__main__':
    main()

