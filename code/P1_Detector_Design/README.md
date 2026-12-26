# P1 · Detector schedules | 探测器设置

> [Paper guide](../../preprint/P1_Detector_Before_Question/README.md) · [PDF](../../preprint/P1_Detector_Before_Question/P1_detector_before_question.pdf) · [Source](check.py)

> **All 21 standard comparisons tie. Changing the background separates the schedules. | 21 项标准比较全部打平，背景频率改变后两种设置的得分出现差别。**

## Run locally | 本地运行

The check uses only the Python standard library. Run the following commands in this directory with Python 3.12. Keep assertions enabled so that mismatches stop the calculation.

```bash
python check.py
```

## What the script tests | 脚本检验什么？

The script enumerates the seven cyclic shifts of {0, 1, 3} and all 35 triples with rational arithmetic. It checks 100/10989 on each standard pair and the changed-background fractions 16/1763 and 560464/61484625 (Fig. 3, B6). The general optimality proof and the original replication suite described on page 12 fall outside this example.

**Scope: independent finite check, separate from the paper’s original software. | 范围：独立的有限算例复核，与原论文的配套软件分开。**
