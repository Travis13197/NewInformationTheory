# P0 · Some Thoughts on the Physical Nature of Information | 关于信息物理本质的几点思考

*The Observer Is the Creator of Record* | *观察者是记录的创造者*

Chuanyang Liu · [PDF · 38 pages](P0_physical_nature_of_information.pdf) · [Code guide](../../code/P0_Records_and_Reset/README.md) · [Python check](../../code/P0_Records_and_Reset/check.py)

> **This paper shows how one stored bit can reproduce every requested event probability yet lose accuracy when forecasting the actual event. | 本文说明，只存一比特就能精确复现各项事件概率，却会在预测本次真实事件时损失精度。**

## What does a copy preserve? | 复制件保留了什么？

An old photograph suggests that a star brightened overnight. A scratch at the star’s position would survive copying just as faithfully. A second copy tells us what the plate shows. What would tell us whether the star brightened?

An exposure log identifies the night to check. Light collected independently that night gives the reader another way to test the observation. Each comparison needs a physical link to the event, and the reader has to know which errors the two observations share.

P0 calls a system an observer when its interaction with a source leaves a record. To make that idea testable, the paper separates two assignments: generate a sample with the right probability, or forecast an event that a referee generates independently on the same trial.

## One bit reproduces all eight sampling laws | 一个比特复现了全部八种采样分布

Two independent fair bits arrive. A public coin chooses which bit to save. Only after storage does an independent query select one of the two positions. The referee’s event has probability 3/4 if the requested bit is one and 1/4 if it is zero. When the position matches, the sampler returns the saved bit. Otherwise it flips a fresh coin. Averaging over the public coin gives exactly the required probability for each of the four inputs and both queries (p. 4, S1).

**A correct sample still leaves uncertainty about this trial. | 采样分布完全正确，本次事件仍有不确定性。** The best probability report on a miss is 1/2. On a hit it is 1/4 or 3/4. The Brier risk is the mean of the squared difference between that report and the actual zero-or-one event. Smaller values indicate better forecasts.

| What the forecaster sees | Mean squared error |
|---|---:|
| Query alone | 8/32 |
| Query, public coin and one saved bit | 7/32 |
| Query and both source bits | 6/32 |

**The saved bit captures half the improvement in squared error: risk falls from 8/32 to 7/32, compared with 6/32 for both inputs. | 这个比特保留了平方误差改善量的一半：风险从 8/32 降至 7/32，掌握完整输入时则为 6/32。**

The stored bit gains about 0.094361 bit under logarithmic scoring relative to the blind forecast. The sampler and forecaster can use different readouts of the same record. Box 1 on p. 7 asks what changes if a single displayed probability has to serve both purposes.

## Access to the environment changes the phase test | 能否访问环境会改变相位判别能力

A pointer can identify a branch while revealing nothing about whether the preparation retained phase coherence. In the balanced cat-box model, compare a coherent preparation with its dephased mixture. Let $g$ be the absolute overlap of the two environmental marks. The trace distance is zero at the meter alone, $g/2$ for the cat and meter together, and $1/2$ under coherent control of the entire specified box with a phase reference (Fig. 3, S8). Each value names a different set of systems the reader controls.

## Erasing the sample and erasing the event cost different amounts | 擦除生成样本与擦除真实事件的代价不同

Even with identical sampling laws, the reader helped generate the sample. Given the same stored bit, coin and query, the conditional entropy is 0.5 bit for the generated sample and about 0.905639 bit for the referee’s event. For degenerate registers under ideal reversible isothermal control, this gap adds $0.405639\,k_B T\ln 2$ to the minimum mean work of resetting the event (S10). Here $T$ is the bath temperature and $k_B$ is Boltzmann’s constant. The comparison excludes restoring the controller.

> **Key insight: A copy preserves a mark. An independent observation can test an inference drawn from that mark. | 核心洞见：复制保留痕迹，独立观测则能检验人们根据痕迹作出的推断。**

## What to check | 如何复核

The independent script enumerates all eight sampling laws and checks the forecast risks. The paper names [physical-information-records](https://github.com/Travis13197/physical-information-records) and `Computational_materials.zip` on p. 15. The script here covers the finite lottery only. P1 takes up the design question: what should the detector save when it cannot anticipate the query?
