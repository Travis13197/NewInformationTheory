# P7 · Numerical checks for the working notes | 后续研究稿的数值复核

[Working notes](../../docs/working-theory/P7_Complete_Framework/README.md) · [Code index](../README.md) · [Verification report](../../docs/verification-report.md)

**These five scripts explore questions raised after P0–P6. Each of the seven preprints has its own check in the code index. | 这五个脚本检验后续研究中的问题。七篇预印本各自的复核脚本可从代码索引进入。**

## Start with a ranking reversal | 从一次排序反转开始

Which record gives a better forecast? The answer can change with the scoring rule. Start with `audit_trp.py`. It compares two sets of six equally likely readings. For each reading, the program specifies the probability of a positive outcome.

- **Record A:** three probabilities of 0.2 and three of 0.8.
- **Record B:** one probability of 0, one of 1 and four of 0.5.

Both records give the same overall chance of a positive outcome. Record A offers a useful clue every time. Record B is decisive twice and uninformative four times. With squared error, A gives the larger average improvement. With logarithmic loss, B does.

> **Key insight: The same two records change order when the scoring rule changes. | 核心洞见：只改变评分规则，同两份记录的优劣排序就会反转。**

## Choose a script | 选择复核程序

| Script | Question it checks |
|---|---|
| [audit_trp.py](audit_trp.py) | Can two scoring rules rank the same records differently? Which replacements pass a restricted reference test? |
| [audit_extensions.py](audit_extensions.py) | How large a difference can a new reference reveal after the old checks pass? |
| [audit_frontier.py](audit_frontier.py) | Which combinations of audit requirements and storage budgets appear in the finite examples? |
| [verify_P7.py](verify_P7.py) | Do the early draft’s examples of quantum records and three-site networks give the stated values? |
| [verify_P7_v2.py](verify_P7_v2.py) | What changes when some readings are more likely than others? |

## Run the checks | 运行复核程序

Open a terminal in this folder with Python 3.12. Install NumPy and SciPy once, then run any of the five commands below. Keep Python assertions enabled. The [requirements file](requirements.txt) also lists Matplotlib for optional plots.

```bash
python -m pip install numpy scipy
python audit_trp.py
python audit_extensions.py
python audit_frontier.py
python verify_P7.py
python verify_P7_v2.py
```

These programs come from successive working drafts. A failed assertion identifies a numerical comparison to inspect. A successful run verifies the listed inputs and tolerances. General proofs and tests on physical devices require different evidence.
