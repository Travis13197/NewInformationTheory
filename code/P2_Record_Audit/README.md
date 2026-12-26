# P2 · Auditing a record | 记录的来源审计

> [Paper guide](../../preprint/P2_Record_Origin_and_Prediction/README.md) · [PDF](../../preprint/P2_Record_Origin_and_Prediction/P2_record_origin_and_prediction.pdf) · [Source](check.py)

> **Both tags retain 14/15 of the audit value. The chosen contrast retains zero or 196/225 of its explained variance. | 两种标签都保留 14/15 的审计价值，指定差异的可解释方差保留比例却分别为零和 196/225。**

## Run locally | 本地运行

The numerical calculation requires NumPy and SciPy. Run the following commands in this directory with Python 3.12. Keep assertions enabled so that mismatches stop the calculation.

```bash
python -m pip install numpy scipy
python check.py
```

## What the script tests | 脚本检验什么？

The first calculation compares selective and uniform attenuation of fifteen contrasts (page 10, A13). The second averages a conditional binomial test over the number of discordant pairs (page 13). The resulting design powers are about 88.33% for 473 pairs and 90.03% for 499. The script uses no images and does not rerun the optical digits analysis.

**Scope: independent finite check, separate from the paper’s original software. | 范围：独立的有限算例复核，与原论文的配套软件分开。**
