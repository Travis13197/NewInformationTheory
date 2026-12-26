# Building the New Information Theory based on Arithmetic Tensor Geometry

> **Information is a physical distinction that remains usable under declared future operations.**

这是一个围绕信息物理本质、记录形成、未来参考、量子可读性、统计决策、热力学复位和算术张量几何建立的七篇预印本研究项目。项目按论文编号 `P0–P6` 组织，原始 PDF 和逐篇中文说明均位于 `preprint/`；可复核代码、脚本状态和打包文件位于 `code/` 与 `packages/`。

## 项目边界

本仓库完整收录七篇工作区 PDF，并提供面向读者的中文导读。它不把理论构建稿、有限数值检查或公开实验的二次计算写成“整套新信息理论已经被实验验证”。当前系列已经形成一个有实质内容的有限操作框架：

- 物理相互作用在载体、参考或关联中留下差异；
- 记录的内容取决于哪些未来操作仍能把差异转化为联合响应；
- 预测、采样、来源审计、量子判别、编码、复位和网络表示是不同任务；
- Shannon 熵、Brier 价值、互信息、Holevo 信息、Landauer 功和 ATG 价格需要各自的任务与资源条件；
- ATG 是指定表示/转换模型的价格层，不能直接当作普适焦耳成本定律。

因此，本项目把“统一”理解为**有类型的物理响应框架与条件映射**，而不是未经证明的单一信息标量或已经覆盖所有物理系统的终极理论。

## 阅读顺序

| 编号 | 主题 | 核心问题 | 原文 | 中文说明 |
|---|---|---|---|---|
| P0 | 物理记录与信息本质 | 物理相互作用留下的差异，何时仍能成为未来证据？ | [PDF](preprint/P0_Physical_Nature/P0_physical_nature_of_information.pdf) | [README](preprint/P0_Physical_Nature/README.md) |
| P1 | 未知问题前的探测器设计 | 在未来问题、先验和目标未知时，探测器应保存哪些结构？ | [PDF](preprint/P1_Detector_Before_Question/P1_detector_before_question.pdf) | [README](preprint/P1_Detector_Before_Question/README.md) |
| P2 | 来源审计与预测 | 记录能否区分真实测量与模拟，同时保留多少源预测能力？ | [PDF](preprint/P2_Record_Origin_and_Prediction/P2_record_origin_and_prediction.pdf) | [README](preprint/P2_Record_Origin_and_Prediction/README.md) |
| P3 | Qutrit 测试曲线 | 完整的逐先验最优测试曲线，是否决定单载体固定测量的预测能力？ | [PDF](preprint/P3_Qutrit_Test_Curves/P3_qutrit_test_curves.pdf) | [README](preprint/P3_Qutrit_Test_Curves/README.md) |
| P4 | 时间戳与量子记录 | 晚到的时间戳可以重新解释什么，又不能恢复什么？ | [PDF](preprint/P4_Timestamps_and_Quantum_Records/P4_timestamps_and_quantum_records.pdf) | [README](preprint/P4_Timestamps_and_Quantum_Records/README.md) |
| P5 | RRT 与 ATG | 如何把记录、任务价值、未来问题和表示价格放进一个有限操作框架？ | [PDF](preprint/P5_Arithmetic_Tensor_Geometry/P5_towards_uti_atg.pdf) | [README](preprint/P5_Arithmetic_Tensor_Geometry/README.md) |
| P6 | UTI through ATG | 如何系统组织统一信息理论、记录响应理论和 ATG 实现层？ | [PDF](preprint/P6_UTI_Through_ATG/P6_building_uti_atg.pdf) | [README](preprint/P6_UTI_Through_ATG/README.md) |

## 七篇论文的统一主线

```text
物理相互作用
    -> 条件状态、相关与记录
    -> 封存边界与允许的未来操作
    -> 联合响应、可替换性与操作等价
    -> 任务价值：预测 / 采样 / 审计 / 编码 / 量子判别 / 复位
    -> 实现价格：档案 / 通信 / 几何表示 / 成功率 / 热力学功
    -> 反例、复核代码和可执行实验
```

### P0：先回答“什么是物理记录”

P0 建立物理问题的起点。它区分物理写入、同一试次预测、来源证据和复位对象，并说明访问端口、时间顺序和量子环境会改变记录的可用内容。

### P1：把未来问题放进探测器设计

P1 研究写入发生时问题尚未公布的场景。核心是最坏方向的方差保留，而不是某个已知先验下的平均性能；七地址轮盘、三阶平衡和逐地址校准说明边缘对称不等于联合响应对称。

### P2：把联合响应放到中心

P2 证明来源审计与源预测可以分离。真实测量和模拟可以有相同边缘分布，但同一试次的记录—报告联合关系不同；压缩标签可以保留来源证据，却损失源预测。这个结果要求统一框架保存具名联合响应，而不是只保存直方图。

### P3：拒绝把最优包络当成完整测量

P3 的 qutrit 反例说明：每个先验都允许单独优化时得到的完整判别曲线，不能唯一确定一台固定 POVM 对新载体的后验置信度和 Brier 价值。统一对象必须保存“操作—响应”关系、测量兼容性和访问权限。

### P4：把时序和返回信道纳入信息定义

P4 说明晚到时间戳可以改变读数的条件解释，却不能创造测量已经抹掉的区别。它还把经典读出性能与量子载体返回保真度区分开来：同样的读数统计不一定对应同一个返回通道。

### P5：从多个构件走向操作框架

P5 把替换、共同写入、未来后缀、来源审计、Brier/互信息/理想复位、量子共同读出和 ATG 表示价格放入一套有限操作模型。它展示了一个固定记录如何在不同任务下得到不同的价值和价格。

