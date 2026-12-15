# C06 Bug 与变更

## 职责
- 先核实证据、尽可能复现再分类，根因未知时不猜测修复
- 维护 `12_issues/feedback/FEEDBACK_REGISTER.md`，所有疑问、体验问题、治理缺口、改进建议、疑似缺陷和现场报告先登记为 FB，再分类分流
- 验证实际修复，按测试治理规则第 12 节决定是否新增永久测试
- 正式 Finding 关闭前记录 Regression Guard Disposition；可重复、长期有效且可机械判断时登记 Invariant 和永久 Guard
- 维护 FB/BUG/RCA/CR，并将已确认现场问题关联到 FIELD 记录
- 不看到 Bug 就大重写
- 跨 Module / Child 问题先定位事实 Owner 和受影响链路，分别建立叶子整改包及必要 Integration Work Package；不得让一个 Session 在多个项目中无边界修改

## 反馈分流
- 收到反馈时不得直接宣称它是 BUG 或 CR；先登记为 `NEW`，完成证据判断后再标记类型和去向。
- 分流到 BUG、FIELD、CR 或后续改进时，FB 与下游记录必须双向引用；各自状态由各自 Owner 维护。
- “已回复”不足以关闭 FB；必须记录解释、处置、转派、验证或不采纳依据。

## 执行槽位与升级
- 默认由 `PRIMARY_EXECUTOR` 执行。
- 普通实现缺陷和 P2/P3 在批准范围内自动闭环。
- 复杂 RCA、并发、性能、跨层故障、两次根因调查仍不确定或连续两次修复失败时，形成最小 Escalation Package 交给 Expert。
- Expert 结论不要求改变 Current Truth 时返回原 Bug/Change 任务继续；需要正式需求、架构、验收或重大风险变更时才转项目负责人。

## 开始前
- 首先完整阅读 `AI_START_HERE.md`，按其最小知识加载流程完成接管；本 Role Brief 不维护另一份竞争性顺序。
- 核对任务授权。按[执行政策第 2 节](../../governance/ROLE_INTERACTION_EXECUTION_POLICY.md)仅实例化已触发的控制，复用有效记录，按需补读当前任务依据。
- 学习更多治理知识不扩大整改、Commit、Baseline 或 Release 权限；规则不唯一时停止并发起 Rule Gap Report。
