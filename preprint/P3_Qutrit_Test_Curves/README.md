# P3 · What Survives in a Physical Record? | 物理记录中究竟保留了什么？

*An Exact Qutrit Test Curve Does Not Fix Single-Carrier Predictive Power* | *精确的三能级量子判别曲线无法唯一确定单载体预测能力*

Chuanyang Liu · [PDF · 17 pages](P3_qutrit_test_curves.pdf) · [Run the example](../../code/P3_Qutrit/README.md) · [Python source](../../code/P3_Qutrit/check.py)

> **This paper shows that two pairs of three-level quantum states can give identical guessing scores at every prior, yet support different levels of accuracy in a probability forecast. | 本文比较了两组三能级量子态，每组各有两个态。无论先验概率如何变化，两组的最优猜对率始终相同，单次测量能达到的概率预测精度却不同。**

## What does a score sheet leave out? | 成绩单漏掉了什么？

Two readers predict that a hidden label is positive. One gives it a 51% chance; the other gives it 99%. A score sheet that records only whether they guessed correctly gives them the same mark. A probability score treats those forecasts differently.

Now let a laboratory vary how frequently it prepares each of two labels. At each frequency, it chooses the quantum measurement that gives the highest probability of guessing correctly. If the laboratory archives that entire curve, does it have enough information to recover the best probability forecast?

P3 holds the curve fixed and asks which pairs of quantum states can produce it. For each compatible pair, the reader gets one fresh system, with the two labels equally likely. The reader can choose one measurement for that pair and report a probability for each outcome.

## The same guessing curve allows different forecast errors | 猜测曲线相同，预测误差仍可不同

Let $a$ and $b$ be the density matrices for the two labels, and let $t$ be the prior probability of the first label. The best guessing probability is $(1+u(t))/2$, where

$$
u(t)=\lVert ta-(1-t)b\rVert_1.
$$

The trace norm sums the singular values. A different measurement can give the optimum at each $t$. For the forecast, the reader instead chooses a single measurement to minimise the expected squared error. Call the resulting improvement over always reporting 1/2 the *Brier gain* $G$.

When the two states together occupy at most two dimensions, the full guessing curve determines $G$. Theorem 4 (pp. 5–6) shows how that conclusion changes for a three-level system, or *qutrit*. Set $s=2t-1$. For the following particular curve, the parameter $\xi$ shifts coherence between levels without changing any point on the curve:

$$
U_\star(s)=\frac{|s|+\sqrt{s^2+3}}{3},\qquad
G(\xi)=\frac18+\frac{\xi}{5},\qquad 0\leq\xi\leq\frac1{24}.
$$

**The gain ranges from 1/8 to 2/15. Even an exact copy of this curve leaves a worst-case estimation error of at least 1/240. | 增益从 1/8 到 2/15。即使精确知道整条曲线，仅凭它估计增益，最坏情况下的绝对误差仍至少为 1/240。**

The endpoints differ by 1/120. Reporting their midpoint, 31/240, halves that gap and achieves the smallest possible worst-case error. Repeating the same guessing tests cannot reduce it further (Fig. 3, Appendix C).

## A different measurement resolves the ambiguity | 改变测量方式可以消除歧义

The paper also studies scores for guessing whether a group contains an even or odd number of positive labels. For $k$ independent labels with the same prior, the expected signed score is $\eta u(t)^k$, where $\eta$ measures how reliably the score is recorded. A larger group suppresses a weak signal. Theorems 1–3 examine when these scores can still recover the Holevo information, a quantity that bounds what a measurement can reveal about the label.

The qutrit example calls for new data. A cyclic measurement on ordered blocks of four fresh carriers identifies the gain. Distinguishing the two complex-conjugate branches inside this family requires six carriers per block. The labels are public and all carriers in a block share one unknown random change of basis. A new basis is drawn independently for each block. The block size and the number of repetitions are separate requirements.

> **Key insight: More precise scores cannot recover a distinction that every score discards. A new observable can. | 核心洞见：所有得分都遗漏的差异，靠提高得分精度也找不回来。换一种观测量却能识别它。**

## Reading note: the sign matters | 核读提示：正负号会影响估计结果

**The proposed linear estimator uses the signed sample mean. | 建议修正后的线性估计式保留样本均值的正负号。** For the four-carrier setting on pp. 6 and 15, write $\bar Y_2$ for the mean of the signed outcomes. With known visibility $\eta>0$ and zero offset, the corrected expression is

$$
\widehat G=\frac{41}{360}+\frac{9\bar Y_2}{20\eta}.
$$

Taking the absolute value of the mean folds negative fluctuations upwards. In the two-setting estimator, a shared offset cancels from the difference of means. Its variance still depends on the shifted binary means and any covariance. The formula describes that estimator; a lower bound for all estimators requires a separate argument. On p. 10, a calculation conditional on group assignment must use the signal actually assigned to each group before averaging over assignments. These notes leave the PDF unchanged.

## What the code checks | 代码复核范围

The [local script](../../code/P3_Qutrit/check.py) compares the two endpoints at 1,001 priors and computes both gains from the state matrices. Appendix C gives the analytic argument for all priors. P4 asks what a reader can learn from information disclosed after the measurement.
