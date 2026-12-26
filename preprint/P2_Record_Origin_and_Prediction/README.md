# P2 · Can a Physical Record Distinguish a Measurement from a Simulation? | 物理记录能区分真实测量和模拟吗？

*A Record Can Preserve Evidence of Origin While Losing a Prediction* | *记录可以保留来源证据，同时失去对某个问题的预测能力*

Chuanyang Liu · [PDF · 24 pages](P2_record_origin_and_prediction.pdf) · [Code guide](../../code/P2_Record_Audit/README.md) · [Python check](../../code/P2_Record_Audit/check.py)

> **This paper finds two ways to retain 14/15 of the audit value. One loses all predictive power for a chosen contrast; the other keeps 196/225 of its explained variance. | 本文给出两种都保留 14/15 审计价值的方案。对同一个指定差异，前者完全失去预测力，后者保留原可解释方差的 196/225。**

## Why keep the trial pairing? | 为什么要保留同一次试验的配对关系？

Suppose a detector and a simulator report the same frequencies for every source setting. A reader sees only a report. What other evidence could reveal which route produced it?

The archivist keeps a tag from the original detector record before the report arrives. The real route draws a fresh event from the source input. The simulator generates a report from the record. Even when the report frequencies agree, the simulator can leave a different association between tag and report.

The auditor sees these two values together. P2 asks how reliably a single test can distinguish the routes against any simulator meeting the calibration tolerance. A second reader uses the tag to predict the source. Those readers evaluate different properties of the same archive (pp. 2–4, Appendix A1).

## Breaking the pairing affects the two tasks at different rates | 打乱配对对两类任务的影响不同

At exact calibration, replace the archived tag with an independent draw from its own distribution on a fraction $p$ of trials. Hide the replacement flag. The audit advantage over guessing scales by $1-p$. The explained variance of each source target scales by $(1-p)^2$ because the deviation of its posterior mean from the prior mean shrinks before squaring. At half replacement, half the audit advantage survives and only a quarter of the explained variance remains.

**The evidence lies in how the two columns line up. Shuffling can leave each histogram intact. | 证据来自两列数据如何逐次对应。打乱配对可以保留每一列的直方图。**

## A high audit score can hide a blind direction | 较高的审计得分可以掩盖预测盲区

The sixteen-input Hadamard example has fifteen equally weighted contrasts. One tag rule replaces the sign on a single row with a fair coin. A second weakens every row equally. Both retain 14/15 of the full audit value. On the affected contrast, the first rule keeps zero explained variance and the second keeps $(14/15)^2=196/225$ of the original value (p. 10, A13).

The storage question also depends on the design. On p. 6, the Hadamard schedule and the family of all balanced splits match in squared prediction risk and full audit value. At zero tolerance with 16 addresses, 6,435 equiprobable setting indices and the stated noise parameters, preserving the full audit takes 5 versus 14 fixed-length bits. The auditor has no separate copy of the setting.

**With equal prediction risk, the two designs need 5 and 14 bits respectively to retain the full audit value. | 即使预测风险相同，完整保留审计能力所需的定长标签仍可分别为 5 和 14 比特。**

## The image replay leaves the accuracy difference unresolved | 图像重放未能判定准确率差异

On 897 held-out optical digit images, the fitted six-tag rule exceeded the two-tag rule by 0.1369 percentage points. The nominal 95% Hoeffding interval ran from −2.46 to 2.73 percentage points (Table 3, p. 11). **The interval includes zero and establishes neither superiority nor equivalence. | 区间包含零，既未证实六标签更优，也未证实两种方案等效。** The separate paired study on p. 13 is a proposal: its calculated power is 88.33% for 473 pairs and 90.03% for 499 pairs.

> **Key insight: A route test can distinguish the specified models without identifying a unique causal history. Test every source contrast that the archive must preserve. | 核心洞见：检验能区分指定的生成模型，却未必能唯一追溯因果历史。档案必须保留的源差异应逐项检验。**

## What to check | 如何复核

The independent script checks the contrast arithmetic and the paired-study design. The original image replay used scikit-learn’s optical digits and a separate replication package. The script does not recreate that split or refit the model. P3 asks a related question about quantum archives: what does an entire curve of correct guesses leave out?
