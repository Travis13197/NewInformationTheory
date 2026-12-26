# -*- coding: utf-8 -*-
"""UTI 2.2. Finite consistency checks for Secs. 6.3, 6.7, 7.4 and Appendix D7.1, D9-D11, E5.1.
No source files, network access, private data or hardware required. Run without -O.
"""
import argparse
from itertools import product
from math import log2
from pathlib import Path
import numpy as np
from scipy.optimize import brentq


def entropy(masses):
    return -sum(float(v)*log2(float(v)) for v in masses if v > 0)


def h(x):
    assert -1e-10 <= x <= 1 + 1e-10
    x = min(1., max(0., x))
    return entropy((x, 1-x))


def inv(v):
    if v >= 1: return .5
    if v <= 0: return 0.
    return brentq(lambda x: h(x)-v, 0., .5, xtol=1e-14)


def cost(x, fair):
    return h(x/(1+x) if fair else x/2)


def floor(w, t, fair=False):
    """Minimum conditional label entropy for arbitrary finite designs."""
    if h(w) <= t + 2e-14: return w
    e = inv(t)
    a = 1-e
    return min(a*cost(w/a, fair), e + a*cost((w-e)/a, fair))


def breadth(S, t):
    if S >= 1: return 1.
    if S <= 0: return 0.
    return brentq(lambda x: floor(x,t)-S, 0., 1., xtol=1e-14)


def stats(p, a):
    p, a = np.asarray(p), np.asarray(a)
    assert abs(sum(p)-1)<1e-10 and min(p)>=-1e-12
    vals = np.unique(a)
    weights = [sum(p[a == x]) for x in vals]
    om = 2*min(p @ abs(a-x) for x in vals)
    # Maximum probability of disagreement, not the median exposure itself.
    cap = min(1., 2*(1-max(weights)))
    return np.array([om,entropy(weights),cap,p@((a-p@a)**2),h(p@a)-p@np.array([h(x) for x in a])])


def witness(x, fair):
    if x < 1e-14: return stats([1.],[.5])
    if fair:
        z=x/(1+x); a=[(1-x)/2,1.]
        assert abs((1-z)*a[0]+z-.5)<1e-12
    else:
        z=x/2; a=[0.,1.]
    return stats([1-z,z],a)


def construct(w,t,fair):
    if t>=h(w)-2e-14:
        return w*witness(1.,fair) + (1-w)*witness(0.,fair)
    e=inv(t); a=1-e
    cand=[a*witness((w-y)/a, fair)+e*witness(y/e if e else 0,fair) for y in (0.,e)]
    return min(cand, key=lambda c:c[1])


def check():
    n=0
    for fair,t,w in product((False,True),np.linspace(0,1,21),np.linspace(0,1,101)):
        v=construct(w,t,fair); lo=floor(w,t,fair)
        assert abs(w-v[0])<1e-10 and abs(v[1]-lo)<1e-10
        assert lo>=w-1e-10
        if h(w)>t+1e-8: assert lo>w+1e-12
        n+=1
    print('U1 witness and boundary grid:',n)
    # Independent discrete optimization over old-class weights and allocations.
    # For a fixed set of old weights and target, a minimum has at most one
    # fractional class. Enumerate the corners, not the two heavy-class branches.
    n=0
    for counts in product(range(1,9), repeat=3):
        if sum(counts)!=10: continue
        q=np.asarray(counts)/10.; t=entropy(q)
        for fair,w in product((False,True),np.linspace(.05,.95,19)):
            candidates=[]
            for i in range(3):
                other=[k for k in range(3) if k!=i]
                for bits in product((0.,1.),repeat=2):
                    y=q[other]@bits; r=(w-y)/q[i]
                    if -1e-12<=r<=1+1e-12:
                        candidates.append(y+q[i]*cost(max(0.,r),fair))
            assert min(candidates)>=floor(w,t,fair)-1e-10
            n+=1
    print('U1 fixed three-class corner comparisons:',n)
    rng=np.random.default_rng(17223); n=0
    for fair in (False,True):
        for _ in range(1200):
            q=rng.dirichlet(np.full(rng.integers(1,8),.23)); t=entropy(q)
            r=np.zeros(5)
            for qi in q:
                p=rng.dirichlet(np.full(rng.integers(2,9),.45)); a=rng.integers(0,17,len(p))/16.
                if fair:
                    # A constant vector stays constant: never scale roundoff to signal.
                    if np.ptp(a)==0: a.fill(.5)
                    else:
                        a-=p@a
                        a=.5+.5*a/max(abs(a))
                    assert abs(p@a-.5)<1e-9
                r+=qi*stats(p,a)
            w,s,cap,G,g=r; assert s+2e-9>=floor(w,t,fair)
            assert s+2e-9>=floor(cap,t,False)
            b=breadth(s,t);assert cap<=b+2e-9
            if b>1e-10:
                assert G+2e-9>=w*w/(4*b)
                assert g+2e-9>=b*(1-h((1-min(1.,w/b))/2))
            n+=1
    print('U1 and U2 random posterior comparisons:',n)
    t=h(.1); w=.4; S=.75; b=breadth(S,t)
    print('w, t, S, unrestricted-prior floor, classwise-fair floor:',w,t,S,floor(w,t),floor(w,t,True))
    print('U2 effective breadth, G and g lower bounds:',b,w*w/(4*b),b*(1-h((1-w/b)/2)))
    assert abs(floor(w,t)-.6850201794835189)<1e-10
    assert abs(floor(w,t,True)-.8014424761975423)<1e-10
    assert floor(w,t)<S<floor(w,t,True)
    exact_anchor_check()
    type_lp_check()
    probe_check()
    print('Finite checks passed. No assertion of global optimality from sampling.')


