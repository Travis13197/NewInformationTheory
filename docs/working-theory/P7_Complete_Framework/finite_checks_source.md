# 第六编｜独立计算、有限例证与反例检查

[返回总纲](../../unified-theory-roadmap.md)　·　统一信息理论构建稿　/　6　/　理论候选与可复核推导

**可复算范围**：以下完整 Python 程序在本工作区运行，NumPy 2.4.3、SciPy 1.17.1。代码块可直接保存为 UTF-8 的 Python 文件，使用安装了 NumPy 和 SciPy 的 Python 3 运行。所有输入在源码内，无网络或数据依赖。输出为本次运行结果。与实测有关的原文页、实验条件及误差限制在 [实测复核与整体验证协议](validation_protocol.md)；其余为解析例和合成检查。

## 1. 验证的对象与不能验证的对象

- 公开单铯原子实验计数、反馈阱渐近功与纳米磁体耗散是**文献汇总数据**。精确二项区间另假定每个制备条件内独立、稳定；不验证独立性。
- 2,200 个随机二元参考例，测试 [统一生成函数与信息编码定理](../../unified-theory-roadmap.md) 的暴露量、二次预测和对数预测界；对称族检查尖锐性。程序用中位数公式计算暴露量，不将其当作独立测量。另见[上次的 50 组运输 LP](../../verification-report.md)。
- 三角形有限例枚举所有 250 个边指标，检查成功事件是否只留下正确坐标；坏对照加入三项等差后出现 20 个错误拼合。它验证 [ATG渐近谱与物理成功代价](../../unified-theory-roadmap.md) 里的计算基选择，不验证相干性、光学损耗和真实 EPR 源。
- 64 行有限核包括每条后备行，精确分数检查随机性、网格与整个可见审计误差。小块故意选得很短，后备质量达 5/9，**不是高保真实验**，不能用三字母结果声称渐近定理已经通过实测。单翻转是 P6 原推理的反例。非均匀标签的有限名单检验只枚举计算基权重，制备和复位的 zJ 数值用于核对 J-W 单位，不是实测。价格表是 [有限精度记录与联合价格定理](../../unified-theory-roadmap.md) 的解析预言。
- 第 11 项对第四编 §9 的量子参考扩展，以非对易纯态对为基准，再检查 300 组随机混态。使用均匀名字和单旧类，保边缘核为双随机矩阵；凸函数在此多面体上的最大值可在置换上达到。故穷举小维置换可独立计算暴露量。
- 一切“测试通过”仅表示下列断言未被这些例子推翻。分支来源、物理合规性、一般证明及查新不能由这些断言替代。

## 2. 程序

