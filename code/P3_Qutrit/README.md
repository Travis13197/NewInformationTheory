# P3 代码状态

P3 原文说明图件和协议基准由理论计算、图件数值和验证脚本生成。当前本地没有取得原作者完整源包。

统一复核材料可以检查部分 qutrit 参数、SLD 读出、测试曲线端点和有限样本公式；运行入口见 [P7 统一有限复核](../P7_Unified_Framework/README.md)。这些检查不能验证所有 qutrit 分类证明，也不能代替真实量子实验。

`check.py` 在一千零一个先验点上比较论文 qutrit 构造的两个端点曲线，核对 Brier 增益 `1/8` 和 `2/15` 及中点最坏半径 `1/240`。这是网格计算和有限代数检查，不替代全曲线解析证明。运行需要 NumPy：`python check.py`。原稿估计量和偏置问题见 [P3 中文说明](../../preprint/P3_Qutrit_Test_Curves/README.md)。
