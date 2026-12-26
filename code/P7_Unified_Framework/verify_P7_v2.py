# -*- coding: utf-8 -*-
"""P7: model checks, not laboratory data. Python >=3.10, numpy, scipy, matplotlib.
Run: python verify_P7_v2.py ; use --fig to recreate the two-panel research figure.
No network or private data. Output figure is written beside the script.
"""
from math import log,log2,sqrt,ceil
from pathlib import Path
import sys
import numpy as np
from scipy.stats import binom,norm
from scipy.optimize import brentq
from itertools import product,permutations

def h(x):return -x*log2(x)-(1-x)*log2(1-x) if 0<x<1 else 0.
def Rof(d):return 2-h(d)-d*log2(3)
def Dof(r):return .75 if r<=0 else 0. if r>=2 else brentq(lambda x:Rof(x)-r,0,.75)
def asym(k,r):return 2*norm.cdf(2*k*Dof(r)/3)-1
def tv_bin(n,p,q):
    # exact binomial TV via the likelihood-ratio crossing
    if abs(p-q)<1e-16:return 0.
    if q>p:p,q=q,p
    if p==1:return 1-q**n
    if q==0:return 1-(1-p)**n
    j=int(n*log((1-q)/(1-p))/log(p*(1-q)/(q*(1-p))))
    return binom.cdf(j,n,q)-binom.cdf(j,n,p)
S=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
V=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/sqrt(3)
I=np.eye(2); psi=np.array([1.,0.,0.,1.])/sqrt(2)
def trd(a):return np.abs(np.linalg.eigvalsh(a)).sum()/2
print('A. Bell-reference instrument. f, worst G, H(Y), chi, exposure, return shrinkage')
for f in (.5,.7,.9,.99,.9999,1.):
    b=4*f*(1-f);v=sqrt(b);states=[];ops=[];p=[]
    for a in V:
        E=(I+v*np.einsum('i,ijk->jk',a,S))/4
        d,U=np.linalg.eigh(E); K=(U*np.sqrt(d.clip(0)))@U.conj().T;ops.append(K)
        x=(np.kron(I,K)@psi).reshape(2,2);A=x@x.conj().T
        p.append(A.trace().real);states.append(A/A.trace())
        assert np.max(abs(states[-1]-2*E.T))<1e-12
    M=sum(K.conj().T@K for K in ops);assert np.allclose(M,I)
    fe=sum(abs(np.trace(K))**2 for K in ops)/4;assert abs(fe-f)<1e-7
    bloch=np.array([[np.trace(A@s).real for s in S] for A in states]);J=bloch.T@np.diag(p)@bloch
    assert np.allclose(J,b*I[0,0]*np.eye(3)/3)
    shrink=np.trace(S[1]@sum(K@S[1]@K.conj().T for K in ops)).real/2
    assert abs(shrink-(4*f-1)/3)<1e-7
    om=max(sum(trd(states[j]-states[k])/4 for j,k in enumerate(t)) for t in permutations(range(4)))
    assert abs(om-v*sqrt(2/3))<2e-8
    print('%.5f %.8f 2 %.8f %.8f %.8f'%(f,b/12,1-h((1-v)/2),om,shrink))
print('B. Critical signal k=2; R, D, limit, TV of ideal symmetric test kernel n=100,1000,10000')
for R in (0,.25,.5,1,1.5,2):
    d=Dof(R);vals=[]
    for n in (100,1000,10000):
        a=2/sqrt(n);val=tv_bin(n,(1+a)/2,(1+a*(1-4*d/3))/2);vals.append(val)
        if n==100:
            k=np.arange(n+1);p=(1+a)/2;q=(1+a*(1-4*d/3))/2
            assert abs(val-sum(abs(binom.pmf(k,n,p)-binom.pmf(k,n,q)))/2)<1e-12
    assert abs(vals[-1]-asym(2,R))<.002
    print(' '.join('%.7f'%v for v in (R,d,asym(2,R),*vals)))
# Exact two-copy test of trace distance vs commuting binomial formula after tetrahedral averaging.
for d in (0,.18,.4,.75):
    a=.57;rho=[(I+a*np.einsum('i,ijk->jk',x,S).T)/2 for x in V]
    alt=[sum(((1-d) if i==j else d/3)*x for j,x in enumerate(rho)) for i in range(4)]
    val=sum(trd(np.kron(rho[i],rho[j])-np.kron(alt[i],alt[j])) for i,j in product(range(4),repeat=2))/16
    assert abs(val-tv_bin(2,(1+a)/2,(1+a*(1-4*d/3))/2))<1e-12