def probe_check():
    # Sec. 7.4: prescribed pulse, post-pulse dephasing and symmetric flip.
    theta=np.pi/6; e=.10; damping=.6/((1-2*e)*np.sin(2*theta))
    P=[]
    for sign in (-1,1):
        vec=np.array([np.cos(theta),sign*np.sin(theta)])
        rho=np.outer(vec,vec)*np.array([[1,damping],[damping,1]])
        raw=np.ones(2)@rho@np.ones(2)/2
        P.append(e+(1-2*e)*raw)
    joint=np.column_stack([1-np.array(P),P])/2
    q=joint.sum(0); posterior=joint[1]/q
    w,s,cap,G,g=stats(q,posterior)
    assert np.allclose([w,s,cap,G,g],[.6,1.,1.,.09,1-h(.2)])
    assert np.isclose(abs(joint-joint[:,::-1]).sum()/2,w)
    print('Pulse to posterior: q, posterior, Omega, G, g, s:',q,posterior,w,G,g,s)
    for r in (0.,.5,1.,2.):
        u0=max(0.,1-r); u1=1.
        L=lambda u:1.+.5*u
        v=np.array([L(u1)-L(u0),(u1-u0)/2,1.5*(u1-u0),(2+u1)-(2+u0)])
        assert np.allclose(v,min(1.,r)*np.array([.5,.5,1.5,1.]))
        print('Probe r, geometric/internal/anchored/factory increments:',r,v)


def exact_anchor_check():
    """D7.1: local matrix inequality and weighted support formula only."""
    rng=np.random.default_rng(17224)
    ratios=[]
    for case in range(180):
        d=5
        def mat(): return rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        v=np.linalg.qr(mat())[0][:,:2]
        if case%2: v[-1,:]=0;v=np.linalg.qr(v)[0][:,:2]
        Q=np.eye(d)-v@v.conj().T
        B=mat();A=mat()
        if case%2: B[-1,:]=0;A[-1,:]=0
        def scaled(M):
            T=M@M.conj().T
            return T/np.linalg.eigvalsh(T).max()
        w=rng.uniform(.002,.96)
        G=w*scaled(A); E=(1-w)*scaled(Q@B); F=G+E
        sig=(v*np.array([.3,.7]))@v.conj().T
        assert abs(np.trace(sig@E))<2e-12 and np.linalg.norm(F@G-G@F)>1e-10
        x=np.trace(sig@G).real
        for tau in (.25,.01,1e-5):
            s,U=np.linalg.eigh(F+tau*np.eye(d))
            R=(U*(1/np.sqrt(s)))@U.conj().T
            y=np.trace(sig@R@G@R).real
            ratios.append((w+tau)*y/x)
    assert min(ratios)>=1-1e-9
    print('J-A0: local zero-leakage checks and minimum ratio:',len(ratios),min(ratios))
    def bound(r,w,D):return np.sqrt(D)*np.sum((r/w)**(2/3))**(-1.5)
    for m in (1,2,3,10):
        q=rng.dirichlet(np.ones(m))
        for J in (1,2,3):
            w=np.repeat(q,J); r=w/J
            assert np.isclose(bound(r,w,J),m**(-1.5))
    print('J-A0: M=10 upper vs local example:',10**(-1.5),.008)
    print('J-A0: biased exact vs vanishing TV exponents:',1.5,1.5*h(.1))
    # Exact identity locally verified for every external ID, independent of q.
    # One local OA coordinate carries y, the other two edge coordinates carry
    # the pair label (y,s); all parties apply only local filters.
    q=np.arange(1.,11.);q/=q.sum()
    conditional=np.full(10,1/125)
    p_total=float(q@conditional);q_success=q*conditional/p_total
    assert np.isclose(p_total,1/125) and np.allclose(q_success,q)
    print('J-A0: nonuniform input prior retained by equal per-ID local pass rate:',p_total,np.max(abs(q_success-q)))
    qmod=5; M=10
    edge_log=np.log2(qmod)
    geom_cost=3*edge_log
    p_exact_id=1/qmod**3
    assert p_exact_id <= M**(-1.5)
    print('J-A0: q=5, M=10, exact-ID pass probability, finite bound, edge cost:',p_exact_id,M**(-1.5),geom_cost)
    # The q=5, M=10 B-I selector itself is a row-level finite identity witness:
    # there is one accepted local triple per ID, 10/125 total for internal generation.
    rows=[(t,(t+s)%5,(t+2*s)%5) for t in range(5) for s in (0,1)]
    O,A,B=[{(v[i],v[j]):k for k,v in enumerate(rows)} for i,j in ((0,1),(0,2),(1,2))]
    ok_rows={y:0 for y in range(10)}
    for i,j,k in product(range(5),repeat=3):
        y=O.get((i,j));x=A.get((i,k));z=B.get((j,k))
        if y is not None and x==z==y:ok_rows[y]+=1
    assert len(set(ok_rows.values()))==1 and next(iter(ok_rows.values()))==1
    assert sum(ok_rows.values())==10
    print('J-A0: q=5 B-I selector rows per identity, total accepted, internal/exact-ID p:',set(ok_rows.values()),sum(ok_rows.values()),sum(ok_rows.values())/125,1/125)


