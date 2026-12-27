# P1 · What Should a Detector Record Before the Question Is Known? | 问题揭晓之前，探测器该记录什么？

*What a Reading Reveals Depends on What Else Could Have Produced It* | *一条读数能告诉我们什么，取决于还有哪些来源能产生它*

Chuanyang Liu · [PDF · 24 pages](P1_detector_before_question.pdf) · [Run the example](../../code/P1_Detector_Design/README.md) · [Python source](../../code/P1_Detector_Design/check.py)

> **This paper shows why a detector that passes all 21 standard pair tests can fall short when only the background frequencies change. | 本文解释了一个反常现象：探测器在 21 组位置对的标准测试中全部达标，只改变其他位置的命中频率，性能就可能跌破目标值。**

## What should a space probe keep? | 空间探测器该留下什么？

A probe registers a hit, transmits one short message and discards the exact location. Years later, researchers want to distinguish hits from two positions they once classified as background. Can the message still tell those positions apart?

Knowing how often each position was hit helps the reader interpret a noisy signal. But if two positions produce identical output distributions at every recorded setting, the message leaves their relative odds unchanged. The distinction has to survive the original encoding.

The designer publishes a schedule before learning the input frequencies or the question. A challenger can choose both in response to the schedule, but must do so before seeing which setting the detector draws for that trial. The reader knows the frequencies and the question, and receives the setting together with the noisy output (pp. 2–3, B1).

## The hardest question sets the performance guarantee | 最难回答的问题决定性能下限

Let $U$ be the input position and $Z$ the recorded setting and output. To compare two positions, give one a score of +1, the other −1 and every remaining position zero. Call this score $g(U)$. For any nonconstant score, the fraction of its variance explained by the record is

$$
F=\frac{\operatorname{Var}(\mathbb E[g(U)\mid Z])}{\operatorname{Var}(g(U))}.
$$

If $F=0$, the record does not improve the best squared-error forecast of the score. If $F=1$, it tells the reader the score exactly. The designer wants the largest possible minimum $F$ across the allowed input frequencies and questions. When each output has at most two likelihoods across messages, the search reduces to choosing the sizes of the groups of positions (Theorems 1–2).

## Changing other positions changes the score for the same pair | 只改变其他位置的频率，同一对位置的得分就会变化

Consider a wheel with seven positions. One setting opens positions 0, 1 and 3. Rotating that pattern gives seven settings. For any pair of positions, exactly one member is open in four settings. A second design chooses uniformly from all 35 ways to open three positions.

With symmetric bit error 1/3 and a minimum probability of 1/14 per position, both designs tie on the 21 standard pair tests. Now keep positions 0 and 1 at probability 1/14 each and change only the other five probabilities (Fig. 3, p. 7, B6).

| Background probabilities | Seven rotations: $F$ | All 35 triples: $F$ |
|---|---:|---:|
| Each of the five has probability 6/35 | 0.009100 | 0.009100 |
| Position 3 has probability 1/14; the other four have 11/56 each | 0.009075 | 0.009116 |

The gap is small, but it answers an exact question. The wheel falls below the target of $100/10989$. None of the wheel settings that separate positions 0 and 1 also opens position 3. The full schedule opens it in eight such settings. The two designs agree on how often a pair is separated and differ in which other positions are open at the same time.

**In this seven-position model, the optimal worst-case guarantee requires equal weight on all 35 triples. | 在这个七位置模型中，要让最坏情况下的性能达到最优，必须等概率采用全部 35 个三位置组合。**

## Group averages can conceal an indistinguishable pair | 分组平均值会掩盖无法区分的位置对

Even a balanced schedule can fail if calibration pools unlike positions. A group’s average error can match the specification while two individual positions give identical responses. Appendices B12–B13 explain why a calibration should check each position at each setting.

> **Key insight: To protect a comparison between two positions, check which other positions can produce the same reading. | 核心洞见：要保住区分两个位置的能力，还得查清哪些其他位置也会产生同一读数。**

## What the code checks | 代码复核范围

The [local script](../../code/P1_Detector_Design/check.py) checks all 21 standard pairs and computes the table entries as exact fractions before rounding. The original replication package is described on p. 12. P2 asks what remains when an auditor receives a compressed label instead of the full detector record.