print('C. Triangle enumerations: accepted, wrong labels')
for F in ((0,1),(0,1,2)):
    A=[(t,(t+s)%5,(t+2*s)%5) for t in range(5) for s in F]
    maps=[{(v[i],v[j]):k for k,v in enumerate(A)} for i,j in ((0,1),(0,2),(1,2))]
    out=[]
    for i,j,k,z in product(range(5),range(5),range(5),range(2)):
        ll=[u.get(x) for u,x in zip(maps,[(i,j),(i,k),(j,k)])]
        if None not in ll:out.append(ll)
    bad=sum(len(set(x))>1 for x in out);print(len(out),bad)
    assert (len(out),bad)==((20,0) if len(F)==2 else (50,20))
print('D. Four names: Omega,G,g,s')
for a in ([.3,.3,.7,.7],[.2,.4,.6,.8]):
    w=max(sum(abs(a[j]-a[k])/4 for j,k in enumerate(t)) for t in permutations(range(4)))
    assert abs(w-.4)<1e-12;print(w,np.var(a),1-np.mean([h(x) for x in a]),log2(len(set(a))))
print('E. k=2: critical audit error at zero rate, and limiting total Holevo bits')
print(asym(2,0),2/log(2))
print('F. Limiting joint prices for uniform tetra. f=.9: H=t=2. unit triangle, edge factory zJ at 300K')
print(3.,1.,6*1.380649e-23*300*1e21*log(2))
# G. Nearest-codebook test, distinct from the iid comparison kernel above.
# Conditional on Hamming distance k, let S count positive outcomes on the
# reference, measured along the reported tetrahedron directions.
from itertools import combinations
from scipy.optimize import linprog

def count_law(n,k,v):
    a=binom.pmf(np.arange(n-k+1),n-k,(1+v)/2)
    b=binom.pmf(np.arange(k+1),k,(1-v/3)/2)
    return np.convolve(a,b)

def audit(n,v,dist):
    rows=np.array([count_law(n,k,v) for k in range(n+1)])
    assert np.allclose(rows.sum(axis=1),1)
    assert np.all(np.diff(rows.cumsum(1),axis=0)>-2e-12)
    law=dist@rows;target=rows[0]
    tv=abs(law-target).sum()/2
    gap=(law-target).cumsum().max()
    assert abs(tv-gap)<2e-11
    return tv,(law-target).cumsum()

def random_book(n,bits,v):
    # M=2**bits iid uniform reproduction words. Exact min-distance law.
    # Long blocks can require log-domain binomial tails, so use moderate n.
    cdf=binom.cdf(np.arange(n+1),n,.75)
    with np.errstate(divide='ignore'):
        tail=np.exp(np.exp2(float(bits))*np.log1p(-cdf))
    dist=-np.diff(np.r_[1.,tail]);assert abs(dist.sum()-1)<1e-9
    return audit(n,v,dist)[0]
print('G. n=2, v=0.6, finite minimax with free independent shared seed')
words=np.array(list(product(range(4),repeat=2)))
for M in [1,2,3,4,16]:
    Q=set()
    for cc in combinations(range(len(words)),M):
        D=np.sum(words[:,None,:]!=words[list(cc)][None,:,:],axis=2).min(axis=1)
        Q.add(tuple(np.bincount(D,minlength=3)))
    costs=np.array([audit(2,.6,np.array(q)/16)[1] for q in sorted(Q)])
    k=len(costs); LP=linprog(np.r_[np.zeros(k),1],A_ub=np.column_stack([costs.T,-np.ones(3)]),b_ub=np.zeros(3),A_eq=[np.r_[np.ones(k),0]],b_eq=[1],bounds=(0,None),method='highs')
    assert LP.success and LP.fun<=np.max(costs,axis=1).min()+1e-10
    if M==1: assert abs(LP.fun-tv_bin(2,.8,.5))<1e-10
    if M==16: assert abs(LP.fun)<1e-10
    print('M=%2d histograms=%2d optimum=%.9f'%(M,k,LP.fun))
print('H. Uniform iid random codebook (with replacement), R=1, kappa=2: n, TV, asymptotic limit')
for n in (16,64,256):
    print(n,'%.9f %.9f'%(random_book(n,n,2/sqrt(n)),asym(2,1)))
