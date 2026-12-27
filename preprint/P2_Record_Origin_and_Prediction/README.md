# P2 · Can a Physical Record Distinguish a Measurement from a Simulation? | 物理记录能区分真实测量和模拟吗？

*A Record Can Preserve Evidence of Origin While Losing a Prediction* | *记录可以保留来源证据，同时失去对某个问题的预测能力*

Chuanyang Liu · [PDF · 24 pages](P2_record_origin_and_prediction.pdf) · [Run the example](../../code/P2_Record_Audit/README.md) · [Python source](../../code/P2_Record_Audit/check.py)

> **This paper compares two archives that retain the same ability to distinguish measurement from simulation. One loses all predictive power for a particular difference between inputs. | 本文比较了两种档案。它们区分真实测量与模拟的能力相同，其中一种却完全失去了预测某项输入差异的能力。**

## Why keep the trial pairing? | 为什么要保留同一次试验的配对关系？

A detector and a simulator issue reports with identical frequencies for every input. An auditor who sees only the reports cannot tell which process produced them. What changes if the auditor can also inspect a tag saved earlier in the same trial?

The archivist creates the tag by compressing the detector record before the report arrives. In a real measurement, the report depends on the source input and uses fresh randomness. In a simulation, the report comes from the detector record. Matching the report frequencies still leaves room for different associations between tag and report.

The auditor has to choose one test that works against every simulator within the calibration tolerance. A forecaster uses the same tag to answer a question about the input. The paper compares what survives compression for each reader (pp. 2–4, A1).

## Breaking the pairing hurts prediction faster than auditing | 打乱配对后，预测收益下降得更快

With equally likely routes, random guessing identifies the source of a report half the time. The *audit advantage* is the guaranteed improvement over that baseline. To see how much it depends on pairing, replace the tag on a randomly selected fraction $p$ of trials with an independent tag drawn from the same distribution. Keep the replacement hidden.

Under exact calibration, the audit retains a fraction $1-p$ of its original advantage. For any input quantity being predicted, the fraction of the original explained variance that remains is $(1-p)^2$. The extra square appears because the prediction score depends on the squared change in the conditional mean.

**Replace half the tags and the audit keeps half its advantage. Prediction retains only a quarter of the variance originally explained. | 随机替换一半标签后，审计仍保留相对盲猜优势的一半，预测能解释的方差却只剩原来的四分之一。**

## The same audit score can hide a missing prediction | 相同的审计得分可能掩盖预测盲区

In the sixteen-input example, a Hadamard design supplies fifteen equally weighted ways to contrast groups of inputs. One compression rule replaces the sign of a single contrast with a fair coin. The other weakens all fifteen contrasts equally. Both retain 14/15 of the full audit advantage (p. 10, A13).

| Compression rule | Audit advantage retained | Explained variance retained for the selected contrast |
|---|---:|---:|
| Randomise the selected contrast | 14/15 | 0 |
| Weaken all contrasts equally | 14/15 | 196/225 |

**The fraction 14/15 measures retained advantage over guessing. It is not the probability of a correct decision. | 14/15 表示相对盲猜的优势保留了多少，不能解读为判对的概率。**

The archive size poses a separate question. On p. 6, two instruments match in squared prediction risk and full audit value. Both have 16 addresses and 6,435 equally likely setting indices. In both designs, the detector reports the wrong half of a split with probability 1/10. The reference sampler assigns a total probability of 7/8 to the reported half (Eq. 8). At exact calibration, an auditor with no separate setting log needs a 5-bit tag for the Hadamard design and a 14-bit tag for the design using all balanced splits.

## The image replay leaves the accuracy difference unresolved | 图像重放未能判定准确率差异

**Public data.** On 897 held-out images of handwritten digits, the fitted six-tag rule exceeded the two-tag rule by 0.1369 percentage points. The nominal 95% Hoeffding interval ran from −2.46 to 2.73 percentage points (Table 3, p. 11). This interval includes zero. It establishes neither superiority nor equivalence.

**Proposed experiment.** Page 13 describes a separate paired test. The calculated probability of detecting the specified effect is 88.33% for 473 pairs and 90.03% for 499 pairs. These are design calculations, not observed detection rates.

> **Key insight: If a future reader needs a particular prediction, test that prediction directly. A good audit score cannot guarantee it. | 核心洞见：如果后来的读者需要某项预测，就应直接检验这项预测。高审计得分无法替它作保证。**

## What the code checks | 代码复核范围

The [local script](../../code/P2_Record_Audit/check.py) recomputes the table and the paired-test power. It does not refit the model on the optical digits dataset. The audit compares specified mechanisms; it cannot uniquely reconstruct how an arbitrary report was produced. P3 asks what even a complete set of optimal guessing scores leaves out.
