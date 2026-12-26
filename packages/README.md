# 复核包与打包说明

当前项目的核心发布内容是 `preprint/` 下的七篇 PDF和中文 README。每篇论文的独立有限检查脚本位于 `code/P0_...` 到 `code/P6_...`；后续 UTI/RRT–ATG 检查位于 `code/P7_Unified_Framework/`。

## 独立检查

在仓库根目录运行：

```bash
python code/P0_Records_and_Reset/check.py
python code/P1_Detector_Design/check.py
python code/P2_Record_Audit/check.py
python code/P3_Qutrit/check.py
python code/P4_Timestamp/check.py
python code/P5_ATG/check.py
python code/P6_UTI_ATG/check.py
```

P0、P1、P3、P4、P5 版本尽量使用标准库；P2/P6 和 P7 复核需要 NumPy/SciPy。完整依赖见仓库根目录 `requirements.txt` 和 P7 目录的 `requirements.txt`。

## 总源码 ZIP

运行：

```bash
python tools/make_release.py
```

脚本会创建 `packages/NewInformationTheory_source.zip` 和相应 SHA-256 文件。ZIP 包含：

- `preprint/` 七篇 PDF及说明；
- `code/` 独立复核、后续框架复核和说明；
- `README.md`、`docs/`、`references/`、`CITATION.cff`；
- 依赖和校验文件。

ZIP 不包含 `.git/`、缓存、临时日志、外部未取得源码、用户附件副本或评审工作区的 scratch 文件。它是本地归档，不是发布到远端的动作。