print('I. Uniform six names, fair reference: strict reversal of Brier and logarithmic values')
pa=np.array([.2,.2,.2,.8,.8,.8]);va=pa.var();ga=1-np.mean([h(x) for x in pa])
# Choose revelation mass 1/3 strictly between g_A and 4 G_A.
pb=np.array([0.,1.,.5,.5,.5,.5]);vb=pb.var();gb=1-np.mean([h(x) for x in pb])
assert va>vb and ga<gb
print('Order reversal: A G=%.8f g=%.8f; B G=%.8f g=%.8f'%(va,ga,vb,gb))

# J. Binary new-reference exposure: independent transport LP check.
def exposure_lp(q,a):
    q=np.asarray(q,float);a=np.asarray(a,float);m=len(q)
    Aeq=np.vstack((np.kron(np.eye(m),np.ones((1,m))),np.kron(np.ones((1,m)),np.eye(m))))
    best=0.0
    for sig in product((-1.,1.),repeat=m):
        c=(a[:,None]*np.asarray(sig)[None,:]).ravel()
        sol=linprog(-c,A_eq=Aeq,b_eq=np.r_[q,q],bounds=(0,None),method='highs')
        assert sol.success
        best=max(best,-sol.fun-np.dot(sig,q*a))
    order=np.argsort(a);cum=0.;med=a[order[-1]]
    for i in order:
        cum+=q[i]
        if cum>=.5:med=a[i];break
    return best,2*np.dot(q,np.abs(a-med))
print('J. binary exposure: LP versus weighted median')
print(exposure_lp([.1,.7,.2],[0,.5,1]))
rr=np.random.default_rng(1);err=[]
for m in range(2,8):
    for _ in range(40):
        q=rr.dirichlet(np.ones(m));a=rr.random(m)
        x,y=exposure_lp(q,a);err.append(abs(x-y))
assert max(err)<1e-8
print('LP exposure cases, maximum residual:',len(err),max(err))

# K. Finite-block lower bound from union of Hamming balls; shared-seed
# random codebook upper; a different object than the iid comparison kernel.
def weak_bracket(n,bits,v):
    cdf=binom.cdf(np.arange(n+1),n,.75)
    best=np.diff(np.r_[0.,np.minimum(1.,2.**bits*cdf)])
    return audit(n,v,best)[0],random_book(n,bits,v)
print('K. n, lower bound, randomized upper bound, limiting optimum (kappa=2, rate=1)')
for n in [16,64,256]:
    l,b=weak_bracket(n,n,2/sqrt(n));assert l<=b+1e-10
    print(n,'%.9f %.9f %.9f'%(l,b,asym(2,1)))
# L. A noncommuting tetrahedral audit: explicitly twirl an arbitrary length-2
# deterministic channel by the 12 proper vertex permutations per coordinate.
def parity(g):return sum(g[i]>g[j] for i in range(4) for j in range(i+1,4))%2
A4=[g for g in permutations(range(4)) if parity(g)==0]
assert len(A4)==12
allwords=np.array(list(product(range(4),repeat=2)))
K=np.zeros((16,16));C=allwords[[0,2,7,14]]
near=np.argmin((allwords[:,None,:]!=C[None,:,:]).sum(axis=2),axis=1)
K[np.arange(16),np.array([0,2,7,14])[near]]=1
hist=np.bincount((allwords!=C[near]).sum(axis=1),minlength=3)/16
KT=np.zeros_like(K)
for g,h0,swap in product(A4,A4,[0,1]):
    perm=np.array([(h0[j]*4+g[i] if swap else g[i]*4+h0[j]) for i,j in allwords]);KT[np.ix_(perm,perm)]+=K
KT/=288
assert np.allclose(KT.sum(0),1.)
v=.6;rho=[(I+v*np.einsum('i,ijk->jk',x,S).T)/2 for x in V]
ref=[np.kron(rho[i],rho[j]) for i,j in allwords]
traceval=sum(trd(sum(KT[y,z]*ref[y] for y in range(16))-ref[z]) for z in range(16))/16
countval=audit(2,v,hist)[0];assert abs(traceval-countval)<1.e-12
print('L. actual twirl vs count formula:',traceval,countval)
# M. Informationally distinct labels at fixed v, collapse at v=0.
for n in [64,256,1024,4096]:
    vals=[tv_bin(n,(1+n**(-a))/2,.5) for a in (.25,.5,.75)]
    print('M. n, no-archive distance at powers .25,.50,.75',n,np.round(vals,6))
# N. Independent sources with finite dyadic precision, P6-3I counterexample.
for m in [16,64,256,1024]:
    p=.25;k=np.arange(m+1);lr=k/m*(1-p)/p+(1-k/m)*p/(1-p)
    d=binom.pmf(k,m,p)@abs(lr-1)/2
    assert d<=abs(1-2*p)/(2*sqrt(m*p*(1-p)))
    print('N. one mismatch: m, exact equality probability, joint TV',m,0,round(d,9))

