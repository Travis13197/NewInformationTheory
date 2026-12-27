# P4 · When the timestamp arrives late | 测量之后才得知时间

[Reading guide](../../preprint/P4_Timestamps_and_Quantum_Records/README.md) · [Original PDF](../../preprint/P4_Timestamps_and_Quantum_Records/P4_timestamps_and_quantum_records.pdf) · [Python source](check.py)

> **On a lossless half turn with three detector outcomes, two late time labels recover 25% of the gain from knowing the exact time in advance. Four recover about 42.7%. | 自旋无衰减地转过半圈，探测器有三种结果。以测量前知道准确时间为基准，测量后把时间分成两段告知读者可恢复 25% 的增益，分成四段可恢复约 42.7%。**

## Run the check | 运行复核程序

Python 3.12 includes everything this example needs. Open a terminal in the folder containing `check.py`. Leave Python assertions enabled so the script stops if a value fails a check.

```bash
python check.py
```

## Read the output | 如何解读输出

```text
P4: bins=1 ratio=0.000000 gain=0.00000000
P4: bins=2 ratio=0.250000 gain=0.00810000
P4: bins=4 ratio=0.426777 gain=0.01382756
limit=0.01620000 early=0.03240000
```

The detector has three possible outcomes throughout this calculation. Only the number of equal time intervals changes. The `gain` column gives the absolute reduction in mean squared error. Divide it by `early` to get `ratio`. Even with exact timing after measurement, this ratio reaches only one half.

## Scope | 复核范围

Theorem 2 describes a half turn with no decay. Table 1 uses a different model in which the spin amplitude halves. The script checks that the absolute gain falls from 0.0081 to 0.0054 when timing arrives late.

**This independent check covers a finite example. | 这份独立脚本只复核具体的有限算例。**
