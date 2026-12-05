"""Plot the exact axial speed on the zero-field-connected magnetic chart."""
from pathlib import Path
import os
import tempfile
import numpy as np

def compression(P, eta):
    t = (P**2 - 1)/(P**2 + 1)
    z = t*(1-t)
    f = (1-eta)*4*P**3/(P**2+1)**2 + eta*(1+z)
    first = (1-eta)*P + eta
    second = (1-eta)*(P**2+1)**3/(4*P*(3-P**2))
    D = f-2*z*first
    M = f-z*first
    bias = z*f**0.25/D**0.75
    B0 = (3*P**4-4*P**2-3)/(2*(P**2-3))
    B1 = (P**6+9*P**4-21*P**2-5)/(8*P*(P**2-3))
    N = eta*((1-eta)**2*B0 + 2*eta*(1-eta)*B1 + eta**2)
    speed_squared = -2*z**2*N/(M*(4*f*D + z*D*first + 3*z*f*(first+2*z*second)))
    return bias, speed_squared

def draw():
    with tempfile.TemporaryDirectory(prefix="magnetic-plot-config-") as config:
        os.environ["MPLCONFIGDIR"] = config
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.titlecolor":"#182c3a",
                             "axes.labelcolor":"#182c3a","xtick.color":"#344854","ytick.color":"#344854",
                             "axes.spines.top":False,"axes.spines.right":False,"savefig.facecolor":"white"})
        fig, (left,right) = plt.subplots(1,2,figsize=(10.4,4.5))
        fig.subplots_adjust(left=.085,right=.978,top=.80,bottom=.20,wspace=.27)
        fig.suptitle("Axial compression in the affine interpolation",ha="left",x=.083,y=.995,
                     fontweight="bold",fontsize=17,color="#152f3c")
        P = np.linspace(1,1.65,2400)
        palette = [(0,"#475569","--","0"),(0.125,"#00746e","-","1/8"),
                   (0.5,"#b75213","-.","1/2"),(1,"#554598",":","1")]
        for eta,color,style,label in palette:
            b,speed = compression(P,eta)
            assert np.all(np.diff(b)>0)
            selected = b <= 0.125
            left.plot(np.r_[b[selected],.125],1000*np.r_[speed[selected],np.interp(.125,b,speed)],
                      ls=style,lw=2.2,color=color,label=r"$\eta="+label+"$")
        left.set(xlim=(0,.125),ylim=(-6.2,.7),xticks=[0,.025,.05,.075,.10,.125],
                 yticks=[-6,-4,-2,0],ylabel=r"$10^3\,c_{\parallel}^2$")
        left.set_title("Common weak-field interval",loc="left",fontsize=12,fontweight="bold")
        left.legend(title="Direct fraction",title_fontsize=9,frameon=False,loc="lower left",
                    fontsize=9,ncol=2,handlelength=2.5)
        b,speed = compression(P,.125)
        selected = (b>=.255)&(b<=.365)
        right.axhline(0,color="#53616b",ls="--",lw=1.2)
        right.plot(b[selected],1000*speed[selected],color="#00746e",lw=2.4)
        x0,y0=compression(7/5,1/8)
        assert abs(y0-1027860/3045792371)<1e-12
        right.scatter([x0],[1000*y0],facecolor="white",edgecolor="#00746e",s=45,lw=1.8,zorder=3)
        right.annotate("Exact example",xy=(x0,1000*y0),xytext=(.272,1.55),fontsize=10,
                       color="#005d58",arrowprops={"arrowstyle":"-","color":"#00746e","lw":.9})
        right.set(xlim=(.255,.365),ylim=(-1.3,3.3),xticks=[.26,.28,.30,.32,.34,.36],yticks=[-1,0,1,2,3])
        right.set_title(r"Larger field at $\eta=1/8$",loc="left",fontsize=12,fontweight="bold")
        for ax in (left,right):
            ax.grid(axis="y",color="#dce3e5",lw=.8)
            ax.set_axisbelow(True)
            ax.set_xlabel(r"Magnetic bias $b=\lambda B^2/\rho$")
            ax.spines["left"].set_color("#9eabb1")
            ax.spines["bottom"].set_color("#9eabb1")
        fig.text(.085,.035,"Negative values give a nonreal compression speed. The vertical scales differ.",
                 fontsize=9.2,color="#43555e")
        fig.savefig(Path(__file__).with_name("axial-compression.png"),dpi=160)
        plt.close(fig)

if __name__=="__main__":
    draw()
