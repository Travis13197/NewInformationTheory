# P5 · Towards a Unified Theory of Information | 走向统一信息理论

*An Operational Framework Based on Arithmetic Tensor Geometry* | *基于算术张量几何的操作性框架*

Chuanyang Liu · [PDF · 77 pages](P5_towards_uti_atg.pdf) · [Run the example](../../code/P5_ATG/README.md) · [Python source](../../code/P5_ATG/check.py)

> **This paper shows why two observations that tell us nothing about a hidden choice can become essential when a third observation arrives. | 本文说明，前两次观测即使没有透露隐藏的选择，也可能在第三次观测到来时成为判断的关键。**

## What should a reader keep between observations? | 两次观测之间该保留什么？

An instrument records its best guess and discards how confident it was. For someone who needs only that guess, the shorter record looks adequate. What happens when new evidence arrives and the reader needs to revise the forecast?

The laboratory has one opportunity to write the record. Each future question can have its own decoder, but all the decoders must work from that same record. A design that works beautifully for one question can discard a distinction that matters for another.

P5 studies two ways to expose the loss. In one experiment, the reader scores the same prediction under different rules. In another, the reader keeps the scoring rule fixed and waits for more observations from the same source.

## Three archives tie on guessing accuracy but differ on forecast error | 三种档案的猜对率相同，预测精度却不同

A hidden choice determines which of two rules generates a sequence of letters. Each rule is equally likely. The sequence can favour the first rule, favour the second or leave them tied. An archivist can keep a separate label for ties or compress the conclusion to a single bit. Does the way the archivist resolves ties matter?

Table 2 (p. 12) gives the model predictions for three letters. The Brier gain measures the reduction in mean squared forecast error compared with always reporting 1/2. A larger gain indicates a more accurate probability forecast.

| How the archive handles a tie | Probability of a correct guess | Brier gain | Mutual information (bits) |
|---|---:|---:|---:|
| Keeps a separate tie label | 11/18 | 1/54 | 0.054469 |
| Resolves each tie by a fair coin toss | 11/18 | 1/81 | 0.035921 |
| Assigns every tie to the same side | 11/18 | 1/72 | 0.040656 |

**All three archives give the same chance of guessing correctly, 11/18. Keeping a separate tie label gives the most accurate probability forecasts. | 三种档案的猜对率都是 11/18。单独标出证据相当的情形，概率预测最准。**

Ties carry a specific message: the evidence favours neither side. A reader who knows a tie occurred can report 1/2. A forced guess conceals which trials justified that report.

## A fixed readout connects three measures of loss | 读出方式固定时，一条曲线联系三种损失

Theorem B (pp. 6–7) starts with a binary source $S$, a fixed classical readout $X$ and a compressed record $T$ made from $X$ alone. Both alphabets are finite. Change the prior probability of the positive label to $(1-u)/2$ and plot the drop $d(u)$ in the best guessing accuracy after compression.

The peak gives the smallest achievable worst-case error when trying to reconstruct the original readout distribution for both labels with one decoder. Error here is total variation, the largest probability discrepancy for any event. At equal prior probabilities, the increase in Brier risk $B$ and the loss of mutual information $J$ in bits are

$$
B=\frac12\int_{-1}^{1}d(u)\,du,\qquad
J=\frac{1}{\ln 2}\int_{-1}^{1}\frac{d(u)}{1-u^2}\,du.
$$

**The peak measures reconstruction error. Half the area gives the increase in Brier risk, and a weighted area gives the loss of mutual information. | 峰值衡量重建误差。曲线下面积的一半给出 Brier 风险的增量，加权面积给出互信息的损失。**

The same $J$ tells us how much extra work a controller needs to reset the source register if it sees only $T$ in place of $X$. For equal-energy logical states under reversible isothermal control, the difference in minimum mean work is $k_B T_{\mathrm{bath}}\ln 2\,J$, where $T_{\mathrm{bath}}$ is the bath temperature. Erasing the archive itself is a different task. P3 allows the optimal quantum measurement to change with the prior, which removes the fixed-readout assumption here.

## The same next letter can push forecasts in opposite directions | 同一个后续字母能让预测走向相反的方向

Theorem C illustrates why timing matters. If a reader wants one of two input bits and specifies which one in advance, two possible messages suffice. If the choice comes after storage, the encoder needs four possible messages to guarantee an exact answer. In the finite model with private randomness and no shared resource, the minimum message count is the smallest nonnegative rank among joint response tables with the required marginals. This rank counts how many intermediate messages a table needs.

Theorem D makes the timing problem concrete. Assign the probabilities 0, 1/3 and 2/3 to letters A, B and C in a randomly chosen order. The hidden choice is whether the permutation is even or odd, meaning whether it takes an even or odd number of swaps to obtain it. Both choices are equally likely. Pick an order uniformly within the chosen class and keep it fixed across draws.

For example, take (0, 1/3, 2/3) as the starting order. After **AA** or **CC**, the probability of an even permutation is still 1/2. Append **B** in both cases. It falls to 1/3 after **AAB** and rises to 2/3 after **CCB**. A reader who stored only the initial forecast cannot tell which update to make. The two probabilities follow by enumerating the six possible orders in the model on pp. 10–11 and in G.3.

> **Key insight: Two histories can give the same forecast today and opposite updates tomorrow. | 核心洞见：两段历史今天给出相同的预测，明天遇到同一条新证据，预测却会朝相反方向变化。**

## What the code checks | 代码复核范围

The [local script](../../code/P5_ATG/check.py) checks the guessing and Brier columns of Table 2. It enumerates sequences by letter count. The total variation distance between the two rules first becomes positive at length three for three letters (2/9) and at length six for four letters (5/324). Sections 6.2–6.3 ask what it costs to represent such distributions exactly or approximately. P6 takes that question to a network of readers.
