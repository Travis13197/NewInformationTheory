# P5 · Memory across time | 跨时记忆

> [Paper guide](../../preprint/P5_Arithmetic_Tensor_Geometry/README.md) · [PDF](../../preprint/P5_Arithmetic_Tensor_Geometry/P5_towards_uti_atg.pdf) · [Source](check.py)

> **Three archives tie at 11/18 correct guesses, yet their probability forecasts differ. | 三种档案的猜对率同为 11/18，概率预测精度却不同。**

## Run locally | 本地运行

The check uses only the Python standard library. Run the following commands in this directory with Python 3.12. Keep assertions enabled so that mismatches stop the calculation.

```bash
python check.py
```

## What the script tests | 脚本检验什么？

This check evaluates the Brier gains in Table 2: 1/54, 1/81 and 1/72. It then enumerates count vectors under even and odd permutations (G.3). Total variation first reaches 2/9 at length three for three letters and 5/324 at length six for four letters. This calculation does not test asymptotic memory bounds.

**Scope: independent finite check, separate from the paper’s original software. | 范围：独立的有限算例复核，与原论文的配套软件分开。**
