# P1 · Seven detector positions | 七个探测位置

[Reading guide](../../preprint/P1_Detector_Before_Question/README.md) · [Original PDF](../../preprint/P1_Detector_Before_Question/P1_detector_before_question.pdf) · [Python source](check.py)

> **Two schedules tie on all 21 standard tests. Changing the frequencies of the other positions breaks the tie. | 两种设置方案在 21 项标准测试中的得分都相同。只改变其他位置的命中频率，得分就出现了差别。**

## Run the check | 运行复核程序

Python 3.12 includes everything this example needs. Open a terminal in the folder containing `check.py`. Leave Python assertions enabled so the script stops if a value fails a check.

```bash
python check.py
```

## Read the output | 如何解读输出

```text
P1: 21 standard comparisons: 100/10989 ; changed background: 16/1763 560464/61484625
```

The first fraction is the common score for every standard pair. The next two give the scores for positions 0 and 1 after the background changes. The wheel drops below the common score. The design that uses all 35 triples stays above it.

## Scope | 复核范围

Figure 3 and B6 give the inputs. The script compares exact fractions, so rounding the displayed values cannot change the ordering. The paper gives the general argument for optimality separately.

**This independent check covers a finite example. | 这份独立脚本只复核具体的有限算例。**
