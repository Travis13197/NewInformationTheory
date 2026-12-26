# P4 · What Can a Timestamp Recover from a Quantum Record? | 时间戳能从量子记录中恢复什么？

*A Timestamp Can Reverse the Meaning of a Reading, but It Cannot Restore a Lost Distinction* | *时间戳能反转读数的含义，却无法恢复读出时丢失的差异*

Chuanyang Liu · [PDF · 37 pages](P4_timestamps_and_quantum_records.pdf) · [Code guide](../../code/P4_Timestamp/README.md) · [Python check](../../code/P4_Timestamp/check.py)

> **This paper shows when a late timestamp improves a forecast and when the original measurement has already erased the distinction from its classical output. | 本文说明了晚到的时间戳何时能改善预测，以及原测量何时已从经典输出中抹去了所需的差异。**

## When does a reading change meaning? | 同一个读数何时需要反过来理解？

A spin starts pointing left or right and then rotates. A horizontal detector reads “right.” If the spin has completed half a turn, the correct interpretation reverses. What if the spin was a quarter turn into its orbit when the detector fired?

At a quarter turn both starting signs give this detector the same distribution. Learning the time explains the ambiguity. The analyst has already returned the carrier and has only the saved classical outcome to work with.

P4 compares three protocols. The reader learns the age before choosing a measurement, learns it after returning the carrier, or never sees the clock log. The starting sign is fair and independent of age. The task is to predict a flash whose probability depends on that sign. The guarantee is the smallest expected reduction in squared error across the allowed ages (pp. 3–5).

## The detector and the clock have separate budgets | 探测器结果数与时钟标签数是两项独立预算

Let $k$ count the detector outcomes retained for decoding, including any setting label that the reader must store. Let $m$ count the deterministic time labels. For a uniform half turn without decay, Theorem 2 optimizes the clock intervals and compares each guarantee with the gain from knowing the exact time before measurement (pp. 7–8, S10).

| Saved outcomes | Timing at decoding | Fraction of exact advance-time gain |
|---|---|---:|
| 2 | Exact time arrives late | 0 |
| 3 | 2 equal intervals, late | 25% |
| 3 | 4 equal intervals, late | 42.68% |
| 3 | Exact time arrives late | 50% |

A binary detector reads one projection. During a continuous half turn the mark must cross a direction perpendicular to that projection. A three-outcome detector can cover the plane. For $k\geq3$ and $m\geq2$, equal intervals attain the fraction $\cos^2[\pi/(2m)]/2$. The same measurement works for the two clock resolutions in the table. Only the rule for interpreting the outcome changes.

**With three saved outcomes, increasing the number of late time labels from two to four raises the guarantee from 25% to about 42.7%. | 固定保存三种测量结果时，把晚到的时间标签从两个增至四个，最差时刻的增益占比从 25% 提高到约 42.7%。**

## The next reader receives a quantum state | 下一位读者拿到的是量子态

The first reader must also preserve the carrier. The paper tests this separately by passing half of a maximally entangled pair through the instrument. If the required entanglement fidelity is $f$ between 1/2 and 1, the matrix $J$ describing the measured directional responses obeys

$$
J\succeq0,\qquad \operatorname{tr}J\leq4f(1-f),\qquad \operatorname{rank}J\leq k-1.
$$

For the specified anticommuting observables, Theorem 1 gives both necessity and sufficiency. **The matrix fixes the return channel averaged over outcomes exactly when the trace reaches the bound. | 在该模型中，矩阵唯一确定平均返回信道的充要条件是它的迹达到上界。** Below that bound, two instruments can have the same effects and fidelity yet return different channels. The nine-age data in Fig. 4 are synthetic, and the optical test is proposed.

> **Key insight: A timestamp can change the forecast without changing the returned carrier. A reader who keeps the qubit until disclosure has a different task. | 核心洞见：时间戳可以改善预测而不改变归还的载体。若读者能保留量子比特直至时间揭晓，任务就变了。**

## What to check | 如何复核

The independent script checks the lossless clock ratios. It also checks the separate example in Table 1, where the amplitude halves and the late three-outcome gain is 0.0054 versus 0.0081 with advance timing. Those numbers are absolute gains in a damped model. P5 asks what one recording operation can preserve across several possible uses.
