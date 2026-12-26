# P6 代码状态

P6 原文声明 v3.0 复现包包含继承的有限检查程序、响应组合、dyadic coefficient grids 和 cut-minor 的 exact-arithmetic audit。当前本地没有发现与原文完全一致且可确认版本的完整 v3.0 发行包。

本仓库将后续版本中的脚本归档在 [P7_Unified_Framework](../P7_Unified_Framework/)，并在脚本头部和项目文档中保留其来源性质。它们用于有限核、LP、反例、算术网格和模型数值检查，不证明渐近定理、外部假设 AT 或真实物理实现。

`check.py` 复算 P6 四读数例子 `(1 bit, 1 bit)` 与 `(2 bits, 0.07387925 bit-equivalents)` 的价值反序，并对单位置翻转样例直接计算可见联合律 TV 随块长下降、而整串标签始终不相同。运行需要 NumPy、SciPy：`python check.py`。这只是一个有限诊断反例，不证明 3I 的完整修订定理。P6 3I 原证明风险、3B 外部假设和后续 J 分拆责任见 [P6 中文说明](../../preprint/P6_UTI_Through_ATG/README.md)。
