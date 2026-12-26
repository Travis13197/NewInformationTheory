# P3 · Qutrit predictions | 三能级量子预测

> [Paper guide](../../preprint/P3_Qutrit_Test_Curves/README.md) · [PDF](../../preprint/P3_Qutrit_Test_Curves/P3_qutrit_test_curves.pdf) · [Source](check.py)

> **The endpoint curves agree at 1,001 priors. Their single-carrier gains are 1/8 and 2/15. | 两条端点曲线在 1,001 个先验点上吻合，单载体增益分别为 1/8 和 2/15。**

## Run locally | 本地运行

The numerical calculation requires NumPy. Run the following commands in this directory with Python 3.12. Keep assertions enabled so that mismatches stop the calculation.

```bash
python -m pip install numpy
python check.py
```

## What the script tests | 脚本检验什么？

For each pair of states, the script checks that the matrices have unit trace and no negative eigenvalues beyond rounding error. It then compares their guessing curves on a grid. The script solves for the best Brier gain and checks the four-slot trace formula at both endpoints. The midpoint error is 1/240. See Theorem 4 and Appendix C for the proof between grid points.

**Scope: independent finite check, separate from the paper’s original software. | 范围：独立的有限算例复核，与原论文的配套软件分开。**
