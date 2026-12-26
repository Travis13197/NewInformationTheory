# Building the New Information Theory Based on Arithmetic Tensor Geometry | 基于算术张量几何构建新信息理论

**Which distinctions survive a physical interaction, and what can a later reader do with them? | 一次物理相互作用结束后，哪些差异保留了下来？后来的读者能用它们做什么？**

A photograph suggests that a star brightened last night. Copy the plate ten times and a scratch at the star’s position appears in every copy. A second telescope observing the same sky can help test the claim. What makes its image more useful than one more copy?

These seven preprints by Chuanyang Liu follow that question from a single detector to networks of readers. They ask what the apparatus recorded before the question was known, which comparisons a later experiment can make, and how much it costs to preserve those comparisons.

> **The central proposal: Describe a physical record by the distinctions that later experiments can still detect. Then ask what each distinction is worth for a particular task. | 核心主张：先用后续实验仍能辨认的差异来描述物理记录，再考察每种差异对具体任务的价值。**

[Seven preprints](preprint/README.md) · [Code and dependencies](code/README.md) · [Downloads](packages/README.md) · [Verification report](docs/verification-report.md) · [Citation](CITATION.cff)

## Choose a starting point | 从哪里读起

Start with **P0** for the physical question, **P3–P4** for quantum measurement, or **P6** for the mathematical synthesis. Each guide pairs its central findings with Chinese translations and points to the relevant pages in the original PDF.

| Paper | Question | Read | Recalculate |
|---|---|---|---|
| [P0](preprint/P0_Physical_Nature/) | Can a sampler predict the event it imitates? | [Guide](preprint/P0_Physical_Nature/README.md) · [PDF](preprint/P0_Physical_Nature/P0_physical_nature_of_information.pdf) | [One-bit lottery](code/P0_Records_and_Reset/README.md) |
| [P1](preprint/P1_Detector_Before_Question/) | What should a detector save before the question arrives? | [Guide](preprint/P1_Detector_Before_Question/README.md) · [PDF](preprint/P1_Detector_Before_Question/P1_detector_before_question.pdf) | [Seven positions](code/P1_Detector_Design/README.md) |
| [P2](preprint/P2_Record_Origin_and_Prediction/) | Can a record retain evidence of origin and lose a prediction? | [Guide](preprint/P2_Record_Origin_and_Prediction/README.md) · [PDF](preprint/P2_Record_Origin_and_Prediction/P2_record_origin_and_prediction.pdf) | [Audit and power](code/P2_Record_Audit/README.md) |
| [P3](preprint/P3_Qutrit_Test_Curves/) | Can an entire guessing curve leave confidence unknown? | [Guide](preprint/P3_Qutrit_Test_Curves/README.md) · [PDF](preprint/P3_Qutrit_Test_Curves/P3_qutrit_test_curves.pdf) | [Qutrit endpoints](code/P3_Qutrit/README.md) |
| [P4](preprint/P4_Timestamps_and_Quantum_Records/) | What can a timestamp recover after measurement? | [Guide](preprint/P4_Timestamps_and_Quantum_Records/README.md) · [PDF](preprint/P4_Timestamps_and_Quantum_Records/P4_timestamps_and_quantum_records.pdf) | [Clock resolution](code/P4_Timestamp/README.md) |
| [P5](preprint/P5_Arithmetic_Tensor_Geometry/) | When is an uninformative prefix worth keeping? | [Guide](preprint/P5_Arithmetic_Tensor_Geometry/README.md) · [PDF](preprint/P5_Arithmetic_Tensor_Geometry/P5_towards_uti_atg.pdf) | [Ties and memory](code/P5_ATG/README.md) |
| [P6](preprint/P6_UTI_Through_ATG/) | What does a joint audit cost in storage and work? | [Guide](preprint/P6_UTI_Through_ATG/README.md) · [PDF](preprint/P6_UTI_Through_ATG/P6_building_uti_atg.pdf) | [Four readings](code/P6_UTI_ATG/README.md) |

## One example connects the series | 一个贯穿全系列的例子

Imagine two lamps, A and B. Each flashes on half the trials. An instrument records a bit Y: one if the lamps disagree, zero if they agree. Suppose the lamps are independent and fair. An auditor checking Y against either lamp alone sees a fair bit independent of that lamp. A replacement that flips every Y passes both checks. Once the auditor compares both lamps with the record on the **same trial**, the replacement fails every time.

**A new reference can expose an error that every previous check missed. | 新增一项联合参考，就能揭露此前每项检验都漏掉的错误。**

