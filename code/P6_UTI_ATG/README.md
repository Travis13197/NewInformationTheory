# P6 · Joint references | 联合参考

> [Paper guide](../../preprint/P6_UTI_Through_ATG/README.md) · [PDF](../../preprint/P6_UTI_Through_ATG/P6_building_uti_atg.pdf) · [Source](check.py)

> **The extra rate rises from 1 to 2 bits per reading while the ideal reset saving falls from 1 to 0.073879 bit equivalents. | 每次读数的新增档案率从 1 比特升至 2 比特，理想复位节省从 1 降至约 0.073879 比特当量。**

## Run locally | 本地运行

The numerical calculation requires NumPy and SciPy. Run the following commands in this directory with Python 3.12. Keep assertions enabled so that mismatches stop the calculation.

```bash
python -m pip install numpy scipy
python check.py
```

## What the script tests | 脚本检验什么？

The first check uses the four rows from pages 19–20. The second flips one bit at a uniformly chosen site in each block and compares the reported string with a noisy reference. Each reference bit has error rate 1/4. At length 1,024 the visible pairs have total variation distance about 0.01439. The strings always differ. This tests a step in the proof of 3I on page 83. It leaves the proposed price formula and the external hypothesis AT open. See page 114 for the original v3.0 bundle.

**Scope: independent finite check, separate from the paper’s original software. | 范围：独立的有限算例复核，与原论文的配套软件分开。**
