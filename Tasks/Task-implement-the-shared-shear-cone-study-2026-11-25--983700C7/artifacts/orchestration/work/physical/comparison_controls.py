"""Reopen the sealed physical evaluator and the assigned stress calculator by exact hash."""
from fractions import Fraction as Q
import hashlib
import importlib.util
from pathlib import Path
import sys


def load(path, digest, name):
    p = Path(path)
    assert hashlib.sha256(p.read_bytes()).hexdigest() == digest, p
    spec = importlib.util.spec_from_file_location(name,p)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    if len(sys.argv) != 3:
        raise SystemExit('usage: comparison_controls.py physical_controls.py stress_check.py')
    x = load(sys.argv[1],'7357936bfa0a0de2d221117c91001c8c871df6ebf58a4187ad856f11f3c4de48','physical')
    y = load(sys.argv[2],'e00e6c9ba16d5080078eb6ab1f3bd58b04a90f960bb0fa83ba5da73dcb500b85','stress')
    e=Q(1,256)
    skew = x.matrix(lambda i,j:x.unit[i][j]+{(0,1):e,(2,0):-e,(1,1):e/2}.get((i,j),0))
    states=[x.unit,x.deformation(1-e),x.deformation(1+e),x.deformation(shear=e),y.diagonal(1+e,1-e,1),skew]
    normals=[x.unit[1],(Q(3,5),Q(4,5),Q(0)),(Q(2,3),Q(-1,3),Q(2,3))]
    channels=[(Q(0),0),(Q(1),0),(Q(1,1024),0),(Q(0),1)]
    count=0
    fnorm=[]
    for f in states:
        for eta,zeta in channels:
            j,part_add,_,qa=x.constitutive(f,'additive',zeta)
            _,part_old,_,qo=x.constitutive(f,'old')
            assert y.piola(f,1,1,eta,zeta)==x.matrix(lambda i,k:(1-eta)*part_add[i][k]+eta*part_old[i][k])
            defect=y.domain_residual_squared(f,1,1,eta,zeta)
            assert defect < Q(1,16)
            fnorm.append(defect)
            for n in normals:
                xi=x.mv(x.transpose(f),n)
                add,old=qa(xi),qo(xi)
                expected=x.matrix(lambda i,k: (1-eta)*add[i][k]+eta*old[i][k])
                assert y.material_symbol(f,xi,1,1,eta,zeta)==expected
                assert y.spatial_symbol(f,n,1,1,eta,zeta)==x.matrix(lambda i,k:expected[i][k]/j)
                count+=1
    for bulk,mu,rho in [(Q(1,7),Q(3),Q(7,2)),(Q(1),Q(1),Q(1)),(Q(5),Q(1,3),Q(6,5))]:
        q=y.material_symbol(x.unit,x.unit[1],bulk,mu)
        assert (q[1][1]-q[2][2])/rho==(bulk+mu/3)/rho
        for s in [1-e,1+e]:
            f=x.deformation(s)
            for eta in [Q(0),Q(1,4096),Q(1)]:
                q=y.material_symbol(f,x.unit[1],bulk,mu,eta)
                assert (q[0][0]-q[2][2])/rho==eta*mu*(s*s-1)/rho
    print('6 backgrounds x 4 material settings x 3 normals =',count,'full matrix comparisons in each frame')
    print('24 nominal stresses agreed. Largest direct squared adjusted-Hessian defect =',max(fnorm),'< 1/16.')
    print('Three positive parameter triples recovered their resting gaps and 18 signed mixture checks.')


if __name__=='__main__':
    main()
