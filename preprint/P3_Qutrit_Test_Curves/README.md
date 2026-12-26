# P3 · What Survives in a Physical Record? | 物理记录中究竟保留了什么？

*An Exact Qutrit Test Curve Does Not Fix Single-Carrier Predictive Power* | *精确的三能级量子判别曲线无法唯一确定单载体预测能力*

Chuanyang Liu · [PDF · 17 pages](P3_qutrit_test_curves.pdf) · [Code guide](../../code/P3_Qutrit/README.md) · [Python check](../../code/P3_Qutrit/check.py)

> **This paper exhibits three-level quantum preparations with identical optimal guessing curves but different best probability forecasts from one fresh carrier. | 本文构造了最优猜测曲线完全相同的三能级量子制备。用一个新载体预测标签概率时，它们能达到的最佳精度却不同。**

## What can a score sheet tell us? | 一张成绩单能告诉我们什么？

A referee records whether a reader guessed a hidden label correctly. The laboratory can change how often each label occurs and tune its measurement for every setting. If the archive stores the best success rate at every setting, can a new reader recover how confidently a single measurement can predict the label?

The distinction matters for probability forecasts. Reporting 51% and reporting 99% both predict the same winning label. A correct-or-incorrect score treats them alike. Squared loss also scores the confidence attached to the choice.

P3 fixes the entire guessing curve and asks which quantum preparations are compatible with it. Within that set it optimizes a second task: measure one fresh carrier, report a probability for an equally likely binary label and minimize the mean squared error.

## One exact curve admits a range of forecast gains | 同一条精确曲线对应一段预测增益区间

Let $a$ and $b$ be the two density matrices and $t$ the prior probability of the first label. The optimal guessing bias $u(t)=\lVert ta-(1-t)b\rVert_1$ equals twice the best success probability minus one. The norm sums the singular values. Each point permits a different measurement. A probability forecast uses one physical measurement, described by a positive operator-valued measure (POVM), and a report for each outcome.

When the joint support has dimension at most two, the full curve determines the best gain. Theorem 4 (pp. 5–6) gives a different answer for three levels, or a *qutrit*. With $s=2t-1$, the specific curve and the compatible gains satisfy

$$
U_\star(s)=\frac{|s|+\sqrt{s^2+3}}{3},\qquad G(\xi)=\frac18+\frac{\xi}{5},\qquad 0\leq\xi\leq\frac1{24}.
$$

Here $\xi$ changes how the preparation distributes coherence among the three levels. The gain $G$ measures the reduction in single-event Brier risk relative to a blind forecast. The midpoint 31/240 minimizes the largest absolute error for this curve (Fig. 3 and Appendix C).

**The best gain ranges from 1/8 to 2/15. Any estimate based on this curve alone has a worst-case absolute error of at least 1/240. | 最优增益从 1/8 到 2/15。仅凭这条曲线估计增益，最坏情况下的绝对误差至少为 1/240。**

**More repetitions can sharpen the same score without resolving this ambiguity. | 重复测量能提高同一得分的估计精度，却无法消除这里的歧义。**

## Ordered blocks reveal what the scores omit | 有序联合读出能识别成绩单遗漏的差异

The paper also studies archives of parity guesses. For a group of $k$ independent labels at prior $t$ and score visibility $\eta$, the expected signed score is $\eta u(t)^k$. Longer groups suppress weak signals. Theorems 1–3 analyze when the scores suffice to estimate equal-prior Holevo information and why a fixed finite menu of priors can leave an error floor.

For the qutrit family, fresh ordered blocks supply a different observation. A four-carrier cyclic measurement identifies the gain; distinguishing the two interior conjugate branches requires six slots in the paper’s model. Preparation labels are public. Each block shares one unknown random unitary, redrawn independently for the next block. The number of slots counts carriers in each block. Precision also depends on how many times the measurement is repeated.

> **Key insight: An archive of optimal decisions can omit the confidence available to a single measurement. | 核心洞见：即使档案收齐了最优判决，也会漏掉一次测量能给出的置信程度。**

## Reading note on the estimator | 估计式的核读提示

**Use the signed sample mean in the linear estimator. | 线性估计式应使用带符号的样本均值。** For the four-slot setting on pp. 6 and 15, the proposed correction is $\widehat G=41/360+9\bar Y_2/(20\eta)$ for known positive visibility and zero offset. Taking the absolute value of the sample mean introduces folding bias. A common shift in two binary response means cancels in their difference, but the variance still depends on the shifted means and any covariance. The variance describes the proposed estimator. On p. 10, a conditional calculation needs the actual signal allocated to each group before averaging over assignments. These are reading notes; the PDF is unchanged.

## What to check | 如何复核

The independent script compares the endpoints at 1,001 priors and computes both gains from the matrices. Appendix C gives the analytic argument for the full curve. P4 asks how late timing information changes the interpretation of a measurement already made.