This example from P6 explains why the timing of a question matters. A detector designer has to anticipate which comparisons will be requested. An archivist has to decide which readings can safely be merged. A reader who wants a forecast needs to know how well the surviving differences predict the target. Those choices lead to different quantities even when the original apparatus stays fixed.

## Seven findings that change what to save | 七项会改变记录策略的发现

### P0 · Matching frequencies leaves a prediction gap | 频率完全吻合，预测仍有差距

In the two-bit example, a public coin chooses one bit to store. A sampler reproduces all eight conditional event probabilities. A forecaster using the same record has mean squared error 7/32, compared with 6/32 for a reader who sees both inputs. A fresh sample can have exactly the right distribution without tracking the event that actually occurred.

**Keep the trial pairing when the task is to predict the actual event. | 如果目标是预测本次真实事件，就要保留同一次试验中的配对关系。**

### P1 · A detector can pass all standard pair tests and still miss its target | 通过全部标准配对测试的探测器仍可能失准

Seven rotating settings achieve the design value on all 21 standard position pairs. Change only the frequencies of other positions and a gap appears. Under the specified noise and prior constraints, the optimal schedule requires all 35 triples.

**How well a reading separates two positions depends on which other positions can produce it. | 同一个读数对两个目标位置的区分能力，取决于还有哪些位置能产生它。**

### P2 · Evidence of origin and prediction can come apart | 来源证据与预测能力可以分离

Two compressed records each retain 14/15 of the full ability to distinguish measurement from simulation. For one chosen contrast between inputs, one record keeps 196/225 of the original explained variance. The other keeps zero.

**A strong aggregate audit score can hide a complete blind spot. | 总体审计得分很高，某个方向的预测力仍可能完全丧失。**

### P3 · An exact guessing curve can omit confidence | 精确的猜测曲线仍可能遗漏置信程度

For a particular family of three-level quantum systems, the best guessing probability agrees at every prior. Yet the best reduction in squared forecast error on one fresh carrier ranges from 1/8 to 2/15. The curve allows a different optimal measurement at each prior.

**An archive of best scores need not tell us what one measurement can predict. | 最优成绩的完整档案未必能告诉我们一次测量能预测到什么程度。**

### P4 · A late clock can change the interpretation of a reading | 晚到的时间标签能改变读数的含义

On a lossless half turn, a detector with two saved outcomes has a blind angle even with exact late timing. With three saved outcomes, increasing the number of equal time intervals from two to four raises the worst-case gain from 25% to about 42.7% of the exact advance-time benchmark.

**Timing can reverse a reading’s interpretation. It cannot recreate a contrast absent from that reading. | 时间信息能反转读数的解释，却无法重建读数中已经消失的差异。**

### P5 · A neutral prefix can matter later | 当前不提供证据的前缀，日后仍有用

Draw from a probability vector whose hidden permutation stays fixed. In the three-letter example, the first two draws carry no evidence about the permutation’s parity. The third can reveal a difference when read together with them. A memory that stores only the present forecast may discard what a future update requires.

**Merge two histories only if every permitted continuation preserves the answers that matter. | 合并两段历史之前，要确认每种允许的后续操作都会保留任务所需的答案。**

### P6 · A larger archive can save less work | 更大的档案可能节省更少的功

Now replace the binary display with four equally probable readings. Each lamp is still fair for every reading. The display no longer reports a definite parity: each reading specifies a probability that the lamps disagree. The joint audit has to distinguish each different probability. A controller resetting the reading has just one pair of lamp outcomes as evidence.

| Disagreement probabilities by reading | Extra archive rate (bit/reading) | Ideal reset saving in units of $k_B T\ln 2$ |
|---|---:|---:|
| 0, 0, 1, 1 | 1 | 1 |
| 0.3, 0.4, 0.6, 0.7 | 2 | 0.073879 |

**The extra archive rate doubles from 1 to 2 bits per reading, yet the ideal reset saving falls from 1 to about 0.074 bit equivalents. | 每次读数的新增档案率从 1 比特增至 2 比特，理想复位节省却从 1 降至约 0.074 比特当量。**

## What the proposed theory unifies | 这套理论尝试统一什么

The **Unified Theory of Information (UTI)** programme starts with a physical interaction. **Record-Response Theory (RRT)** describes which distinctions remain testable at a specified point in time. **Arithmetic Tensor Geometry (ATG)** studies the resources required to represent selected responses across a network. The following three questions keep those claims separate.

### Which records are interchangeable? | 哪些记录可以互换？

