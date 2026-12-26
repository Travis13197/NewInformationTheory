# P7 · Checks for the working notes | 后续研究稿的有限复核

[Research notes](../../docs/working-theory/P7_Complete_Framework/README.md) · [Code index](../README.md) · [Local results](../../docs/verification-report.md)

**These five programs test selected examples from later drafts. They are separate from the seven paper-specific checks. | 这五个程序检验后续研究稿中的部分算例，与七篇预印本各自的复核程序分开。**

## What the programs cover | 各程序检验什么？

| Script | Main comparison |
|---|---|
| [verify_P7.py](verify_P7.py) | Small quantum records and triangle-network examples in the early draft |
| [verify_P7_v2.py](verify_P7_v2.py) | Extended numerical checks, including nonuniform readings |
| [audit_extensions.py](audit_extensions.py) | How opening a new reference exposes differences between records |
| [audit_frontier.py](audit_frontier.py) | Finite examples of trade-offs between the reference tests and archive budgets |
| [audit_trp.py](audit_trp.py) | Task rankings, restricted reference access and protocol composition |

## Run locally | 本地运行

Run these commands in this directory using Python 3.12. NumPy and SciPy suffice for the default checks. The local [requirements file](requirements.txt) also lists Matplotlib for optional plots.

```bash
python -m pip install -r requirements.txt
python verify_P7.py
python verify_P7_v2.py
python audit_extensions.py
python audit_frontier.py
python audit_trp.py
```

The first program comes from the earlier P7 materials. The four others also occur in the v2.5 mapping draft. Historical document validators depended on the old folder layout and are outside the numerical suite.

**Passing a finite check leaves the general proof and the laboratory test open. | 有限算例通过后，一般性证明与实际装置检验仍是独立问题。**
