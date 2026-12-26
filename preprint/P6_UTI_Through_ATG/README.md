# P6 · Building a Unified Theory of Information through Arithmetic Tensor Geometry | 通过算术张量几何构建统一信息理论

*From Physical Interactions to Task-Dependent Information Measures* | *从物理相互作用到依任务而定的信息量*

Chuanyang Liu · [PDF · 131 pages](P6_building_uti_atg.pdf) · [Code guide](../../code/P6_UTI_ATG/README.md) · [Python check](../../code/P6_UTI_ATG/check.py)

> **This paper compares two designs in which the extra archive rate doubles from one to two bits per reading while the ideal reset saving falls from one to about 0.07388 bit equivalents. | 本文比较了两种设计：每次读数的新增档案率从 1 比特增至 2 比特，理想复位节省却从 1 比特当量降至约 0.07388 比特当量。**

## When can a replacement stand in for the original? | 替代记录何时能代替原件？

A laboratory sends a reading to a second site. The recipient can check it against two sealed reference registers, first separately and later together. If a replacement passes the separate tests, can the laboratory safely discard the original reading?

For a simple example, let $A$ and $B$ be independent fair bits and let $Y$ record whether they differ. Either reference alone is independent of $Y$. The pair determines $Y$ exactly. Flipping the reading preserves every separate test and makes every joint parity check fail.

P6 calls the broader research programme Unified Theory of Information (UTI). Its finite mathematical core, Record-Response Theory (RRT), specifies what later readers can test. Arithmetic Tensor Geometry (ATG) asks how to represent the required responses at separated sites when local maps and numerical precision are constrained.

## The reference tests determine which readings can be exchanged | 参考检验决定哪些读数可以互换

Let $Y$ have a positive distribution on a finite alphabet. For each permitted reference test $j$, write down the conditional distribution of its outcome given $Y=y$. Group two readings together exactly when all those rows agree. The resulting label $T(y)$ describes the response class. A blind replacement $Z$ can use $Y$ and private randomness but cannot consult the protected references.

Theorem R1 (p. 12) gives a two-part criterion for exact preservation of every registered joint law:

$$
P_Z=P_Y,\qquad T(Z)=T(Y)\quad\text{almost surely}.
$$

**A replacement must preserve both the frequencies of the readings and the response class of each reading. | 替代记录既要保持读数的分布，也要保留每个读数所属的响应类别。**

With independent repetitions, a fixed finite memoryless test family and vanishing total variation error for the visible block, the infimum single-reader message rate is $H(T(Y))$ bits per reading. The reader can draw a new name within a class. Reproducing the original name on every trial would impose a stronger requirement. R5–R6 specify when a new test splits an old class. R7 (p. 105) asks whether two finite controlled machines agree on whole observation histories.

## Four readings separate archive size from reset savings | 四个读数揭示档案大小与复位节省的差别

Give four readings equal probability. Conditional on each reading, each reference bit is fair. Only the probability $c_y$ that the two references disagree changes. The old tests see one class. A joint test sees a different class for every distinct $c_y$ (pp. 19–20).

| Conditional disagreement probabilities | Additional archive rate (bit/reading) | Ideal reset saving in units of $k_B T_{\mathrm{bath}}\ln 2$ |
|---|---:|---:|
| 0, 0, 1, 1 | 1 | 1 |
| 0.3, 0.4, 0.6, 0.7 | 2 | 0.073879 |

The second design has four distinguishable probability rows. A single observed agreement or disagreement gives only weak evidence about which row produced it. The normalized saving is $I(Y;B\mid A)$ for resetting the reading register $Y$ with access to both reference samples instead of $A$ alone. These are two alternative joint designs under ideal reversible isothermal control.

**The archive must remember which probability law applies. The controller gets just one draw from that law. | 档案必须记住适用的是哪条概率律，控制器拿到的却只是从这条律中抽取的一次样本。**

## Communication and tensor representation carry different costs | 通信与张量表示的成本不同

With no shared seed on a unit triangle, R8 (p. 85) assigns the two designs additional communication costs of 1 and 2 length-bits. The corresponding unrestricted linear representation increments are 1/2 and 1 length-bit. The latter count distance-weighted logarithms of wire dimensions. A linear factorization need not give a protocol for delivering an actual input. Neither calculation measures energy dissipated by the apparatus.

**Proof status: Theorem 3B assumes the external arithmetic hypothesis AT. The proof of 3I on page 83 has two separate gaps. | 证明状态：定理 3B 依赖外部算术假设 AT。第 83 页定理 3I 的证明另有两处需要修补。** Theorem 3A concerns the specified local linear network. Theorem 3I instead puts a binary grid on the entries of the final stochastic kernel. Vanishing error in the visible joint law need not make two entire label strings equal. The lower bound needs a count of nearby strings. The upper bound must charge for representing exceptional input rows as well. These gaps concern the argument; they do not settle the proposed formula.

> **Key insight: To price a record, specify the reference tests, the task and the permitted implementation. Changing any one can change the answer. | 核心洞见：给记录定价前，要明确参考检验、具体任务和允许的实现方式。任一项改变都可能改变答案。**

## What to check | 如何复核

The independent script recomputes the four-reading example and tests a noisy binary reference with one random flip per block. At block length 1,024 the visible total variation distance is about 0.01439 although the two strings always differ. The paper describes a separate v3.0 bundle on p. 114. The local check covers these examples only.
