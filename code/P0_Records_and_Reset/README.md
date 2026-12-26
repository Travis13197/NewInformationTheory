# P0 · Sampling and prediction | 采样与预测

> [Paper guide](../../preprint/P0_Physical_Nature/README.md) · [PDF](../../preprint/P0_Physical_Nature/P0_physical_nature_of_information.pdf) · [Source](check.py)

> **One bit reproduces all eight sampling laws. The forecast risk is 7/32, versus 6/32 with both inputs. | 一个比特复现八种采样分布，预测风险为 7/32，掌握完整输入时为 6/32。**

## Run locally | 本地运行

The check uses only the Python standard library. Run the following commands in this directory with Python 3.12. Keep assertions enabled so that mismatches stop the calculation.

```bash
python check.py
```

## What the script tests | 脚本检验什么？

The script enumerates two independent fair bits, the query and the public choice of stored position. It checks the sampler exactly and computes the log-score gain of about 0.094361 bit. The sampling rule appears on page 4 and in S1. The paper links to [physical-information-records](https://github.com/Travis13197/physical-information-records) and names `Computational_materials.zip` on page 15. That original package is separate.

**Scope: independent finite check, separate from the paper’s original software. | 范围：独立的有限算例复核，与原论文的配套软件分开。**
