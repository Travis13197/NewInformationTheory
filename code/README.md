# Run the examples | 复算论文中的例子

[Project overview](../README.md) · [Paper index](../preprint/README.md) · [Verification report](../docs/verification-report.md)

**Each check reproduces a specific calculation from a paper. The original research packages are separate. | 每个脚本独立复算论文中的一项具体结果，与原论文的完整配套程序分开。**

## Start with one bit | 从一个比特开始

From the repository root, try P0 with Python 3.12. It needs no extra packages or data files.

```bash
python code/P0_Records_and_Reset/check.py
```

Look for `1/4 7/32 3/16`. Each fraction is a mean squared forecast error. Reading from left to right, the forecaster has no stored bit, one stored bit or both input bits. The error falls as the forecaster learns more.

## Choose a calculation | 选择要复算的结果

All commands on this page start at the repository root. The individual guides below give commands to run from the folder containing `check.py`. For all seven examples, install the [numerical dependencies](../requirements.txt) once in your Python environment.

```bash
python -m pip install -r requirements.txt
```

### P0 · Sampling versus forecasting | 采样与预测

[Run and interpret](P0_Records_and_Reset/README.md) · [Source](P0_Records_and_Reset/check.py) · standard library

One stored bit reproduces all eight conditional event probabilities. The forecast error is 7/32 with one bit and 6/32 with both. | 只存一个比特就能复现八种情形的事件概率。用一个比特预测时，均方误差为 7/32；掌握两个比特时为 6/32。

### P1 · Seven detector positions | 七个探测位置

[Run and interpret](P1_Detector_Design/README.md) · [Source](P1_Detector_Design/check.py) · standard library

Two schedules tie on all 21 standard tests. Changing the frequencies of the other positions breaks the tie. | 两种设置方案在 21 项标准测试中的得分都相同。只改变其他位置的命中频率，得分就出现了差别。

### P2 · Evidence of origin and prediction | 来源证据与预测能力

[Run and interpret](P2_Record_Audit/README.md) · [Source](P2_Record_Audit/check.py) · NumPy and SciPy

Two tag rules preserve 14/15 of the audit advantage. For one input contrast they preserve zero and 196/225 of the original explained variance. | 两种规则都保留了 14/15 的审计优势。区别在于预测。对同一项输入差异，第一种规则丢掉了全部预测收益，第二种仍保留原可解释方差的 196/225。

### P3 · Forecasts from a three-level quantum system | 三能级量子系统的概率预测

[Run and interpret](P3_Qutrit/README.md) · [Source](P3_Qutrit/check.py) · NumPy

The two pairs of states agree on the guessing curve at 1,001 priors. Their best forecast gains are 1/8 and 2/15. | 两组量子态在 1,001 个先验点上的最优猜测得分吻合，最佳预测增益却分别为 1/8 和 2/15。

### P4 · When the timestamp arrives late | 测量之后才得知时间

[Run and interpret](P4_Timestamp/README.md) · [Source](P4_Timestamp/check.py) · standard library

On a lossless half turn with three detector outcomes, two late time labels recover 25% of the gain from knowing the exact time in advance. Four recover about 42.7%. | 自旋无衰减地转过半圈，探测器有三种结果。以测量前知道准确时间为基准，测量后把时间分成两段告知读者可恢复 25% 的增益，分成四段可恢复约 42.7%。

### P5 · Ties and memory | 平局与跨时记忆

[Run and interpret](P5_ATG/README.md) · [Source](P5_ATG/check.py) · standard library

All three archives give a guessing accuracy of 11/18, but keeping a separate tie label gives the largest Brier gain. | 三种档案的猜对率都是 11/18，单独保留平局标记时 Brier 增益最大。

### P6 · Joint reference tests and reset work | 联合参考检验与复位功

[Run and interpret](P6_UTI_ATG/README.md) · [Source](P6_UTI_ATG/check.py) · NumPy and SciPy

The two designs require 1 and 2 extra bits per reading. Their ideal reset savings are 1 and about 0.074 bit equivalents, respectively. | 每次读数需要额外存储的信息从 1 比特增至 2 比特，理想复位节省的功却从 1 降至约 0.074 比特当量。

## Follow-up calculations | 后续研究计算

The [five P7 scripts](P7_Unified_Framework/README.md) accompany the later working notes. Their default runs use the same numerical dependencies. Plotting is optional.

**Run the scripts without `-O`. A failed assertion identifies a calculation to inspect. | 运行时请勿添加 `-O`。如果断言失败，请检查对应的计算。**