def type_lp_check():
    """E5.1. Full word transport vs nested type transport for 3 pure states."""
    from scipy.optimize import linprog, linear_sum_assignment
    from scipy.sparse import eye, kron, vstack
    def transport(p, cost):
        d=len(p); row=np.ones((1,d))
        A=vstack((kron(eye(d),row),kron(row,eye(d))),format='csr')
        r=linprog(cost.ravel(),A_eq=A,b_eq=np.tile(p,2),bounds=(0,None),method='highs')
        assert r.success and np.max(abs(A@r.x-np.tile(p,2)))<1e-8
        return r.fun
    q=np.array([.5,.3,.2]);angle=np.array([.0,.47,1.03])
    overlap=np.cos(angle[:,None]-angle[None,:])**2
    for n in range(1,5):
        words=np.array(list(product(range(3),repeat=n)))
        prob=q[words].prod(1)
        C=overlap[words[:,None,:],words[None,:,:]].prod(2)
        full=transport(prob,C)
        groups={}
        for w,pr in zip(words,prob):
            a=tuple(sorted(w));groups[a]=groups.get(a,0.)+pr
        U=np.array(list(groups));N=len(U);K=np.zeros((N,N))
        for i,r in enumerate(U):
            for j,s in enumerate(U):
                mat=overlap[r[:,None],s[None,:]]
                I,J=linear_sum_assignment(np.log(mat))
                K[i,j]=mat[I,J].prod()
        small=transport(np.array(list(groups.values())),K)
        assert abs(full-small)<1e-8
        print('E5.1: n, words, types, A_n (full / type LP):',n,len(words),N,full,small)


def figure():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(1,2,figsize=(11.6,4.55),layout='constrained')
    for a in ax:
        a.spines[['right','top']].set_visible(False); a.set_axisbelow(True)
        a.grid(color='#dee5ea',lw=.6)
    w=.4;t=h(.1);S=.75
    ts=np.sort(np.append(np.linspace(0,1,501),[t,h(w)]))
    for fair,color,label in [(False,'#006d78','Free class priors'),(True,'#974721','Fair in each class')]:
        ax[0].plot(ts,[floor(w,u,fair) for u in ts],c=color,lw=2.5,label=label)
        ax[0].scatter([t],[floor(w,t,fair)],color=color,s=34,zorder=3)
    ax[0].axvline(t,ls=':',c='#58697a'); ax[0].axhline(S,c='#58697a',ls='--',label='Budget S = 0.75')
    ax[0].set(xlim=(0,1),ylim=(.36,.91),xlabel='Old-label entropy t (bits)',ylabel='Minimum added entropy (bits)')
    ax[0].set_title('a   Feasibility at exposure 0.4',loc='left',weight='bold')
    ax[0].legend(frameon=False,fontsize=9,loc='lower left')
    ss=np.linspace(0,1,501)
    ax[1].plot(ss,ss,ls='--',color='#58697a',label='Without old-label constraint')
    ax[1].plot(ss,[breadth(u,t) for u in ss],lw=2.5,color='#56499c',label='Old entropy = h(0.1)')
    b=breadth(S,t);ax[1].scatter([S],[b],color='#56499c',zorder=4)
    ax[1].annotate('(0.75, 0.47594)',xy=(S,b),xytext=(.46,.23),arrowprops={'arrowstyle':'->','color':'#56499c'})
    ax[1].set(xlim=(0,1),ylim=(0,1),xlabel='Additional entropy budget S (bits)',ylabel='Maximum disagreement bound')
    ax[1].legend(frameon=False,loc='upper left',fontsize=9)
    ax[1].set_title('b   A tighter bound on disagreement',loc='left',weight='bold')
    fig.savefig(Path(__file__).with_name('Fig3_v22.png'),dpi=180)
    plt.close(fig)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fig',action='store_true')
    args=parser.parse_args();check()
    if args.fig:figure()
