# P4 · Late timestamps | 晚到的时间戳

> [Paper guide](../../preprint/P4_Timestamps_and_Quantum_Records/README.md) · [PDF](../../preprint/P4_Timestamps_and_Quantum_Records/P4_timestamps_and_quantum_records.pdf) · [Source](check.py)

> **With three saved outcomes, two and four equal late time bins recover 25% and about 42.7% of the advance-time benchmark. | 保留三种读出结果时，晚到的两个和四个等宽时间区间分别恢复提前知时基准的 25% 和约 42.7%。**

## Run locally | 本地运行

The check uses only the Python standard library. Run the following commands in this directory with Python 3.12. Keep assertions enabled so that mismatches stop the calculation.

```bash
python check.py
```

## What the script tests | 脚本检验什么？

The first example holds the detector at three outcomes while the clock splits a lossless half turn into equal intervals. Finer timing helps. The gain approaches half the advance-time benchmark (Theorem 2). With only two saved outcomes, the worst-case gain stays zero even with an exact late timestamp. A separate check uses the damped spin from Table 1. There the absolute gains are 0.0054 and 0.0081.

**Scope: independent finite check, separate from the paper’s original software. | 范围：独立的有限算例复核，与原论文的配套软件分开。**
