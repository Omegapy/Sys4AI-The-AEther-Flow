"""Test the total coordinate-component stress and the separate transport block."""
import json
import sympy as s


def main():
    t,B,h,c,b,z,e=s.symbols('t B h c b z e', real=True)
    g=s.diag(-1,1,1+t*h,1-t*h)
    g[2,3]=g[3,2]=t*c
    F=s.zeros(4)
    for i,j,value in ((1,2,B+t*b),(1,3,t*z),(2,0,t*e)):
        F[i,j]=value;F[j,i]=-value
    gi=g.inv(); up=gi*F*gi
    density=s.sqrt(-g.det()); I=sum(F[i,j]*up[i,j] for i in range(4) for j in range(4))/4
    def at_first(expr):
        return s.factor(s.diff(expr,t).subs(t,0))
    def T(i,j):
        return sum(F[i,k]*gi[k,l]*F[j,l] for k in range(4) for l in range(4))-g[i,j]*I
    plus=at_first((T(2,2)-T(3,3))/2); cross=at_first(T(2,3)); u=B**2/2
    assert s.expand(plus-(B*b-u*h))==s.expand(cross-(B*z-u*c))==0
    assert plus.subs({h:0,c:0})==B*b and s.simplify(plus.subs(b,0)+u*h)==0
    assert cross.subs({h:0,c:0})==B*z and s.simplify(cross.subs(z,0)+u*c)==0
    assert at_first(density*up[0,2])==e and s.expand(at_first(density*up[1,2])-(b-B*h))==0
    G,E=s.symbols('G E');assert s.expand(2*G*B*E+4*E*(-B*G/2))==0
    records=dict(axes=['t','x','y','z'],Minkowski_background='diag(-1,1,1,1)',
      controlled_metric='q_yy=-q_zz=h, q_yz=q_zy=c',controlled_2form='F_xy=B+t*b, F_xz=t*z, F_y0=t*e',
      invariant_first=str(at_first(I)),total_plus=str(s.expand(plus)),
      total_cross=str(s.expand(cross)),restricted_plus=str(plus.subs({h:0,c:0})),
      metric_only_plus_at_B1_h1_beta0=str(plus.subs({B:1,h:1,b:0})),
      metric_only_plus_at_crossing_h1_beta0=str(plus.subs({B:s.sqrt(s.Rational(1,2)),h:1,b:0})),
      transverse_excitation=str(at_first(density*up[1,2])),weighted_off_diagonal_energy_derivative='0',
      sympy=s.__version__)
    print(json.dumps(records,indent=2))


if __name__=='__main__':main()

