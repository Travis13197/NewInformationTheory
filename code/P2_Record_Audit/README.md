# P2 · Evidence of origin and prediction | 来源证据与预测能力

[Reading guide](../../preprint/P2_Record_Origin_and_Prediction/README.md) · [Original PDF](../../preprint/P2_Record_Origin_and_Prediction/P2_record_origin_and_prediction.pdf) · [Python source](check.py)

> **Two tag rules preserve 14/15 of the audit advantage. For one input contrast they preserve zero and 196/225 of the original explained variance. | 两种规则都保留了 14/15 的审计优势。区别在于预测。对同一项输入差异，第一种规则丢掉了全部预测收益，第二种仍保留原可解释方差的 196/225。**

## Run the check | 运行复核程序

This example uses Python 3.12 with NumPy and SciPy. If the packages are already installed, skip the first command. Open a terminal in the folder containing `check.py`. Leave Python assertions enabled so the script stops if a value fails a check.

```bash
python -m pip install numpy scipy
python check.py
```

## Read the output | 如何解读输出

```text
P2: audit=14/15; selected variance fractions: 0 and 196/225
n=473 null=0.020052 power=0.883323
n=499 null=0.020221 power=0.900338
```

The first line compares the effect of erasing one contrast with the effect of weakening all fifteen equally (A13). Each subsequent line gives a sample size in pairs. Read `null` as the false positive probability under the null hypothesis and `power` as the chance of detection under the stated alternative.

## Scope | 复核范围

The paired experiment on page 13 is a proposal. Its power is calculated by averaging a binomial test over the number of discordant pairs. The script does not rerun the separate optical digits analysis.

**This independent check covers a finite example. | 这份独立脚本只复核具体的有限算例。**