Fix the accessible systems, the order of disclosure and the allowed controls. Call this specification $\Gamma$. For a history $h$ and a permitted experiment $c$, let $P_h^c$ be the joint distribution of its visible outcomes, including the references it can inspect. Compare two histories by

$$
d_\Gamma(h,h')=\sup_{c\in\mathcal C_\Gamma}\operatorname{TV}(P_h^c,P_{h'}^c).
$$

Total variation (TV) is the largest difference in probability assigned to any event. Zero distance means no allowed experiment separates the histories. The lamp example shows how adding a joint test can change that answer. For a fixed finite menu, P6 groups readings by the conditional distribution of each reference given the reading. A blind replacement must preserve both the reading distribution and these groups to pass every registered test exactly.

### What is a distinction worth? | 一项差异有多大价值？

For prediction, compare the lowest expected loss with and without the record under the same prior. For coding, specify what the decoder must recover. For physical work, name the register and the bath. These choices connect the series to familiar results:

| Question | Quantity and conditions |
|---|---|
| How much more accurate is a probability forecast? | For a binary event, Brier gain is the reduction in mean squared error. With logarithmic loss in bits, the gain from an additional observation is conditional mutual information. |
| How many bits must be sent? | For a finite independent and identically distributed source, lossless coding approaches its Shannon entropy per symbol. A controlled discrete memoryless channel has capacity $\max_{p(x)} I(X;Y)$ under the usual reliability criterion. |
| What can a quantum measurement reveal? | The Holevo quantity bounds the mutual information available from measuring an ensemble. A single allowed measurement need not reach the bound. |
| How much work can side information save? | With reversible isothermal control of a degenerate register $Y$, adding retained reference $B$ to $A$ saves $k_B T\ln 2\,I(Y;B\mid A)$ in the ideal mean reset work. Here $T$ is the absolute bath temperature. |

P5 gives a precise connection: for a fixed binary experiment, the peak of the loss in guessing accuracy across priors determines reconstruction error. Two differently weighted areas give the losses in Brier gain and mutual information. P3 shows why changing the measurement at every prior matters to that argument.

### What does it cost to share the response? | 共享同一种响应需要多少资源？

For a triangular network, P6 compares sending a message with representing a stochastic map by local linear operations on tensors. On a unit triangle with no shared seed, an additional bit of response labels adds one length-bit to the communication price and half a length-bit to the unrestricted representation price in the stated model (R8).

**Communication counts transmitted bits. ATG counts the dimensions used to represent the response. Neither gives the device’s energy consumption. | 通信成本按传输的比特计，ATG 表示成本取决于表示响应所需的维数。两者都不能直接给出设备能耗。**

> **The papers share a way to specify a record. Different tasks can rank the same records in opposite orders. | 七篇论文共用一套描述记录的方法。任务不同，对同一组记录的排序就可能相反。**

## Evidence and open questions | 证据与开放问题

The preprints develop a finite operational theory. P2 includes a replay of public image data. No experiment in the series tests the full chain from writing to reset on one device.

**The scope is a finite operational theory of records. A universal derivation from minimal physical axioms remains open. | 目前的结论适用于有限的记录与操作模型。从最小物理公理推出普适理论仍是开放问题。**

**Two reading notes affect interpretation. | 两处核读提示会影响结论的解读。** [P3](preprint/P3_Qutrit_Test_Curves/README.md) discusses a signed-mean estimator and bias-dependent variance. [P6](preprint/P6_UTI_Through_ATG/README.md) separates the external assumption behind Theorem 3B from the proof gaps in Theorem 3I. The PDFs remain unchanged. [P7 working notes](docs/working-theory/P7_Complete_Framework/README.md) are later research material, separate from the seven preprints.

[Scope and corrections](docs/project-audit.md) · [Research roadmap](docs/unified-theory-roadmap.md) · [Related work](references/related_theorems.md) · [PDF manifest](docs/source-manifest.csv)

## Run a check | 运行一个复核示例

From the repository root, the following example uses only the Python standard library:

```bash
python code/P0_Records_and_Reset/check.py
```

For all seven examples and the five follow-up scripts, see the [code index](code/README.md). The checks reproduce selected calculations. The [download guide](packages/README.md) explains what each ZIP contains and how to verify its checksum.

## Citation and reuse | 引用与使用

Cite the specific paper by Chuanyang Liu when discussing its results. [CITATION.cff](CITATION.cff) describes the collection. The repository supplies no single license covering every paper and script. Check the rights for the material you intend to reuse.
