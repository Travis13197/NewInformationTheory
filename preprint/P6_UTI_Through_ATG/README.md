# P6 · Building a Unified Theory of Information through Arithmetic Tensor Geometry | 通过算术张量几何构建统一信息理论

*From Physical Interactions to Task-Dependent Information Measures* | *从物理相互作用到不同任务下的信息量*

Chuanyang Liu · [PDF · 131 pages](P6_building_uti_atg.pdf) · [Run the example](../../code/P6_UTI_ATG/README.md) · [Python source](../../code/P6_UTI_ATG/check.py)

> **This paper shows how a joint audit can require twice as much extra storage while the extra reference saves less work at reset. | 本文说明了为什么联合核验所需的额外存储量可以翻倍，新增参考在复位时节省的功却更少。**

## When can a replacement stand in for the original? | 什么时候可以安全地替换原始记录？

A laboratory sends a reading to a second site. The recipient can compare it with two reference bits from the original trial. If a replacement passes each check separately, is it safe to discard the original?

Let $A$ and $B$ be independent fair bits. Set $Y=1$ when they differ and $Y=0$ when they agree. Either bit alone is independent of $Y$. Together they determine it exactly. Flipping every $Y$ preserves both separate distributions and fails the joint check on every trial.

This example links the three parts of P6. The **Unified Theory of Information (UTI)** asks which physical distinctions survive. **Record-Response Theory (RRT)** specifies how to decide whether a replacement preserves them. **Arithmetic Tensor Geometry (ATG)** asks how much it costs to represent the required responses at separate sites under constraints on local operations and numerical precision.

## The permitted tests determine which readings can be exchanged | 允许做哪些检验，决定了哪些读数可以互换

For each possible reading $y$, list the probabilities of the outcomes of each reference test. Two readings belong to the same *response class* if all their lists agree. Write $T(y)$ for the label of that class. A blind replacement can use the original reading and independent randomness. It has no access to the sealed references.

Theorem R1 (p. 12) assumes finitely many readings, each with positive probability, and a fixed finite set of tests. A replacement $Z$ preserves the joint distribution of the reading and each registered reference exactly if and only if

$$
P_Z=P_Y,\qquad T(Z)=T(Y)\quad\text{almost surely}.
$$

**The replacement must preserve the overall distribution of readings and stay within the original reading’s response class on each trial. | 替代记录既要保持读数的总体分布，也要在每次试验中保留原读数所属的响应类别。**

For independent repetitions and a fixed memoryless set of tests, the limiting minimum message rate for one reader is the entropy $H(T(Y))$ in bits per reading. Here the total variation error of the whole visible block must tend to zero. A reader can recover a class label and draw a fresh reading from the conditional distribution within that class. Recovering the original reading itself would impose a stronger requirement.

R5 and R6 explain when an additional test splits a class. R7 (p. 105) extends the comparison across time: when do two finite machines produce the same distribution of observation sequences under every permitted control policy?

## Four readings explain why more storage can save less work | 四个读数解释了为什么存得更多，复位时反而省功更少

Give each of four readings probability 1/4. Conditional on any reading, each reference bit is fair. A separate check of either bit puts all readings in one class. A joint check can distinguish readings by their probability of disagreement, $c_y=\Pr(A\ne B\mid Y=y)$ (pp. 19–20).

| Design | Disagreement probabilities for the four readings | Extra bits per reading | Ideal work saved per reset, in bit equivalents |
|---|---|---:|---:|
| Two classes | 0, 0, 1, 1 | 1 | 1 |
| Four classes | 0.3, 0.4, 0.6, 0.7 | 2 | 0.073879 |

In the first design, agreement tells the controller that the reading belongs to the first pair. Disagreement identifies the second pair. In the second design, every reading allows both outcomes. Even after seeing the pair, the controller has only weak evidence about which reading occurred.

The archive rate counts how much information the reader needs to preserve the distinct probability laws. The reset calculation asks how much the controller learns from one pair of reference outcomes. Adding $B$ to $A$ reduces the uncertainty about $Y$ by $I(Y;B\mid A)$ bits. Under reversible isothermal control of an equal-energy register, **one bit equivalent** of ideal work is $k_B T_{\mathrm{bath}}\ln 2$, where $k_B$ is Boltzmann’s constant and $T_{\mathrm{bath}}$ is the absolute temperature. This is a comparison of minimum mean work for the same target register.

**The extra rate rises from 1 to 2 bits per reading, while the ideal reset saving falls from 1 to about 0.074 bit equivalents. | 每次读数需额外存储的信息从 1 比特增至 2 比特，理想复位节省的功却从 1 降至约 0.074 比特当量。**

## Sending a reading and representing its probability law have different costs | 传送读数与表示其概率律的成本不同

Place the writer and two readers at the corners of a triangle with unit sides. They share no random seed. For the two designs above, R8 (p. 85) gives additional communication costs of 1 and 2 length-bits per reading. The corresponding increases in the cost of an unrestricted linear tensor representation are 1/2 and 1 length-bit.

Communication charges for how many bits travel along each link. The linear model charges for the logarithm of the dimension assigned to each link, weighted by its length. A compact tensor expression need not supply a protocol that delivers an actual reading. Neither calculation measures the energy dissipated by the apparatus.

## Which claims need further proof? | 哪些结论还需要补充证明？

**Theorem 3B depends on the external arithmetic hypothesis AT. The proof of Theorem 3I has two separate gaps. | 定理 3B 依赖外部算术假设 AT。定理 3I 的证明另有两处缺口。**

Theorem 3A concerns a specified linear network model. Theorem 3I (p. 83) limits the precision of the probabilities in the final stochastic map. Two steps in the argument need closer scrutiny:

- **Lower bound.** Two visible distributions can become arbitrarily close even when the original and replacement label strings always differ. The proof needs to count nearby strings.
- **Upper bound.** Rare inputs still occupy rows in the complete probability table. A construction must account for the cost of representing those rows.

These objections concern the proof. The proposed price formula remains a separate question.

> **Key insight: The archive must distinguish probability laws. The controller sees just one outcome drawn from the applicable law. | 核心洞见：档案要能区分不同的概率分布，控制器拿到的却只是其中一个分布产生的一次观测结果。**

## What the code checks | 代码复核范围

The [local script](../../code/P6_UTI_ATG/check.py) recomputes the two rows of the table and tests the lower-bound argument. In a binary example it flips one randomly chosen position per block. At length 1,024 the visible joint distributions have total variation distance about 0.01439 even though the label strings never match. The paper describes its separate v3.0 replication bundle on p. 114.
