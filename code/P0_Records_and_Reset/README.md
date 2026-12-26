# P0 代码状态

原论文指向外部仓库 `https://github.com/Travis13197/physical-information-records` 和 `Computational_materials.zip`。当前本地项目没有取得可核验版本，因此本目录不放伪造源码。

- 原文状态：理论模型、有限计算和拟议实验；没有本项目新实验数据。
- 可复核入口：原始 PDF 的 Data and code 段落。
- 本项目复核：`check.py` 精确枚举论文两源位、半可见度例子，核对 8 个输入/查询事件的采样概率及 Brier 风险 `1/4, 7/32, 3/16`；并计算 0.09436094 bit 对数收益。该程序按本项目导读重新实现，不是 P0 原作者代码，也不构成完整 P0 复现。运行：`python check.py`。
