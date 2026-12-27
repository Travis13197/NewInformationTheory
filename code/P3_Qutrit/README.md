# P3 · Forecasts from a three-level quantum system | 三能级量子系统的概率预测

[Reading guide](../../preprint/P3_Qutrit_Test_Curves/README.md) · [Original PDF](../../preprint/P3_Qutrit_Test_Curves/P3_qutrit_test_curves.pdf) · [Python source](check.py)

> **The two pairs of states agree on the guessing curve at 1,001 priors. Their best forecast gains are 1/8 and 2/15. | 两组量子态在 1,001 个先验点上的最优猜测得分吻合，最佳预测增益却分别为 1/8 和 2/15。**

## Run the check | 运行复核程序

This example uses Python 3.12 with NumPy. Skip the first command if the dependency is installed. Open a terminal in the folder containing `check.py`. Leave Python assertions enabled so the script stops if a value fails a check.

```bash
python -m pip install numpy
python check.py
```

## Read the output | 如何解读输出

```text
P3: 1001 points agree to 1e-12; gains=0.125000000, 0.133333333; radius=0.004166667
```

The script constructs the two endpoint pairs from Theorem 4. It checks that each density matrix has trace one and that any negative eigenvalues are within rounding error. It then compares guessing scores and calculates the best gain in mean squared error for each pair. The reported radius is half the gap between the gains.

## Scope | 复核范围

Appendix C gives the proof for the whole curve. The numerical grid tests the two endpoints and the trace identity behind the signed estimator. It does not sample physical measurement outcomes.

**This independent check covers a finite example. | 这份独立脚本只复核具体的有限算例。**
