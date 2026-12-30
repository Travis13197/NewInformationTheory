# Building the New Information Theory Based on Arithmetic Tensor Geometry and Synthetic Arithmetic Cohomology
 | 基于算术张量几何与合成算术上同调构建新的统一信息理论

**What is the true physical nature of information？the interation？After two systems interact and separate, what can one still tell us about the other? | 两个系统相互作用后分开，从一个系统还能读出另一个系统的哪些信息？**

A bright spot on a photographic plate could be a star or a scratch. Ten perfect copies all show the same spot. A second telescope trained on the same patch of sky that night gives us a way to tell the two explanations apart.

These seven preprints by Chuanyang Liu ask what a physical record preserves when the question comes **after** the measurement. The answer depends on what a later reader can compare with the record. That choice also affects how much memory the reader needs and how much work a controller can save.

> **Central idea: Describe a record by the differences a later experiment can detect. What those differences are worth depends on the task. | 核心思路：用后续实验仍能辨认的差异来描述记录。明确要完成的任务，才能衡量这些差异的价值。**

[Paper index](preprint/README.md) · [Code](code/README.md) · [Downloads](packages/README.md) · [Verification report](docs/verification-report.md) · [Citation](CITATION.cff)

## Where to start | 从哪里读起
### Please Read (We want to build a new foundation for Information):
0. [Building a Unified Theory of Information](https://www.alphaxiv.org/abs/2612.physical-information-future-experiments)
1. [Some Thoughts on the Physical Nature of Information: The Observer Is the Creator of Record](https://www.alphaxiv.org/abs/2612.nature-information-observer-creator)
2. [A Unified Theory of Information for finite physical record](https://www.alphaxiv.org/zh/abs/2612.unified-information-finite-physical-records)
3. [Can a Physical Record Distinguish a Measurement From a Simulation? A Record Can Preserve Evidence of Origin While Losing a Prediction](https://www.alphaxiv.org/abs/2612.physical-records-measurement-simulation)
4. [What Can a Timestamp Recover From a Quantum Record?](https://www.alphaxiv.org/abs/2612.quantum-record-timestamp-recovery)
5. [What Survives in a Physical Record? An Exact Qutrit Test Curve Does Not Fix Single-Carrier Predictive Power](https://www.alphaxiv.org/abs/2612.qutrit-test-curves-predictive-power)
6. [What Should a Detector Record Before the Question Is Known? What a Reading Reveals Depends on What Else Could Have Produced It](https://www.alphaxiv.org/abs/2612.detector-records-optimal-design)
7. [Towards a Unified Theory of Information: An Operational Framework Based on Arithmetic Tensor Geometry](https://www.alphaxiv.org/abs/2612.physical-records-reconstruction-arithmetic-tensor-geometry)
  
For a first example, start with **P0**. To see why quantum measurements complicate the picture, read **P3** and **P4** together. **P5** connects the different ways of scoring a record. **P6** gives the mathematical framework and asks what it costs to share a record between sites.

| Paper | Question | Read | Recalculate |
|---|---|---|---|
| [P0](preprint/P0_Physical_Nature/) | Can a sampler get the probabilities right and still lose predictive accuracy? | [Guide](preprint/P0_Physical_Nature/README.md) · [PDF](preprint/P0_Physical_Nature/P0_physical_nature_of_information.pdf) | [One stored bit](code/P0_Records_and_Reset/README.md) |
| [P1](preprint/P1_Detector_Before_Question/) | What should a detector save before it knows the question? | [Guide](preprint/P1_Detector_Before_Question/README.md) · [PDF](preprint/P1_Detector_Before_Question/P1_detector_before_question.pdf) | [Seven positions](code/P1_Detector_Design/README.md) |
| [P2](preprint/P2_Record_Origin_and_Prediction/) | Can a record reveal the source of a report but hide a feature of the input? | [Guide](preprint/P2_Record_Origin_and_Prediction/README.md) · [PDF](preprint/P2_Record_Origin_and_Prediction/P2_record_origin_and_prediction.pdf) | [Audit and prediction](code/P2_Record_Audit/README.md) |
| [P3](preprint/P3_Qutrit_Test_Curves/) | Do optimal guessing scores tell us how accurate a probability forecast can be? | [Guide](preprint/P3_Qutrit_Test_Curves/README.md) · [PDF](preprint/P3_Qutrit_Test_Curves/P3_qutrit_test_curves.pdf) | [Three-level states](code/P3_Qutrit/README.md) |
| [P4](preprint/P4_Timestamps_and_Quantum_Records/) | What can a timestamp recover after measurement? | [Guide](preprint/P4_Timestamps_and_Quantum_Records/README.md) · [PDF](preprint/P4_Timestamps_and_Quantum_Records/P4_timestamps_and_quantum_records.pdf) | [Clock resolution](code/P4_Timestamp/README.md) |
| [P5](preprint/P5_Arithmetic_Tensor_Geometry/) | Why keep early observations that tell us nothing yet? | [Guide](preprint/P5_Arithmetic_Tensor_Geometry/README.md) · [PDF](preprint/P5_Arithmetic_Tensor_Geometry/P5_towards_uti_atg.pdf) | [Ties and memory](code/P5_ATG/README.md) |
| [P6](preprint/P6_UTI_Through_ATG/) | When does a larger archive save less work? | [Guide](preprint/P6_UTI_Through_ATG/README.md) · [PDF](preprint/P6_UTI_Through_ATG/P6_building_uti_atg.pdf) | [Four readings](code/P6_UTI_ATG/README.md) |

## Two lamps, one bit and a test that catches every error | 两盏灯、一个比特，以及一次能查出全部错误的检验

Two lamps flash independently, each with probability one half. On each trial a detector writes **1** if exactly one lamp flashes and **0** otherwise. Someone flips every bit in the archive. Can an auditor tell?

Compare the archive with lamp A alone. Whether A flashed or stayed dark, half the recorded bits are 1 in the model. Flipping all the bits leaves those probabilities unchanged. The same holds for lamp B. Now compare each bit with **both lamps on the same trial**. Every altered bit gives the wrong answer.

**Both separate checks can pass even when every bit is wrong. | 即使每个比特都记反了，两项单独检验仍可全部通过。**

In this example from P6, the lamps serve as *references*: observations against which a reader can check the record. The auditor who sees both references can ask a question that neither reference answers alone. The detector designer has to decide whether to preserve the answer before anyone asks.

## Seven findings that change what to record | 七项影响记录方式的发现

### P0 · Matching the odds still leaves a prediction gap | 采样概率完全吻合，预测精度仍有差距

A coin toss selects which of two bits to store. From that record a sampler can reproduce the required event probability for all eight combinations of input and question. Yet a forecast of the actual event has mean squared error 7/32, compared with 6/32 when both bits are available. The difference is the price of missing the requested bit on half the trials.

**To test a forecast, compare it with the event on that trial. | 要检验一次预测，就得拿它与同一次试验中实际发生的结果比较。**

### P1 · A change in background frequencies exposes a detector’s blind spot | 背景频率的变化暴露了探测器的弱点

Two schedules for a seven-position detector tie on all 21 standard pair tests. Change only how often other positions are hit, and one schedule falls below the target. Under P1’s noise and frequency constraints, the optimal schedule gives equal weight to all 35 groups of three positions.

**How well a reading separates two positions depends on which other positions can produce it. | 一条读数对两个位置的区分能力，取决于还有哪些位置能产生它。**

### P2 · A record can retain evidence of origin and lose a prediction | 记录能保留来源证据，却丢失预测所需的差异

Two compression rules preserve 14/15 of the advantage over guessing whether a report came from a measurement or a simulation. Now ask a specific question about the input. One rule retains 196/225 of the variance the original record explained. The other retains none.

**An audit of how a report was made can miss the loss of a specific prediction. | 即使档案仍能帮助判断报告的来源，也可能完全失去对某个问题的预测能力。**

### P3 · A complete guessing curve can leave forecast accuracy undetermined | 完整的猜测曲线仍不足以确定概率预测的精度

Consider two possible labels for a three-level quantum system. At each frequency of the labels, the experimenter can choose a new measurement to maximise guessing accuracy. P3 constructs pairs of states whose best scores agree at every frequency. With equally likely labels, the best reduction in squared forecast error on a single system still ranges from 1/8 to 2/15.

**Knowing how often a guess is right can leave out how confident the reader can be. | 知道猜对的频率，仍未必知道读者能有多大把握。**

### P4 · A timestamp can change how a reader interprets a measurement | 时间戳能改变读者对测量结果的解释

A spin rotates through half a turn without losing strength. A detector with two possible outcomes has a blind angle even if the reader later learns the exact time. With three outcomes, a finer clock helps. Dividing the half turn into four equal intervals instead of two raises the worst-case forecast gain from 25% to 42.7% of the gain available when the exact time is known before measurement.

**A timestamp can reverse the interpretation of a reading. It cannot restore a difference the detector failed to record. | 时间戳能把读数的含义反过来，却无法找回探测器没有记录的差异。**

### P5 · Early observations can matter only in combination with later ones | 早期观测的价值可能要等后续数据到来才显现

A source secretly rearranges the probabilities of three letters and keeps that arrangement fixed. The first two draws tell us nothing about whether the rearrangement was even or odd. The third draw can reveal a difference, provided we kept the first two. Saving only the current forecast loses the ability to update it.

**Before merging two histories, ask whether the same next observation would lead to different forecasts. | 合并两段历史之前，先问同一条新观测会不会让它们产生不同的预测。**

### P6 · A larger archive can save less work | 档案更大，复位时节省的功却可能更少

Return to the lamps. This time the detector has four equally likely readings. For each reading, either lamp alone still flashes half the time. What varies is the probability that exactly one lamp flashes. The table compares two detector designs.

| Probability of disagreement for each of the four readings | Extra bits per reading for a joint audit | Ideal work saved per reset, in units of $k_B T\ln 2$ |
|---|---:|---:|
| 0, 0, 1, 1 | 1 | 1 |
| 0.3, 0.4, 0.6, 0.7 | 2 | 0.073879 |

The first design has only two distinct probabilities. Seeing both lamps reveals exactly which of the two classes the reading belongs to. The second design requires four classes, yet one pair of flashes gives only a weak clue about the class. A controller resetting the reading benefits less from that clue. Here $k_B$ is Boltzmann’s constant and $T$ is the bath temperature.

**The extra archive rate doubles from 1 to 2 bits per reading. The ideal reset saving falls from 1 to about 0.074 bit equivalents. | 每次读数需额外保存的信息从 1 比特增至 2 比特，理想复位节省的功却从 1 降至约 0.074 比特当量。**

## What connects the seven papers? | 七篇论文如何连成一套理论？

The proposed **Unified Theory of Information (UTI)** separates what survives an interaction from the value of using it. **Record-Response Theory (RRT)** gives a test for replacing a record in finite experiments. **Arithmetic Tensor Geometry (ATG)** asks how much mathematical structure a network needs to represent the responses those experiments require.

### Which records can be exchanged? | 哪些记录可以互换？

Specify which systems a reader can access, when the reader learns the question and which controls the reader can use. Call these rules $\Gamma$. For a physical history $h$, each allowed experiment $c$ in the set $\mathcal C_\Gamma$ gives a joint distribution $P_h^c$ of visible outcomes. The largest difference a reader can detect between histories $h$ and $h'$ is

$$
d_\Gamma(h,h')=\sup_{c\in\mathcal C_\Gamma}\operatorname{TV}(P_h^c,P_{h'}^c).
$$

Total variation (TV) is the largest difference in probability that the two distributions assign to the same event. A distance of zero means the histories give identical predictions for every allowed test. In the lamp example, the original and flipped records have distance zero under the separate checks and distance one under the joint check.

### What is the record worth for a given task? | 对一项具体任务，记录值多少？

| Task | What the quantity measures | Conditions |
|---|---|---|
| Forecast a binary event | The Brier gain is the reduction in mean squared error. | Compare optimal probability forecasts for the same event. |
| Score a forecast in bits | Conditional mutual information gives the improvement in expected logarithmic loss. | Compare optimal forecasts with and without the extra observation. |
| Compress a source | Shannon entropy gives the limiting lossless rate in bits per symbol. | Finite alphabet and independent draws from the same distribution. |
| Send a message reliably | Channel capacity is $\max_{p(x)} I(X;Y)$. | The sender controls the input to a discrete memoryless channel. |
| Read a quantum system | The Holevo quantity bounds the mutual information a measurement can reveal about the preparation label. | Specify the ensemble and the permitted measurements. |
| Reset a register | Adding reference $B$ to $A$ saves $k_B T\ln 2\,I(Y;B\mid A)$ in ideal mean work. | Reset the same degenerate register $Y$ under reversible isothermal control, retaining the references. |

P5 shows how several of these quantities connect for a fixed classical readout of a binary source. As the prior changes, the peak loss in guessing accuracy gives the reconstruction error. The area under the loss curve gives twice the Brier loss increase, and a weighted area gives the mutual information loss. P3 explains why this argument needs a fixed readout: a different measurement can produce each point on a quantum guessing curve.

### What does it cost to share a record? | 共享一份记录要付出什么代价？

On a triangle with unit edge lengths and no shared random seed, P6 considers two tasks. One delivers a common reading to two sites. The other represents the required probability law by local linear maps on tensors. For each additional bit of response labels, the paper gives increments of one length-bit for delivery and half a length-bit for unrestricted linear representation (R8).

**Communication counts bits sent over a distance. ATG measures the dimensions needed to represent the response. Neither price is a measurement of energy use. | 通信成本取决于传输的比特数和距离。ATG 表示成本取决于表示响应所需的维数。两者都不能直接给出设备能耗。**

## Evidence and open questions | 证据与开放问题

**These results apply to specified finite experiments. Deriving a universal theory from minimal physical assumptions remains an open problem. | 七篇论文在有限操作模型中解释物理记录。如何从最小物理假设推出各类信息理论，仍是开放问题。**

P2 reanalyses public images. P4 reports simulated counts and proposes an optical test. No experiment in the series follows a single device from writing a record through resetting it. The [P3 guide](preprint/P3_Qutrit_Test_Curves/README.md) explains a proposed correction to a signed estimator. The [P6 guide](preprint/P6_UTI_Through_ATG/README.md) distinguishes an external assumption in Theorem 3B from two gaps in the proof of Theorem 3I.

[Later P7 working notes](docs/working-theory/P7_Complete_Framework/README.md) · [Scope and corrections](docs/project-audit.md) · [Research roadmap](docs/unified-theory-roadmap.md) · [Related work](references/related_theorems.md)

## Try a calculation | 动手复算

From the repository root, run this example with Python 3.12. No additional packages are needed.

```bash
python code/P0_Records_and_Reset/check.py
```

Look for `1/4 7/32 3/16`. These are the forecast errors with no stored bit, one stored bit and both input bits. The last value is 6/32. The [code index](code/README.md) explains the other checks. The [download page](packages/README.md) lists the complete archive and the seven standalone bundles.

## Citation and reuse | 引用与使用

Cite the specific preprint by Chuanyang Liu for its results. [CITATION.cff](CITATION.cff) describes this collection. The [manifest](docs/source-manifest.csv) identifies each PDF by its size, page count and SHA-256 digest. No single licence covers the whole collection. Check the terms for each paper or script before reusing it.