```python
# Python 3 + numpy + scipy. Only the three published numerical inputs below are real observations.
from math import log, log2, sqrt, exp, ceil, prod
from itertools import product
from collections import defaultdict
from fractions import Fraction as F
import numpy as np
from scipy.stats import beta

def h(p):
    return -p*log2(p)-(1-p)*log2(1-p) if 0<p<1 else 0.

def H(w):return -sum(x*log2(x) for x in w if x>0)

def binary(p,a):
    # p=P(Y), a=P(X=1|Y); old label constant
    x=sorted(zip(a,p));z=0
    for m,q in x:
        z+=q
        if z>=.5:break
    mean=sum(t*q for t,q in x)
    om=2*sum(q*abs(t-m) for t,q in x)
    G=sum(q*(t-mean)**2 for t,q in x)
    g=h(mean)-sum(q*h(t) for t,q in x)
    label=defaultdict(float)
    for t,q in x:label[t]+=q
    s=H(label.values())
    assert G+1e-12>=om*om/4 and 1-h((1-om)/2)<=g+1e-12 and g<=s+1e-12
    return np.array([om,G,g,s])

# (1) Chow, Little & Jau, Fig.4 v3. Balanced preparations. No correction for SPAM.
def readout(e,f):
    # true bright and true dark, columns bright and dark
    p=np.array([[1-e,e],[f,1-f]])*.5
    q=p.sum(0);post=p[0]/q
    om,G,I,s=binary(q,post)
    return np.array([1-e-f,(e+f)/2,.25-G,G,I,om,1-h((1-om)/2),s])
N=100000;e=107/N;f=64/N
np.set_printoptions(precision=10,suppress=True)
print('Cs: TV,hard MSE,posterior MSE,G,I,Omega,lower,s')
print(readout(e,f))
# CP simultaneous two-binomial confidence rectangle: coordinate tail error .0125
ci=[(beta.ppf(.0125,x,N-x+1),beta.ppf(.9875,x+1,N-x)) for x in (107,64)]
lo,hi=ci[0];lj,hj=ci[1]
print('Cs: simultaneous CP rectangle',np.array(ci))
print('Cs: TV interval',1-hi-hj,1-lo-lj)
# I=h((1-e+f)/2)-(h(e)+h(f))/2. Bound terms separately.
rmin=(1-hi+lj)/2;rmax=(1-lo+hj)/2
print('Cs: I outer interval',min(h(rmin),h(rmax))-(h(hi)+h(hj))/2,1-(h(lo)+h(lj))/2)
# (2) Jun et al. extrapolated work in kT; (3) Hong et al. 300 K result in zJ
print('trap: diff from ideal in stated error units',(.71-log(2))/.03,.05/.03)
print('trap: contrast (assuming independent fit errors)',.71-.05,sqrt(2)*.03)
kT=1.380649e-23*300*1e21
print('magnet 300K: kT, kTln2(zJ), measured/kT, error/kT, difference/error',kT,kT*log(2),6.09/kT,1.43/kT,(6.09-kT*log(2))/1.43)

# Model checks, not raw data. (4) nonlinear sharp bound and conditional versions by averaging
rng=np.random.default_rng(20261225)
for m in range(2,13):
    for k in range(200):
        p=rng.dirichlet(np.ones(m));a=rng.integers(0,21,m)/20 if k%2 else rng.random(m)
        binary(p,a)
print('random binary reference checks:',2200)
for x in (.5,.25,.01,0.):
    om,G,g,s=binary([.5,.5],[x,1-x]);assert abs(g-1+h((1-om)/2))<1e-12
    print('BSC: error,Omega,G,g,s,Delta E,Delta L',x,om,G,g,s,s/2,s/2)

# (5) Test every wire assignment, including failed ones. q=5, AP-free F={0,1}
def tri(q,S,J):
    rows=[(t,(t+s)%q,(t+2*s)%q) for t in range(q) for s in S]
    OA={(a,b):i for i,(a,b,c) in enumerate(rows)}
    OB={(a,c):i for i,(a,b,c) in enumerate(rows)}
    AB={(b,c):i for i,(a,b,c) in enumerate(rows)}
    assert len(OA)==len(OB)==len(AB)==len(rows)
    out=[]
    for a,b,c,j in product(range(q),range(q),range(q),range(J)):
        if (a,b) in OA and (a,c) in OB and (b,c) in AB:
            out.append((OA[a,b],OB[a,c],AB[b,c],j))
    bad=sum(not i==k==l for i,k,l,j in out)
    print('triangle: F,total,success,bad,p',S,q**3*J,len(out),bad,len(out)/(q**3*J))
    return len(out),bad
assert tri(5,[0,1],2)==(20,0)
assert tri(5,[0,1,2],2)[1]>0
print('log costs for q=5,M=10,J=2:',log2(250),1.5*log2(10)+1)

# (6) Entire finite stochastic grid kernel as a list of joint diagonal outcomes. Off-diagonal =0.
# Y=(T,N), T fair, nuisance N~Bernoulli(1/3), blocklength=3. Keep N weights 1,2.
n=3;J=2;u=range(2);allwords=list(product(u,repeat=n));groups=defaultdict(list);P={}
for t,r in product(allwords,repeat=2):
    y=(t,r);k=sum(r);P[y]=F(1,2**n)*F(1,3)**k*F(2,3)**(n-k)
    if k in [1,2]:groups[t,k].append(y)
assert sum(P.values())==1
K={};ng=0
for a in groups.values():
    for i in range(0,len(a)-J+1,J):
        g=a[i:i+J];ng+=1
        for y in g:K[y]={z:F(1,J) for z in g}
fallback=set(P)-set(K);f0=sum(P[y] for y in fallback);z0=(allwords[0],allwords[0])
for y in fallback:K[y]={z0:F(1)}
ideal=defaultdict(F);actual=defaultdict(F)
for y in P:
    ideal[y[0],y]+=P[y]
    assert sum(K[y].values())==1
    for z,w in K[y].items():
        assert w>=0 and (w*J).denominator==1
        actual[y[0],z]+=P[y]*w
err=sum(abs(ideal[k]-actual[k]) for k in set(ideal)|set(actual))/2
assert err<=f0
print('grid: rows,groups,exceptional rows,mass,TV',len(K),ng,len(fallback),f0,err)
# (7) Finite n counterexample to matching entire label strings: one randomly flipped position
from scipy.stats import binom
for m in [16,64,256,1024]:
    r=.25;k=np.arange(m+1);lr=(k/m)*(1-r)/r+(1-k/m)*r/(1-r)
    tv=binom.pmf(k,m,r)@abs(lr-1)/2
    assert tv<=abs(1-2*r)/(2*sqrt(m*r*(1-r)))
    print('one flip: n, Pr(exact), TV',m,0,tv)
# (8) Physical record dynamics and joint price examples; predictions only.
for r in [0,.5,1,1.5,2]:
    print('r, (L,E) for t=0,1,2',r,[(2+(2-min(r,2-t))/2,(2-min(r,2-t))/2) for t in range(3)])
print('Hoeffding single bin halfwidth .01, alpha .05:',ceil(log(40)/(.0002)))
# (9) Non-uniform input names. Verify the finite Finner list bound independently from asymptotic notation.
# The three edges share independent uniform values. Project with the q=5 AP-free pattern.
# Give each of the 10 group labels a different deterministic O-local retention probability.
q=5;Fset=(0,1);J=2;M=q*len(Fset)
tab=[(t,(t+s)%q,(t+2*s)%q) for t in range(q) for s in Fset]
maps=[{(r[i],r[j]):k for k,r in enumerate(tab)} for i,j in ((0,1),(0,2),(1,2))]
alpha=np.arange(1,M+1)/M
accepted=np.zeros((M,M,J))
for a,b,c,j in product(range(q),range(q),range(q),range(J)):
    i,k,l=[x.get(y) for x,y in zip(maps,((a,b),(a,c),(b,c)))]
    if None not in (i,k,l):
        assert i==k==l
        accepted[i,k,j]+=alpha[i]/(q**3*J)
pacc=accepted.sum();rz=accepted.sum(axis=0).ravel()/pacc
assert abs(pacc-alpha.sum()/q**3)<1e-13
assert np.allclose(rz,np.repeat(alpha/alpha.sum()/J,J))
upper=sqrt(J)/(sum(rz**(2/3))**1.5)
assert pacc<=upper+1e-12
print('nonuniform success, finite list upper:',pacc,upper)
# (10) Exact equality for the BSC family in the local thermodynamic bound, predicted zJ, not measured.
energy=kT*log(2)
for e in (.25,.49,.5):
    om,G,g,s=binary([.5,.5],[e,1-e]);assert 0<=g<=s+1e-14
    print('e, factory increment zJ, reset saving zJ:',e,s*energy,g*energy)
# (11) Quantum reference check. Uniform source, one old class, k<=5, no commutativity assumed.
# A convex trace-norm score on the doubly stochastic polytope is maximized on a permutation.
from itertools import permutations

def entropy(rho):
    return H(x for x in np.linalg.eigvalsh(rho) if x>1e-14)

def qcheck(states):
    k=len(states);dim=len(states[0]);avg=sum(states)/k
    g=entropy(avg)-sum(entropy(x) for x in states)/k
    gap=[[sum(abs(np.linalg.eigvalsh(x-y)))/2 for y in states] for x in states]
    om=max(sum(gap[i][j] for i,j in enumerate(p))/k for p in permutations(range(k)))
    v=sum(np.linalg.norm(x-avg,'fro')**2 for x in states)/k
    lower=1-h((1-min(1,om))/2)
    assert lower<=g+1e-11 and g<=log2(k)+1e-11 and om**2<=dim*v+1e-11
    return om,lower,g
print('qubit noncommuting pair:',np.array(qcheck([np.diag([1.,0.]),np.ones((2,2))/2])))
for d in (2,3,4):
    for k in (2,3,4,5):
        for rep in range(25):
            states=[]
            for i in range(k):
                X=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
                R=X@X.conj().T;states.append(R/R.trace())
            qcheck(states)
print('quantum reference mixtures tested:',300)
print('All assertions passed.')
```

