# P5 · Ties and memory | 平局与跨时记忆

[Reading guide](../../preprint/P5_Arithmetic_Tensor_Geometry/README.md) · [Original PDF](../../preprint/P5_Arithmetic_Tensor_Geometry/P5_towards_uti_atg.pdf) · [Python source](check.py)

> **All three archives give a guessing accuracy of 11/18, but keeping a separate tie label gives the largest Brier gain. | 三种档案的猜对率都是 11/18，单独保留平局标记时 Brier 增益最大。**

## Run the check | 运行复核程序

Python 3.12 includes everything this example needs. Open a terminal in the folder containing `check.py`. Leave Python assertions enabled so the script stops if a value fails a check.

```bash
python check.py
```

## Read the output | 如何解读输出

```text
P5: success 11/18 Brier gains 1/54 1/81 1/72
q=3 TV for lengths 1..3: 0 0 2/9
q=4 TV for lengths 1..6: 0 0 0 0 0 5/324
```

The first line follows the row order in Table 2. The script keeps ties separate, splits them equally or assigns them all to one side. It checks the probability of guessing correctly and the gain in mean squared error. The next lines compare sequences drawn under even and odd permutations.

## Scope | 复核范围

In G.3, total variation first becomes positive on draw three with three letters and draw six with four letters. The script verifies those cases by counting sequences exactly. It does not estimate how memory grows for arbitrarily large alphabets.

**This independent check covers a finite example. | 这份独立脚本只复核具体的有限算例。**