### P6：形成 UTI/RRT–ATG 的系列母稿

P6 将前六篇组织为 `UTI`、`Record-Response Theory (RRT)` 和 `Arithmetic Tensor Geometry (ATG)` 三层。RRT 负责有限接口、响应标签、替换和组合；ATG 负责指定网络和算术精度下的表示价格。P6 同时明确：3B 依赖外部算术假设，3I 的原证明需要修补，ATG 价格不能直接解释为普适物理能耗。

## 统一框架：定义、命题与退化

更精确的数学路线图见[统一理论路线图](docs/unified-theory-roadmap.md)。贯穿七篇的对象可写成一组有名字的未来响应：对物理历史或封存记录 `h`，在每个允许的后续操作 `c` 下记录联合分布 `P_h^c`，并同时登记参考、时序、控制权限、误差和资源。

接口相对的操作距离可定义为：

$$
d_\Gamma(h,h')=\sup_{c\in\mathcal C_\Gamma}\operatorname{TV}(P_h^c,P_{h'}^c).
$$

当距离为零，两个历史在当前声明的操作菜单下不可区分。增加联合参考、量子载体访问或新的时间操作，可能细化等价类。这个对象保留“记录能支持什么”，却不替读者选择唯一目标函数。

在不同任务中，同一个响应对象可以投影成不同量：

| 投影 | 典型数学量 | 额外条件 |
|---|---|---|
| 预测 | Brier 风险差、对数损失/条件互信息 | 目标、先验、评分规则和读出固定 |
| 统计编码 | Shannon 熵、率失真、信道容量 | iid 源、块长、误差或失真标准 |
| 量子判别 | 迹距离、Holevo 信息、测量可达值 | cq 系综、允许 POVM、返回/辅助权限 |
| 复位 | 条件熵、自由能或 Landauer 下界 | 同一目标寄存器、热浴、端点和循环控制 |
| 多站实现 | 通信率、非负秩、ATG/渐近谱 | 网络、局部操作、精度、通信和失败规则 |

这些量通过条件定理彼此约束，但没有一个普适严格保序标量能同时代表全部任务。P2 的联合来源审计、P3 的 qutrit 曲线、P5 的重建曲线和 P6 的四读数例共同展示了这种分离。

## P0–P6 对第一性物理起点的分工

P0 追问一段物理历史怎样在另一系统留下仍可读的差别；P1 把未来未知问题转化为提前设计记录的约束；P2 要求把同一试次的记录和参考作为联合律比较；P3/P4 加入非对易读出、时间开放顺序和载体返回；P5/P6 再把有限响应映射到编码、决策、网络和热力学价格。主线保留“信息从物理相互作用出发”，也要求逐层说明推导所需的额外假设。

因此，P0–P6 已搭成一个有数学内容的**有限操作统一框架**。尚未完成的是更强的普适定理：从一套经过证明最小的物理公理同时推出全部经典、量子、热力学、算法和语义理论，并在同一设备上完成跨层实验验证。完整差距和先后路线见[独立评审](docs/independent-review.md)与[项目审计](docs/project-audit.md)。

## 代码与复核

### 代码目录

- [P0 代码状态](code/P0_Records_and_Reset/README.md)
- [P1 代码状态](code/P1_Detector_Design/README.md)
- [P2 代码状态](code/P2_Record_Audit/README.md)
- [P3 代码状态](code/P3_Qutrit/README.md)
- [P4 代码状态](code/P4_Timestamp/README.md)
- [P5 代码状态](code/P5_ATG/README.md)
- [P6 代码状态](code/P6_UTI_ATG/README.md)
- [统一有限复核脚本](code/P7_Unified_Framework/README.md)

当前工作区能够直接归档的复核程序主要来自 P6/UTI 后续版本和项目评审包。P0–P4 的原文代码状态以各自 `code/*/README.md` 为准；没有在本地找到的原作者源码不会被伪造补齐。有限脚本通过只能验证有限模型、数值恒等式或反例，不能替代渐近证明和物理实验。

### 打包文件

见 [packages/README.md](packages/README.md)。ZIP 包只包含本项目实际存在、可再分发或明确标注为复核脚本的文件；不会把不在本地的原作者代码写成“已包含”。

## 研究状态与开放问题

当前最重要的未完成工作不是再增加术语，而是完成以下可检验闭环：

1. 将 P6 的高风险 ATG/联合价格命题拆成独立的表示、量子制备、经典生成和外部试次锚定命题；
2. 修补 P3 的带符号样本均值、共同偏置方差和估计量表述；
3. 修补 P6-3I：整体 TV 趋零不能推出整串标签完全相同，需要 Hamming 邻域和非典型行成本；
4. 在同一装置中测量写入、旧审计、新参考、预测、记录保持、复位功和失败重试；
5. 逐定理查新，区分本系列真正的新命题、标准定理和已有作者版本的延续。

更多说明见 [项目审计](docs/project-audit.md) 和 [统一理论路线图](docs/unified-theory-roadmap.md)。

## 引用与版本

- 项目引用信息：[CITATION.cff](CITATION.cff)
- 论文来源清单：[source-manifest.csv](docs/source-manifest.csv)
- 论文与理论映射：[seven-paper-map.md](docs/seven-paper-map.md)
- 相关领域定理入口：[related_theorems.md](references/related_theorems.md)
- NatSci-Writing-skills：`v1.5.2.0`，用于本项目说明的结构、证据分层、非过度声称和发布前检查。

## 许可

本仓库当前未替作者或出版社指定许可证。除非各文件另有明确许可，原始论文 PDF、图件和代码仍按其原作者/来源的权利状态处理。对仓库做再分发、改编或商业使用前，请先确认对应论文和代码的许可。
