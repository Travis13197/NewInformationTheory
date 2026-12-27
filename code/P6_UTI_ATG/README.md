# P6 · Joint reference tests and reset work | 联合参考检验与复位功

[Reading guide](../../preprint/P6_UTI_Through_ATG/README.md) · [Original PDF](../../preprint/P6_UTI_Through_ATG/P6_building_uti_atg.pdf) · [Python source](check.py)

> **The two designs require 1 and 2 extra bits per reading. Their ideal reset savings are 1 and about 0.074 bit equivalents, respectively. | 每次读数需要额外存储的信息从 1 比特增至 2 比特，理想复位节省的功却从 1 降至约 0.074 比特当量。**

## Run the check | 运行复核程序

This example uses Python 3.12 with NumPy and SciPy. If the packages are already installed, skip the first command. Open a terminal in the folder containing `check.py`. Leave Python assertions enabled so the script stops if a value fails a check.

```bash
python -m pip install numpy scipy
python check.py
```

## Read the output | 如何解读输出

```text
P6 value reversal: (1.0, 1.0); (2.0, 0.07387925)
One random flip: visible joint-law TV tends to zero; exact label match stays zero.
  n=16: visible TV=0.11259953; upper bound=0.14433757; exact-label-match=0
  n=64: visible TV=0.05725841; upper bound=0.07216878; exact-label-match=0
  n=256: visible TV=0.02875060; upper bound=0.03608439; exact-label-match=0
  n=1024: visible TV=0.01439051; upper bound=0.01804220; exact-label-match=0
```

Each pair in the first line gives the extra bits per reading and the ideal work saved in units of $k_B T\ln 2$ (pages 19–20). The next lines compare two visible distributions after one randomly located bit flip per block. The protected reference has an independent error probability of 1/4 at each position.

## Scope | 复核范围

At length 1,024 the total variation distance is about 0.01439. The original and altered strings always differ. This example tests one step in the proof of Theorem 3I on page 83. It leaves the proposed price formula open and does not test the external assumption AT in Theorem 3B.

**This independent check covers a finite example. | 这份独立脚本只复核具体的有限算例。**
