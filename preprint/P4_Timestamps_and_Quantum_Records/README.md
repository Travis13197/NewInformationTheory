# P4 · What Can a Timestamp Recover from a Quantum Record? | 时间戳能从量子记录中恢复什么？

*A Timestamp Can Reverse the Meaning of a Reading, but It Cannot Restore a Lost Distinction* | *时间戳能反转读数的含义，却无法找回读出时丢失的差异*

Chuanyang Liu · [PDF · 37 pages](P4_timestamps_and_quantum_records.pdf) · [Run the example](../../code/P4_Timestamp/README.md) · [Python source](../../code/P4_Timestamp/check.py)

> **This paper shows why learning the time after a measurement can reverse a forecast at one angle and leave the reader completely uncertain at another. | 本文解释了为什么测量后才得知时间，在某个角度能让读者反转判断，换个角度却仍然毫无把握。**

## What does “right” tell us about a rotating spin? | 读数为“向右”时，自旋起初朝哪边？

A spin starts pointing left or right, then rotates. A horizontal detector reads “right.” If no time has elapsed, the reading favours an initial direction of right. If the spin has turned halfway around, it favours left.

After a quarter turn, both initial directions give this detector exactly the same distribution of readings. A timestamp explains why the result is ambiguous. The reader has already returned the carrier, so there is no opportunity to measure it along a better axis.

P4 compares asking for the elapsed time before measurement, learning it after returning the carrier and keeping the clock log closed. Both starting directions are equally likely, regardless of the elapsed time. The reader forecasts a flash whose probability depends on that initial direction. The score is the reduction in mean squared error relative to always reporting 1/2. The paper asks how much improvement a design guarantees at its **least favourable time** (pp. 3–5).

## A finer clock helps only if the detector preserves enough directions | 探测器保留了足够的方向信息，更精细的时钟才有用

Two counts matter. The detector can save one of $k$ possible outcomes. The clock reports one of $m$ time intervals. These are separate limits. In Theorem 2 the spin rotates uniformly through a half turn without decay. The comparison below uses the best worst-case gain when the exact time is known **before** measurement as the 100% benchmark. That benchmark must be positive (pp. 7–8, S10).

| Detector outcomes | Time information disclosed after measurement | Gain as a fraction of the benchmark |
|---|---|---:|
| 2 | Exact time | 0% |
| 3 | Which of 2 equal intervals | 25% |
| 3 | Which of 4 equal intervals | 42.68% |
| 3 | Exact time | 50% |

A two-outcome detector reads a single projection. At some point during a continuous half turn, the spin is perpendicular to that axis. Even perfect timing cannot remove the resulting blind spot. A three-outcome detector can cover both directions in the plane. For $k\geq3$ and $m\geq2$, the optimal fraction is $\cos^2[\pi/(2m)]/2$. Equal time intervals attain it.

**With three detector outcomes, dividing the time span into four intervals instead of two raises the guaranteed gain from 25% to about 42.7% of the advance-time benchmark. | 探测器有三种读出结果，时间区间在测量后才公布。将时间从两段细分为四段，最差时刻的增益由基准的 25% 提高到约 42.7%。**

## Equal scores can conceal different effects on the returned spin | 得分相同，归还的自旋状态却可能不同

The first reader must leave the carrier in a usable state. To define the required fidelity, imagine sending half of a maximally entangled pair through the instrument and testing whether the pair survives. Let $f$ be the lower bound on that survival probability, with $1/2\leq f\leq1$. The matrix $J$ describes how strongly the saved outcome responds to different directions. Theorem 1 gives exactly the allowed matrices for the specified anticommuting observables:

$$
J\succeq0,\qquad \operatorname{tr}J\leq4f(1-f),\qquad \operatorname{rank}J\leq k-1.
$$

The rank counts the independent directions the detector can distinguish. The trace measures their combined strength. Below the trace bound, instruments with the same outcome probabilities and the same fidelity can return different states to the next reader.

**In this model, $J$ uniquely determines the return channel averaged over outcomes exactly when its trace reaches the bound. | 在这个模型中，矩阵 $J$ 唯一确定平均返回信道的充要条件是它的迹达到上界。**

> **Key insight: A better clock can improve the forecast without changing the measurement or the returned spin. | 核心洞见：同一台仪器做同样的测量，交还同样的自旋，只提高时钟分辨率就能改善预测。**

## What the code checks | 代码复核范围

The [local script](../../code/P4_Timestamp/check.py) computes the clock ratios for three outcomes. It separately checks Table 1, where the spin amplitude halves: the absolute gain is 0.0054 with the exact time disclosed late and 0.0081 with advance timing. Figure 4 uses synthetic data at nine times. The optical experiment is a proposal. P5 asks which future tasks a single recording operation can support.
