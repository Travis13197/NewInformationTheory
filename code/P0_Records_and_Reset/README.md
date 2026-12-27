# P0 · Sampling versus forecasting | 采样与预测

[Reading guide](../../preprint/P0_Physical_Nature/README.md) · [Original PDF](../../preprint/P0_Physical_Nature/P0_physical_nature_of_information.pdf) · [Python source](check.py)

> **One stored bit reproduces all eight conditional event probabilities. The forecast error is 7/32 with one bit and 6/32 with both. | 只存一个比特就能复现八种情形的事件概率。用一个比特预测时，均方误差为 7/32；掌握两个比特时为 6/32。**

## Run the check | 运行复核程序

Python 3.12 includes everything this example needs. Open a terminal in the folder containing `check.py`. Leave Python assertions enabled so the script stops if a value fails a check.

```bash
python check.py
```

## Read the output | 如何解读输出

```text
P0: all 8 sampling laws match; Brier (blind, one bit, both): 1/4 7/32 3/16 log gain=0.09436094 bit
```

The script tries every combination of two input bits and a question about one of them. It averages over the coin toss that chooses which position to save. The three fractions in the output are the mean squared errors with no stored bit, one stored bit and both inputs. The last number is the improvement over a blind forecast under logarithmic scoring, in bits.

## Scope | 复核范围

Page 4 and S1 describe the calculation. Page 15 lists the [author’s software](https://github.com/Travis13197/physical-information-records) and `Computational_materials.zip` separately. This check covers the two-bit example.

**This independent check covers a finite example. | 这份独立脚本只复核具体的有限算例。**
