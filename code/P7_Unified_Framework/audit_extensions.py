# -*- coding: utf-8 -*-
"""Independent finite stress tests. No network or hardware access.
Run with Python 3.10+, NumPy, SciPy and Matplotlib. --fig produces Fig2_v2.png.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import sqrt, comb, log2, log, ceil
import sys
import numpy as np

def H(p):return -sum(t*log2(t) for t in p if t>0)
def h(x):return H([x,1-x])
def ff(x):return 1-h((1-x)/2)
def lower(w,s):
    b=min(1.,s)
    if w<=1e-13:return 0.,0.
    return w*w/(4*b),b*ff(min(w/b,1.))

def resp(probs,a):
    u=np.dot(probs,a); order=np.argsort(a)
    m=a[order[np.searchsorted(probs[order].cumsum(),.5)]]
    masses=[sum(probs[a==x]) for x in np.unique(a)]
    return np.array([2*probs@abs(a-m),probs@(a-u)**2,h(u)-probs@np.array([h(x) for x in a]),H(masses)])

def validate(x):
    w,g,l,s=x;lo,lg=lower(w,s);tol=1e-10
    assert w<=s+tol and g+tol>=lo and g<=w/2*(1-w/2)+tol
    assert lg<=l+tol and l<=min(s,h(w/2))+tol
rng=np.random.default_rng(71421)
for _ in range(2400):
    k=int(rng.integers(1,6));weights=rng.dirichlet(np.ones(k));ans=np.zeros(4)
    for t in weights:
        n=int(rng.integers(1,9));p=rng.dirichlet(np.ones(n));a=rng.integers(0,13,n)/12
        ans+=t*resp(p,a)
    validate(ans)
print('V: 2400 discrete multi-class stress tests passed')
for b in [.4,.5,.6,.8,1.]:
    x=b*resp(np.array([.5,.5]),np.array([.5-.2/b,.5+.2/b]));validate(x)
    assert np.allclose(x,[.4,*lower(.4,b),b]);print('omega,G,g,s at equality:',np.round(x,9))
# F: observation-effect closure, columns indexed by original 00,01,10,11 states.
S=np.eye(4)[[0,2,1,3]];E=np.diag([0.,0.,1.,1.]);Id=np.eye(4)
def growth(reset):
    R=np.ones((4,1))@Id[:1] if reset else Id
    rows=Id.sum(axis=0,keepdims=True);dims=[]
    for _ in range(6):
        Q=np.linalg.svd(rows,full_matrices=False);dim=np.linalg.matrix_rank(rows);dims.append(dim)
        if len(dims)>1 and dims[-2]==dim:break
        rows=Q[2][:dim];rows=np.vstack([rows,rows@S.T,rows@(E@R).T,rows@((Id-E)@R).T])  # pull back effects, not states
    return dims
assert growth(True)[-1]==3 and growth(False)[-1]==4
print('F: reset / reusable basis dimensions',growth(True),growth(False))
# E2: all integer transport tables. Exact optimum certified by interval arithmetic.
from math import isqrt
mass=np.array([8,7,5]);roots=[]
for i,j,k,l in product(range(9),range(8),range(8),range(8)):
    T=np.array([[i,j,8-i-j],[k,l,7-k-l],[8-i-k,7-j-l,i+j+k+l-10]])
    if np.min(T)<0:continue
    assert np.all(T.sum(0)==mass) and np.all(T.sum(1)==mass)
    row=[]
    for z in range(3):
        a,b=[int(T[t,z]) for t in range(3) if t!=z];row.append(a*a+a*b+b*b)
    roots.append(tuple(sorted(row)))
assert len(roots)==448
scale=10**20;lo=lambda t:sum(isqrt(v*scale**2) for v in t)
best=max(set(roots),key=lo);assert best==(25,37,57)
assert all(lo(t)+3<lo(best) for t in set(roots) if t!=best)
print('E2: table count, maximum roots, exposure, pair distance',len(roots),best,sqrt(3)/40*sum(sqrt(x) for x in best),sqrt(3)/2)
# E4: reverse quantile coupling for p=1/4 and overlap c=1/2.
for n in [1,2,4,8,16,32,64,128]:
    left=[comb(n,k)*3**(n-k) for k in range(n+1)];right=left.copy();i=0;j=n;cost=F(0);masssum=0
    while i<=n and j>=0:
        a=min(left[i],right[j]);assert i+j<=n
        cost+=F(a,4**n*2**(i+j));masssum+=a;left[i]-=a;right[j]-=a
        if not left[i]:i+=1
        if not right[j]:j-=1
    assert masssum==4**n and cost**2>=F(1,2**n)
    print('E4 n, A_n, exponent',n,'%.10g'%float(cost),'%.9f'%(-log2(float(cost))/n))
# J: O entropy and classical measurement entropy need not coincide.
weights=np.array([.15,.15,.35,.35]);K=np.kron(np.eye(2),np.ones((2,2))/2)
amp=np.sqrt(weights[:,None]*K);red=amp@amp.T
V=np.kron(np.eye(2),np.ones((2,1))/sqrt(2))
assert np.allclose(V.T@V,np.eye(2));assert np.allclose(amp,V@np.diag(np.sqrt([.3,.7]))@V.T)
assert np.isclose(H(weights)-H(np.linalg.eigvalsh(red).clip(0)),1.)
print('J: measurement entropy, quantum entropy on O:',H(weights),H(np.linalg.eigvalsh(red).clip(0)))
# J-A finite implementation: independent edge symbols; success flags local only.
rows=[(t,(t+s)%5,(t+2*s)%5) for t in range(5) for s in [0,1]]
A,B,C=[{(v[i],v[j]):k for k,v in enumerate(rows)} for i,j in ((0,1),(0,2),(1,2))]
external=np.zeros((10,2),int);inside=0
for i,j,k,s in product(range(5),range(5),range(5),range(2)):
    o=A.get((i,j));a=B.get((i,k));b=C.get((j,k))
    if o is not None and a is not None and b is not None:
        assert a==o==b;inside+=1
    for y in range(10):
        if o==y and a is not None and b is not None:
            assert y==a==b;external[y,s]+=1
assert np.all(external==1) and inside==20
print('J-A: internal and anchored success',inside/250,external.sum()/2500)
# Operator lemma: noncommuting F>=G, G<=b I. These test the local estimate only.
from numpy.linalg import eigh
real=lambda T: np.trace(T).real
def pos(d):
    M=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));T=M@M.conj().T
    return T/np.linalg.eigvalsh(T).max()
ratios=[]
for _ in range(500):
    d=4;b=10**rng.uniform(-5,-.4);G=b*pos(d);sig=pos(d);H0=pos(d)
    x=real(sig@G);D=H0*min(.2,x/(16.1*real(sig@H0)));F0=G+D
    l,U=eigh(b*np.eye(d)+F0);R=(U*(1/np.sqrt(l)))@U.conj().T
    val=real(sig@R@G@R);ratios.append(val*b/x)
assert min(ratios)>.125
print('J-A: local normalization lemma, trials and min b*y/x',len(ratios),min(ratios))
# U0: one old class, fair truth. Compare measured entropy cap H(A)
# against sharp simultaneous minima. The random cases permit ties.
from scipy.optimize import brentq
rng0=np.random.default_rng(80402)
def smallroot(s): return .5 if s>=1 else brentq(lambda z:h(z)-s,0.,.5,xtol=1e-14)
def U0(a,p):
    om,G,g,s=resp(p,a)
    assert abs(a@p-.5)<1e-10
    if om<1e-12:return
    z=smallroot(s)
    assert z>=om/(1+om)-2e-10
    r=(1-z)/z
    assert G+2e-10>=om**2*r/4
    assert g+2e-10>=(1-z)*ff(om)+z*ff(min(1.,om*r))
for k in range(1000):
    n=2+k%6;p=rng0.dirichlet(np.ones(n)*.6);u0=rng0.uniform(-1.,1.,n);u0-=p@u0
    a=.5+.5*rng0.random()*u0/np.max(np.abs(u0));U0(a,p)
for z in [2/7,1/3,.4,.5]:
    p=np.array([1-z,z]);a=np.array([.3,.5+.2*(1-z)/z]);res=resp(p,a)
    U0(a,p); assert np.allclose(res,[.4,.04*(1-z)/z,(1-z)*ff(.4)+z*ff(min(1.,.4*(1-z)/z)),h(z)])
    print('U0: z, Omega, G, g, entropy',z,res)
print('U0: 1000 random fair posterior laws; thresholds',.4,h(.2),h(2/7))
print('Finite checks passed; no global optimality, physical confirmation or priority inference.')
if '--fig' in sys.argv:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(1,2,figsize=(11,4.55),layout='constrained');fig.patch.set_facecolor('white')
    for a in ax:
        a.spines[['top','right']].set_visible(False);a.grid(color='#dce4e9',linewidth=.55);a.set_axisbelow(True)
    S=np.linspace(.4,1,250);fns=np.array([lower(.4,s) for s in S]);fns/=fns[-1]
    for i,c in enumerate(['#00796b','#bf4927']):ax[0].plot(S,fns[:,i],lw=2.6,color=c,label=['Brier gain','Log gain'][i])
    ax[0].set(xlabel='Additional archive budget S (bits)',ylabel='Minimum gain / unrestricted minimum',xlim=(.4,1),ylim=(.9,3.5));ax[0].legend(frameon=False)
    ax[0].set_title('a   Fixed exposure = 0.4',loc='left',weight='bold')
    r=np.linspace(0,2,201);u=np.maximum(1,2-r)
    ax[1].plot(r,u*.5,label='Internal generation',color='#086d8a',lw=2.6);ax[1].plot(r,u*1.5,label='External trial',color='#774179',lw=2.6)
    ax[1].axvline(1,ls=':',color='#757575');ax[1].set(xlabel='Net probability precision r (bits / reading)',ylabel='Success exponent (bits / reading)',xlim=(0,2),ylim=(.25,3.25));ax[1].legend(frameon=False)
    ax[1].set_title('b   Same kernel, different trial origin',loc='left',weight='bold')
    fig.savefig(Path(__file__).with_name('Fig2_v2.png'),dpi=190)
