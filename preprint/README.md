# Seven preprints on physical records | 关于物理记录的七篇预印本

[Project overview](../README.md) · [Code index](../code/README.md) · [Downloads](../packages/README.md)

**Start with the question you want the record to answer. | 从你希望记录回答的问题读起。**

P0 and P1 start with the design of a record. P2 asks what an auditor can still infer after compression. P3 and P4 examine what survives a quantum measurement. P5 and P6 bring those questions together and compare the resources needed to preserve the answers.

Each guide explains a worked example, identifies the assumptions behind the result and links to a short Python check. The papers are in English. Each guide gives the main findings in both English and Chinese.

## P0 · Some Thoughts on the Physical Nature of Information | 关于信息物理本质的几点思考

**This paper shows how one stored bit can reproduce the exact odds of an event even when two bits would give a more accurate forecast. | 本文说明，只存一个比特就能精确复现事件发生的概率，但预测本次事件时，精度仍比掌握完整输入时低。**

- [Read the guide](P0_Physical_Nature/README.md) · [PDF · 38 pages](P0_Physical_Nature/P0_physical_nature_of_information.pdf) · [Recalculate the example](../code/P0_Records_and_Reset/README.md)

## P1 · What Should a Detector Record Before the Question Is Known? | 问题揭晓之前，探测器该记录什么？

**This paper shows why a detector that passes all 21 standard pair tests can fall short when only the background frequencies change. | 本文解释了一个反常现象：探测器在 21 组位置对的标准测试中全部达标，只改变其他位置的命中频率，性能就可能跌破目标值。**

- [Read the guide](P1_Detector_Before_Question/README.md) · [PDF · 24 pages](P1_Detector_Before_Question/P1_detector_before_question.pdf) · [Recalculate the example](../code/P1_Detector_Design/README.md)

## P2 · Can a Physical Record Distinguish a Measurement from a Simulation? | 物理记录能区分真实测量和模拟吗？

**This paper compares two archives that retain the same ability to distinguish measurement from simulation. One loses all predictive power for a particular difference between inputs. | 本文比较了两种档案。它们区分真实测量与模拟的能力相同，其中一种却完全失去了预测某项输入差异的能力。**

- [Read the guide](P2_Record_Origin_and_Prediction/README.md) · [PDF · 24 pages](P2_Record_Origin_and_Prediction/P2_record_origin_and_prediction.pdf) · [Recalculate the example](../code/P2_Record_Audit/README.md)

## P3 · What Survives in a Physical Record? | 物理记录中究竟保留了什么？

**This paper shows that two pairs of three-level quantum states can give identical guessing scores at every prior, yet support different levels of accuracy in a probability forecast. | 本文比较了两组三能级量子态，每组各有两个态。无论先验概率如何变化，两组的最优猜对率始终相同，单次测量能达到的概率预测精度却不同。**

- [Read the guide](P3_Qutrit_Test_Curves/README.md) · [PDF · 17 pages](P3_Qutrit_Test_Curves/P3_qutrit_test_curves.pdf) · [Recalculate the example](../code/P3_Qutrit/README.md)

## P4 · What Can a Timestamp Recover from a Quantum Record? | 时间戳能从量子记录中恢复什么？

**This paper shows why learning the time after a measurement can reverse a forecast at one angle and leave the reader completely uncertain at another. | 本文解释了为什么测量后才得知时间，在某个角度能让读者反转判断，换个角度却仍然毫无把握。**

- [Read the guide](P4_Timestamps_and_Quantum_Records/README.md) · [PDF · 37 pages](P4_Timestamps_and_Quantum_Records/P4_timestamps_and_quantum_records.pdf) · [Recalculate the example](../code/P4_Timestamp/README.md)

## P5 · Towards a Unified Theory of Information | 走向统一信息理论

**This paper shows why two observations that tell us nothing about a hidden choice can become essential when a third observation arrives. | 本文说明，前两次观测即使没有透露隐藏的选择，也可能在第三次观测到来时成为判断的关键。**

- [Read the guide](P5_Arithmetic_Tensor_Geometry/README.md) · [PDF · 77 pages](P5_Arithmetic_Tensor_Geometry/P5_towards_uti_atg.pdf) · [Recalculate the example](../code/P5_ATG/README.md)

## P6 · Building a Unified Theory of Information through Arithmetic Tensor Geometry | 通过算术张量几何构建统一信息理论

**This paper shows how a joint audit can require twice as much extra storage while the extra reference saves less work at reset. | 本文说明了为什么联合核验所需的额外存储量可以翻倍，新增参考在复位时节省的功却更少。**

- [Read the guide](P6_UTI_Through_ATG/README.md) · [PDF · 131 pages](P6_UTI_Through_ATG/P6_building_uti_atg.pdf) · [Recalculate the example](../code/P6_UTI_ATG/README.md)
