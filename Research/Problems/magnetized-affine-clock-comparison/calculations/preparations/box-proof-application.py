"""Apply the frozen sharp threshold test to the two intact raw-increment enclosures."""
import argparse
from fractions import Fraction as F
from hashlib import sha256
from importlib import util
from itertools import product
import json
from pathlib import Path
import sys

SOURCES={'geometry':('calculate.py','6631f3a9e8d3ce6825e762ad3e68e73e871bee615f3eed556cfffd3a3ab67e1c'),
         'measurement':('measurement.py','348503c13af7c54f527b7cb6d61aad5300d4603e29141b0996f0c81794434812')}

def module(folder,person):
    filename,digest=SOURCES[person]
    path=folder/person/filename
    assert sha256(path.read_bytes()).hexdigest()==digest
    spec=util.spec_from_file_location('magnetic_'+person,path)
    result=util.module_from_spec(spec)
    sys.modules[spec.name]=result
    spec.loader.exec_module(result)
    return result

def decimal_bounds(lo,hi,n=9):
    d=10**n
    a=lo.numerator*d//lo.denominator
    b=-((-hi.numerator*d)//hi.denominator)
    return [f'{a//d}.{a%d:0{n}d}',f'{b//d}.{b%d:0{n}d}']

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('work_root',type=Path)
    args=ap.parse_args();cut=F(201,200);out={}
    for name in SOURCES:
        mod=module(args.work_root,name);rows={}
        for law in ('incremental','direct'):
            bands=[]
            for bias in (F(1,16),F(1,4)):
                if name=='measurement':
                    d=mod.prepare(bias,law,mod.DA)
                    bands.extend([d['phase_increment_with_error'],d['scalar_increment_with_error']])
                else:
                    d=mod.run_preparation(law,2*bias)
                    for field,width in [('delta_phase',F(1,10**10)),('delta_scalar',F(2,10**11))]:
                        s=d[field]
                        bands.append((s.lo-width,s.hi+width))
            assert all(0<lo<=hi for lo,hi in bands)
            (aL,aH),(sL,sH),(bL,bH),(tL,tH)=bands
            low_excess=bL*sL-cut*tH*aH
            reciprocal_excess=aL*tL-(1/cut)*sH*bH
            ratios=[b*s/(t*a) for a,s,b,t in product(*bands)]
            assert (low_excess>0)==all(cut<r for r in ratios)
            assert (reciprocal_excess>0)==all(1/cut<1/r for r in ratios)
            rows[law]={'box_R':decimal_bounds(min(ratios),max(ratios)),
                       'all_above_cut':low_excess>0,'all_below_cut':reciprocal_excess>0,
                       'lower_corner_margin_exact':str(low_excess),'reciprocal_lower_corner_margin_exact':str(reciprocal_excess)}
        rows['disjoint_by_raw_box_threshold']=rows['direct']['all_above_cut'] and rows['incremental']['all_below_cut']
        out[name]=rows
    assert out['measurement']['disjoint_by_raw_box_threshold'] and not out['geometry']['disjoint_by_raw_box_threshold']
    print(json.dumps({'cut':str(cut),'reciprocal_cut':str(1/cut),
          'use':'Use the theorem on the direct readings and again with the two field preparations exchanged on the incremental readings. The signs apply to the complete boxes of four positive increments, including their stated reading errors. Failure on a Cartesian box leaves possible dynamical or shared-time correlations open.',
          'candidate_source_digests':{n:h for n,(f,h) in SOURCES.items()},'source_checks':out},indent=2,sort_keys=True))
if __name__=='__main__':
    main()