## 3. 实际输出

```text
Cs: TV,hard MSE,posterior MSE,G,I,Omega,lower,s
[0.99829      0.000855     0.0008542229 0.2491457771 0.9900923654
 0.9978609198 0.9879027347 0.9999998666]
Cs: simultaneous CP rectangle [[0.0008517566 0.0013260477]
 [0.0004742719 0.000843865 ]]
Cs: TV interval 0.9978300872610105 0.9986739715502646
Cs: I outer interval 0.9877892664687077 0.9920825645970672
trap: diff from ideal in stated error units 0.5617606480018227 1.6666666666666667
trap: contrast (assuming independent fit errors) 0.6599999999999999 0.042426406871192854
magnet 300K: kT, kTln2(zJ), measured/kT, error/kT, difference/error 4.141947 2.8709788850787237 1.4703230147561037 0.34524826126456953 2.251063716728165
random binary reference checks: 2200
BSC: error,Omega,G,g,s,Delta E,Delta L 0.5 0.0 0.0 0.0 -0.0 -0.0 -0.0
BSC: error,Omega,G,g,s,Delta E,Delta L 0.25 0.5 0.0625 0.18872187554086717 1.0 0.5 0.5
BSC: error,Omega,G,g,s,Delta E,Delta L 0.01 0.98 0.24009999999999998 0.9192068641040888 1.0 0.5 0.5
BSC: error,Omega,G,g,s,Delta E,Delta L 0.0 1.0 0.25 1.0 1.0 0.5 0.5
triangle: F,total,success,bad,p [0, 1] 250 20 0 0.08
triangle: F,total,success,bad,p [0, 1, 2] 250 50 20 0.2
log costs for q=5,M=10,J=2: 7.965784284662087 5.9828921423310435
grid: rows,groups,exceptional rows,mass,TV 64 16 32 5/9 14/27
one flip: n, Pr(exact), TV 16 0 0.11259953258559105
one flip: n, Pr(exact), TV 64 0 0.05725841228665704
one flip: n, Pr(exact), TV 256 0 0.02875059550678515
one flip: n, Pr(exact), TV 1024 0 0.014390513889084525
r, (L,E) for t=0,1,2 0 [(3.0, 1.0), (3.0, 1.0), (3.0, 1.0)]
r, (L,E) for t=0,1,2 0.5 [(2.75, 0.75), (2.75, 0.75), (3.0, 1.0)]
r, (L,E) for t=0,1,2 1 [(2.5, 0.5), (2.5, 0.5), (3.0, 1.0)]
r, (L,E) for t=0,1,2 1.5 [(2.25, 0.25), (2.5, 0.5), (3.0, 1.0)]
r, (L,E) for t=0,1,2 2 [(2.0, 0.0), (2.5, 0.5), (3.0, 1.0)]
Hoeffding single bin halfwidth .01, alpha .05: 18445
nonuniform success, finite list upper: 0.044 0.3340357505008419
e, factory increment zJ, reset saving zJ: 0.25 2.8709788850787237 0.5418165198302844
e, factory increment zJ, reset saving zJ: 0.49 2.8709788850787237 0.0008284446347980927
e, factory increment zJ, reset saving zJ: 0.5 -0.0 0.0
qubit noncommuting pair: [0.7071067812 0.3991239633 0.6008760367]
quantum reference mixtures tested: 300
All assertions passed.
```

## 4. 下一次独立复核应该故意改坏什么

1. 让计分位的两枚报告硬币共用同一次随机数，二次评分就变成另一种损失。检查实验者能否发现。
2. 在二元参考程序里固定行中位数而非按类求中位数，常会破坏等号。若改成多值联合端口，不能随意叠加二元端口的最优耦合。
3. 三角形把一根边的随机源与另一根边预先关联。原证明对独立源的分解将不成立；错误由输入假设破坏而非新理论获胜。
4. 让所有偏置源的稀有输入保留恒等行，重新计算完整展平秩。TV 可以很小甚至为零，而完整表示价格增加。
5. 对真实装置保存逐轮序列与复位日志，用批间漂移或分层模型替代当前二项假设；若区间变宽，应以新模型结果为准。
