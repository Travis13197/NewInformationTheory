# P0 · Some Thoughts on the Physical Nature of Information | 关于信息物理本质的几点思考

*The Observer Is the Creator of Record* | *观察者是记录的创造者*

Chuanyang Liu · [PDF · 38 pages](P0_physical_nature_of_information.pdf) · [Run the example](../../code/P0_Records_and_Reset/README.md) · [Python source](../../code/P0_Records_and_Reset/check.py)

> **This paper shows how one stored bit can reproduce the exact odds of an event even when two bits would give a more accurate forecast. | 本文说明，只存一个比特就能精确复现事件发生的概率，但预测本次事件时，精度仍比掌握完整输入时低。**

## What does a copy tell us? | 复制件能告诉我们什么？

A bright spot appears on an old photographic plate. Did a star brighten that night, or did someone scratch the plate? Every good copy will preserve the spot. None can settle the question on its own.

An exposure log tells us which night to investigate. An independent photograph from that night can test the claim about the star, provided the two images do not share the same source of error.

P0 uses *observer* in a physical sense. The plate acts as an observer because its interaction with light leaves a readable trace. To ask what that trace preserves, the paper gives a reader two different jobs: generate an event with the right odds and forecast an event that a referee generates on the same trial.

## One bit gets the odds right for every question | 只存一个比特，每个问题的采样概率都能算对

A source produces two independent fair bits. A public coin toss picks one to store. The reader knows which position was saved. Only then does an independent query select a position. If the requested bit is 1, the referee’s lamp flashes with probability 3/4. If it is 0, the lamp flashes with probability 1/4. The referee uses fresh randomness.

Suppose the requested bit is 1. Half the time the reader saved it and can output 1. The other half of the time the reader tosses a fresh coin. The chance of outputting 1 is exactly $1/2+(1/2)(1/2)=3/4$. The same rule gives 1/4 when the requested bit is 0. It works for all four input pairs and both questions (p. 4, S1).

**Matching the odds does not tell the reader whether the referee’s lamp will flash on this trial. | 即使采样概率完全吻合，读者仍无法确定裁判的灯这一次会不会亮。**

A forecaster has to report a probability. When the saved position matches the query, the best report is 1/4 or 3/4. When it misses, the best report is 1/2. The Brier risk is the average squared difference between the forecast and the actual outcome, coded as 0 or 1. Lower is better.

| Information available to the forecaster | Brier risk |
|---|---:|
| Question alone | 8/32 |
| Question, saved position and one bit | 7/32 |
| Question and both input bits | 6/32 |

**One bit cuts the error by 1/32. Both bits cut it by 2/32. | 相比盲猜，保存一个比特能将均方误差降低 1/32，保存两个比特则降低 2/32。**

Under logarithmic scoring, the same record improves on the blind forecast by about 0.094361 bit per trial. These results allow the sampler and forecaster to use the stored bit differently. Box 1 (p. 7) asks what changes if one displayed probability must serve both purposes.

## Access to the environment changes what a quantum record reveals | 能否读取环境会改变可获得的量子证据

In the cat-box thought experiment, the pointer can indicate which branch it records. A different question asks whether the preparation preserved a relative phase between branches. The pointer alone gives identical statistics for a coherent preparation and its dephased mixture.

Trace distance measures how well the two preparations can be distinguished. Let $g$ be the magnitude of the overlap between the two environmental states. In the balanced model, the distance rises from zero at the meter alone to $g/2$ for the cat and meter together. With a phase reference and coherent control of the entire specified box, it reaches $1/2$ (Fig. 3, S8). The result depends on precisely which systems the reader can access.

## Erasing the sample takes less work in this model | 在这个模型中，擦除生成的样本更省功

The same stored record tells the controller more about the sample it helped generate than about the referee’s event. Given the saved bit, its position and the question, the conditional entropies are 0.5 bit for the generated sample and about 0.905639 bit for the event.

For registers with equal-energy logical states, reversible isothermal control turns that gap into a difference of $0.405639\,k_B T\ln 2$ in minimum mean reset work (S10). Here $T$ is the bath temperature and $k_B$ is Boltzmann’s constant. The comparison covers the target register alone. Restoring the controller is a separate cost.

> **Key insight: A copy tells us what the first instrument recorded. An independent observation can test whether the first instrument was right. | 核心洞见：复制件告诉我们第一台仪器记录了什么。独立观测则能检验原来的记录是否准确。**

## What the code checks | 代码复核范围

The [local script](../../code/P0_Records_and_Reset/check.py) enumerates the eight input–query cases and checks the forecast errors. The paper names a separate [author repository](https://github.com/Travis13197/physical-information-records) and `Computational_materials.zip` on p. 15. P1 takes up the design problem: which distinctions should a detector preserve before it knows the question?
