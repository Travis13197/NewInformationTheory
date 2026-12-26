# P1 · What Should a Detector Record Before the Question Is Known? | 问题揭晓之前，探测器该记录什么？

*What a Reading Reveals Depends on What Else Could Have Produced It* | *读数能告诉我们什么，取决于还有哪些来源能产生它*

Chuanyang Liu · [PDF · 24 pages](P1_detector_before_question.pdf) · [Code guide](../../code/P1_Detector_Design/README.md) · [Python check](../../code/P1_Detector_Design/check.py)

> **This paper shows why a detector can pass all 21 standard pair tests and still miss its design target when background frequencies change. | 本文解释了为什么探测器通过全部 21 项标准配对测试后，仍会因背景频率变化而达不到设计目标。**

## What should survive a short message? | 一条短消息应该保留什么？

A space probe registers a hit, sends a short message and discards the location. Years later, researchers ask whether the hit came from one of two positions they used to count as background. Can the stored message still distinguish them?

A detector can group many positions under the same message. Knowing how common each position was helps the reader interpret a noisy signal. But when two positions give identical output probabilities at every recorded setting, the signal leaves their relative odds unchanged.

The designer commits to a schedule before learning the population frequencies or the prediction target. The challenge can depend on the public design. The challenger must choose it before seeing the random setting for that trial. The reader learns both and sees the setting alongside the noisy output (pp. 2–3, B1).

## The weakest contrast determines the guarantee | 最难分辨的差异决定性能保证

Write $U$ for the input position and $Z$ for the setting together with the output. A contrast $g(U)$ can score one position as +1, a second as −1 and the rest as zero. For a nonconstant target, the fraction of its variance that the record explains is

$$
F=\frac{\operatorname{Var}(\mathbb E[g(U)\mid Z])}{\operatorname{Var}(g(U))}.
$$

Zero means the record leaves the best squared-error forecast unchanged; one means it determines the target. P1 chooses a design to maximize the smallest fraction over the allowed populations and targets. If each output has at most two likelihood levels across messages, the optimization reduces to a search over group sizes. That simplification depends on the readout channel (Theorems 1–2).

## The same pair scores differently when other positions become more common | 其他位置的频率变化会改变同一对位置的得分

The seven-position wheel opens positions 0, 1 and 3 and rotates this pattern through all seven shifts. Every pair falls on opposite sides of the cut four times. With a population floor of 1/14 per position and symmetric bit error 1/3, the wheel ties a schedule that samples uniformly from all 35 triples on each standard pair challenge (p. 7, Fig. 3, B6).

| Test of positions 0 and 1 | Seven rotations | All 35 triples |
|---|---:|---:|
| Standard: each other position has mass 6/35 | 100/10989 | 100/10989 |
| Changed: position 3 has mass 1/14, the other four have 11/56 each | 16/1763 | 560464/61484625 |

Positions 0 and 1 each keep probability 1/14. The difference comes from the other positions that can produce the same readout. None of the wheel settings that separate 0 and 1 includes position 3. The full schedule includes it in eight such settings. The setting label has its own storage cost.

**In this example the optimum over all allowed populations requires equal weight on all 35 triples. | 在这个七位置例子中，要对所有允许的输入分布达到最优保证，必须等概率使用全部 35 个三元组。**

> **Key insight: Count which third position accompanies each separated pair. Pair counts alone miss that dependence. | 核心洞见：要看一对位置被分开时还有哪个位置在场。只统计两两分离次数会漏掉这种依赖。**

## A group average can conceal a blind pair | 分组平均值会掩盖一对无法区分的位置

A second failure can arise even with a balanced schedule. Errors averaged within a group can look correct while two addresses give the same response. Check each address at each setting before relying on a group average (B12–B13). This advice concerns squared-error prediction with the logged setting available to the reader.

## What to check | 如何复核

The independent script checks the table with exact fractions and tests all 21 standard pairs. The paper describes a separate Python replication package on p. 12. The proposed detector application is a design example. P2 asks what happens when a later auditor sees only a compressed tag.