# O. Secondary calculations from published counts, NOT observations in this study.
from scipy.stats import beta as beta_distribution
N=100000; e=107/N; f=64/N; q=(1-e+f)/2
post=np.array([(1-e)/(2*q),e/(2*(1-q))]);w=np.array([q,1-q])
Iemp=h(q)-(h(e)+h(f))/2;Gemp=w@((post-.5)**2)
print('O. Cs: TV, empirical Brier risk, information (bits):',1-e-f,.25-Gemp,Iemp)
print('CP rectangle:',[(beta_distribution.ppf(.0125,x,N-x+1),beta_distribution.ppf(.9875,x+1,N-x)) for x in (107,64)])
print('Feedback trap: two fitted values and contrast kT:',.71,.05,.71-.05)
print('Nanomagnet: zJ per kT, kT ln2, observed/kT:',4.141947,4.141947*log(2),6.09/4.141947)
# P. Matched instruments: same distribution of 12 names, different effects,
# same covariance, signal, return map and Holevo, but different conditional-state alphabet.
print('P. 12 names: number of distinct rows, minimum gain, chi, exposure, label entropy')
for vertices,reps in [(V,3),(np.r_[np.eye(3),-np.eye(3)],2)]:
    a=.6; dirs=np.repeat(vertices,reps,axis=0); vectors=a*dirs; p=len(dirs)
    cov=vectors.T@vectors/p
    assert np.allclose(cov,np.eye(3)*a*a/3)
    ks=[]
    for b in vectors:
        eig,U=np.linalg.eigh((I+np.einsum('i,ijk->jk',b,S))/p)
        ks.append((U*np.sqrt(eig))@U.conj().T)
    dep=np.array([[np.trace(t@sum(k@s@k.conj().T for k in ks)).real/2 for s in S] for t in S])
    assert np.allclose(dep,np.eye(3)*(4*.9-1)/3)
    D=len(vertices);omega=max(sum(np.linalg.norm(vertices[i]-vertices[j]) for i,j in enumerate(perm))*a/(2*D) for perm in permutations(range(D)))
    print(D,np.linalg.eigvalsh(cov)[0]/4,1-h(.2),omega,log2(D))
    assert abs(omega-(a if D==6 else a*sqrt(2/3)))<1e-10
# Q. Confirm that a single-arm sum is the complete binary TV, not half of it.
Pi=np.array([[0.,0.,.1],[0.,.6,.1],[.1,.1,0.]])
a=np.array([0.,.5,1.]);q=Pi.sum(0);assert np.allclose(q,Pi.sum(1))
real=np.vstack([a@Pi,(1-a)@Pi]);baseline=np.vstack([a*q,(1-a)*q])
assert np.allclose(.5*abs(real-baseline).sum(),abs(a@Pi-a*q).sum())
print('Q. Joint TV of the non-uniform example:',.5*abs(real-baseline).sum())
print('All finite checks passed. These are not hardware data or proofs of asymptotic optimality.')
if '--fig' in sys.argv:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(1,2,figsize=(10,4.35),layout='constrained');fig.patch.set_facecolor('white')
    for a in ax:
        a.spines[['top','right']].set_visible(False);a.set_axisbelow(True);a.grid(color='#dae3e8',lw=.5);a.tick_params(labelsize=9)
    R=np.linspace(0,2,300)
    for k,col in zip([.5,1,2,4],['#567186','#008474','#c4572a','#693c80']):ax[0].plot(R,[asym(k,r) for r in R],lw=2.2,color=col,label=r'$\kappa=$'+str(k))
    ax[0].set(xlim=(0,2),ylim=(0,1),xlabel='Message rate R (bits / reading)',ylabel='Limiting audit trace distance');ax[0].set_title('a   Weak tetrahedral records',loc='left',fontweight='bold');ax[0].legend(frameon=False,fontsize=9)
    for t,col in zip([0,1,2],['#567186','#008474','#c4572a']):
        z=np.maximum(t,2-R)/2;ax[1].plot(R,z,color=col,lw=2.4,label='t = '+str(t))
    ax[1].set(xlim=(0,2),ylim=(-.02,1.04),xlabel='Kernel precision r (bits / reading)',ylabel='Optimal success exponent');ax[1].set_title('b   Fixed audits, no communication',loc='left',fontweight='bold');ax[1].legend(frameon=False,fontsize=9)
    fig.savefig(Path(__file__).with_name('Fig1_v2.png'),dpi=205)
