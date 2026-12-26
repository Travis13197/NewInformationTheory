# Recalculate the examples | 复算论文中的例子

[Project overview](../README.md) · [Paper index](../preprint/README.md) · [Local results](../docs/verification-report.md)

**Each script checks a specific example independently of the original research code. | 每个脚本独立复算一个具体例子，与原论文配套程序分开。**

Use Python 3.12. From the repository root, install the [numerical dependencies](../requirements.txt) once if needed. The examples require no external data files. Keep assertions enabled.

```bash
python -m pip install -r requirements.txt
python code/P3_Qutrit/check.py
```

## Choose a check | 选择复核项目

### P0 · Sampling and prediction | 采样与预测

[Instructions](P0_Records_and_Reset/README.md) · [check.py](P0_Records_and_Reset/check.py) · standard library

One bit reproduces all eight sampling laws. The forecast risk is 7/32, versus 6/32 with both inputs. | 一个比特复现八种采样分布，预测风险为 7/32，掌握完整输入时为 6/32。

### P1 · Detector schedules | 探测器设置

[Instructions](P1_Detector_Design/README.md) · [check.py](P1_Detector_Design/check.py) · standard library

All 21 standard comparisons tie. Changing the background separates the schedules. | 21 项标准比较全部打平，背景频率改变后两种设置的得分出现差别。

### P2 · Auditing a record | 记录的来源审计

[Instructions](P2_Record_Audit/README.md) · [check.py](P2_Record_Audit/check.py) · NumPy and SciPy

Both tags retain 14/15 of the audit value. The chosen contrast retains zero or 196/225 of its explained variance. | 两种标签都保留 14/15 的审计价值，指定差异的可解释方差保留比例却分别为零和 196/225。

### P3 · Qutrit predictions | 三能级量子预测

[Instructions](P3_Qutrit/README.md) · [check.py](P3_Qutrit/check.py) · NumPy

The endpoint curves agree at 1,001 priors. Their single-carrier gains are 1/8 and 2/15. | 两条端点曲线在 1,001 个先验点上吻合，单载体增益分别为 1/8 和 2/15。

### P4 · Late timestamps | 晚到的时间戳

[Instructions](P4_Timestamp/README.md) · [check.py](P4_Timestamp/check.py) · standard library

With three saved outcomes, two and four equal late time bins recover 25% and about 42.7% of the advance-time benchmark. | 保留三种读出结果时，晚到的两个和四个等宽时间区间分别恢复提前知时基准的 25% 和约 42.7%。

### P5 · Memory across time | 跨时记忆

[Instructions](P5_ATG/README.md) · [check.py](P5_ATG/check.py) · standard library

Three archives tie at 11/18 correct guesses, yet their probability forecasts differ. | 三种档案的猜对率同为 11/18，概率预测精度却不同。

### P6 · Joint references | 联合参考

[Instructions](P6_UTI_ATG/README.md) · [check.py](P6_UTI_ATG/check.py) · NumPy and SciPy

The extra rate rises from 1 to 2 bits per reading while the ideal reset saving falls from 1 to 0.073879 bit equivalents. | 每次读数的新增档案率从 1 比特升至 2 比特，理想复位节省从 1 降至约 0.073879 比特当量。

## Follow-up work | 后续研究

The [five P7 checks](P7_Unified_Framework/README.md) accompany later working notes. P7 is outside the seven-paper collection.
