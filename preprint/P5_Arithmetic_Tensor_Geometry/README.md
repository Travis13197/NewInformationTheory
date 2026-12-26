# P5 · Towards a Unified Theory of Information | 走向统一信息理论

*An Operational Framework Based on Arithmetic Tensor Geometry* | *基于算术张量几何的操作性框架*

Chuanyang Liu · [PDF · 77 pages](P5_towards_uti_atg.pdf) · [Code guide](../../code/P5_ATG/README.md) · [Python check](../../code/P5_ATG/check.py)

> **This paper shows why a record that answers today’s question perfectly can still be too small for tomorrow’s question. | 本文说明，即使一份记录能完整回答今天的问题，也未必足以回答明天的问题。**

## What must cross a time boundary? | 哪些内容必须留到下一时刻？

A detector can report a best guess and discard its confidence. If the next reader only needs that guess, the compression looks harmless. What if a second observation arrives and the reader now has to revise the forecast?

A record has to exist before that reader chooses a question. Separate experiments can each give an excellent answer while requiring incompatible ways of recording the source. The physical constraint is that the laboratory gets one chance to write.

P5 compares what the same record can support under alternative future uses. It varies the scoring rule for a fixed classical readout and then varies what a later observer can learn from a continuation of the same experiment. These comparisons connect P0’s sampling problem to the measurement constraints in P3 and P4.

## Three archives tie at guessing and differ at forecasting | 三种档案的猜对率相同，预测精度却不同

For a three-letter source, a word can favor either route or leave them tied. An archivist can retain all three possibilities, resolve a tie by tossing a fair coin, or always send a tie to the same side. Table 2 (p. 12) reports the consequences under equal route priors. The Brier gain measures the reduction in mean squared error against a blind probability forecast.

| How the archive treats ties | Correct guess | Brier gain | Mutual information (bit) |
|---|---:|---:|---:|
| Keeps a distinct tie label | 11/18 | 1/54 | 0.054469 |
| Splits ties equally | 11/18 | 1/81 | 0.035921 |
| Assigns all ties to one side | 11/18 | 1/72 | 0.040656 |

**All three readers guess correctly 11 times in 18 on average. The full record gives the most accurate probability forecasts. | 三种读法平均每 18 次都猜对 11 次。保留平局标记的完整记录给出的概率预测最准。**

## A fixed readout connects three measures of loss | 固定读出后，一条曲线联系三种损失

Theorem B (pp. 6–7) starts with a binary source $S$, a fixed finite classical readout $X$ and an archive $T$ made using $X$ alone. Vary the prior probability of the positive label as $(1-u)/2$. At each value, let $d(u)$ be the drop in optimal guessing success after compression. The peak gives the smallest worst-case reconstruction error over the two source labels, measured in total variation. At the fair prior, the Brier loss increase $B$ and mutual information loss $J$ in bits follow from two different areas:

$$
B=\frac12\int_{-1}^{1}d(u)\,du,\qquad
J=\frac{1}{\ln 2}\int_{-1}^{1}\frac{d(u)}{1-u^2}\,du.
$$

**The peak measures reconstruction error. The ordinary and weighted areas measure different losses in prediction. | 峰值衡量重建误差，普通面积与加权面积分别衡量不同的预测损失。**

The weighted area also sets the additional minimum mean work $k_B T_{\mathrm{bath}}\ln 2\,J$ for resetting the same degenerate source register when the controller sees the archive instead of the original readout, under reversible isothermal control. Erasing the archive itself is a separate operation. P3 changes the measurement at each prior, which removes the fixed-readout premise of this calculation.

## A prefix with no present evidence can still be indispensable | 眼下毫无证据的前缀仍可能不可删除

Theorem C asks for one encoder that can answer any one later request. With private randomness and no shared resource, the minimum number of classical messages is the smallest nonnegative rank among joint tables having the required answer distributions as marginals. For two input bits, answering one chosen bit exactly takes two messages if the index is known in advance and four if it arrives after storage.

Theorem D considers a hidden even or odd permutation of a probability vector. The same permutation governs all draws. With three letters, the two routes give identical laws for the first two draws, but their total variation distance reaches 2/9 on the third. With four letters the first difference appears on draw six and reaches 5/324. A prefix must survive whenever the same later observations would turn two prefixes into different forecasts (pp. 10–11, G.3).

> **Key insight: Before deleting a prefix, ask whether the same continuation would give different answers after two possible prefixes. | 核心洞见：删除前缀之前，要问同一段后续观测接在两个不同前缀之后，答案会不会不同。**

## What to check | 如何复核

The independent script checks the success and Brier columns of Table 2 and enumerates both small permutation examples. Sections 6.2–6.3 distinguish exact representation from approximation at finite precision. Arithmetic Tensor Geometry (ATG) prices a representation under specified rules. P6 applies that distinction to records shared across sites.
