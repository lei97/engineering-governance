> **English summary.** Candidate research direction, not yet verified. The question is how the discovery, formation, judgment, review, and revision of engineering knowledge can become observable, traceable, and verifiable engineering activity as software evolves. The hypothesis: where raw evidence is hard to reacquire, knowledge reconstruction is expensive, or a wrong judgment is costly, explicitly recording claims, grounds, applicability, and judgment history may lower total cost or improve reliability compared with keeping raw evidence alone. It proposes a deterministic impact analysis that only raises review items and never rules on truth or adoption, and names its own falsification condition. The current decision is to archive the direction without changing the Schema or starting a new experiment. The body is the archived final draft and is kept in its original language. The v0.2 Economy principle adopts the reconstruction-versus-persistence trade-off as a judgment, not as a mechanism.

# 工程知识与软件的共同演进

**状态：候选研究方向，尚未验证。**

## 1. 研究问题

软件持续演进过程中，如何使工程知识的发现、形成、判断、复核与修订成为可观察、可追溯、可验证的工程活动？

研究问题分为三个方面：

- **知识表达**：我们知道什么，依据是什么？
- **知识判断**：已有知识在当前工程情境中是否适用？
- **知识维护**：工程发生变化后，哪些判断需要重新进行？

## 2. 核心假设

在原始证据难以重新获取、知识重建成本较高或判断错误后果较大的情境中，相对于仅保存原始证据，显式记录知识主张、成立理由、适用情境和判断历史，可能降低后续工程活动的综合成本，或改善判断质量与工程可靠性。

## 3. 候选机制

- 分离知识主张、证据、工程情境、判断与授权。
- 显式表达支持理由及其依赖关系，区分必要前提与独立支持路径。
- 区分未知、已确认否定、失去支持与被反驳。
- 对已记录的证据与工程情境变化，通过确定性影响分析触发复核。新证据与反例的发现依赖其他工程活动，不属于该确定性机制的覆盖范围。
- 保留历史判断及其形成时能够取得的证据，不以事后知识直接否定当时判断的合理性。
- 将证据确认与知识采纳作为不同的责任记录。

确定性分析仅产生待复核事项，不直接裁定知识真实性、适用性或采纳状态。

## 4. 验证方法

优先对确定性影响分析进行离线评价，在预先明确的覆盖范围内分别记录：

- 失效漏报率。
- 复核噪声率。
- 必要复核漏检率。

覆盖范围之外的失效事件单独记录，不计入机制内部的漏报率，但纳入整体工程可靠性评价。

根据离线结果与实际工程需求，再决定是否开展 Agent 对照。

以仅保存原始证据、按需重新推导知识作为竞争基线，比较知识维护机制带来的增量收益。综合评价证据获取、知识重建、记录维护、复核成本，以及错误、遗漏和返工造成的损失。

## 5. 否定条件

在目标情境中，如果知识记录与维护相对于仅保存原始证据没有降低综合工程成本，也没有改善判断质量或工程可靠性，则不支持在该类情境下采用这一机制。

## 6. 后续观察线索

通过真实工程活动关注以下事件：

- **知识不可恢复**：原始证据已经丢失或难以重新取得。
- **知识重建昂贵**：恢复已有认识需要明显的重复分析成本。
- **知识错误迁移**：历史经验被错误应用于新的工程情境。
- **知识维护负担**：记录、复核和维护知识产生了额外工程成本。

观察记录应区分实际现象、可回查证据和待验证解释。

## 7. 当前决策

本研究方向作为独立候选思路归档，不改变 E003 的实验结论。

当前不修改正式 Schema，不迁移实验知识，不引入自动传播机制，不启动新的对照实验，也不作出正式架构承诺。

后续是否继续研究，由真实工程事件及其证据决定。

## 归档来源

以上为参考对话最后一轮给出的最终归档稿。候选方向独立于已收口的 E003，实际工程现象沿用现有观察模板。

[参考对话](chatgpt-conversation://6b0141a3-4e6c-83ec-8546-2139db0306b6) · [最后五轮对话原文](archives/2026-11-24-engineering-governance-skill.md) · [E003 阶段复盘](../experiments/E003-knowledge-graph/retrospective.md) · [工程观察](../observations/README.md)

## 讨论脉络

| 轮次 | 保留的认识 |
| --- | --- |
| 1 | 观察只记录自然发生的工程事件。区分事发时可取得的材料与事后发现的材料。 |
| 2 | 对历史证据进行完整性检查时使用固定提交。目标版本的锚点变化和依赖变化用于识别待复核事项。统一模型、自动传播及纳入 Skill 属于评审中的候选建议。 |
| 3 | 适用性记录为在特定情境和已有证据上的判断。理由内部的前提同时满足，多条独立理由可各自支撑主张。离线评估区分实际失效集合与必要复核集合。 |
| 4 | 新证据与反例可以触发复核，旧依赖未必能发现它们。对 `missing origin` 的机制判断需要确认记录进入 `records`、`origin` 是字符串、已知它非自身 ID、目标未入索引，并实际到达检查。如果主张是 CLI 对外诊断，还要核对诊断是否发布。 |
| 5 | 确认仅保存原始证据并按需重建为竞争基线。覆盖范围外的失效单列，纳入整体工程可靠性评价。 |

前几轮的建议和示例体现了讨论过程，以最后一轮归档稿确定本轮候选范围。
