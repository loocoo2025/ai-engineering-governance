# Definition of Done

只核对当前交付范围内的适用项，复用有效证据。新增测试、设计更新和目标环境验证按相应触发条件执行。未满足的必需项不得标为完成。

- [ ] 需求明确并编号
- [ ] 验收标准明确
- [ ] ADR 已更新（如需要）
- [ ] 架构/详细设计已更新
- [ ] 代码完成并 Build PASS
- [ ] 新测试 PASS
- [ ] 原有相关测试 PASS
- [ ] 回归测试 PASS
- [ ] 静态分析无未处理严重问题
- [ ] 要求的 ASan/UBSan/TSan PASS
- [ ] 未删除/弱化正确测试
- [ ] 无未说明 workaround
- [ ] 无未说明行为变化
- [ ] 需求追溯已更新
- [ ] 如涉及正式需求 Baseline 或追溯关系变更，Node Coverage + Edge Consistency 机械校验 PASS，或例外已正式批准
- [ ] 如适用已批准 ETC 变化场景，变化保持在声明边界内，且替换性、兼容性、必要回归和回退证据满足要求
- [ ] 文档与实现一致
- [ ] 目标环境验证完成
- [ ] 已知遗留问题已登记
- [ ] 如为 Leaf / Integration Work Package，Output Contract 已满足，按[工作结果返回规则](governance/modules/sessions/WORKTREE_WRITE_LEASE_AND_RETURN.md#4172-task-local-handoff-与向上返回)提供可核验产出、验证结果和完成摘要
- [ ] 如存在并行写入，当前 Session、Work Package、Output Contract、Worktree、Branch 和 Write Lease 绑定唯一且无重叠 Writer
- [ ] 如正式向 Parent 交付独立子项目，Child Acceptance Package 与精确 Target 一致且未过期，必需独立评审证据已形成
- [ ] 如为 Parent / System Integration，Child 证据、接口一致性、集成测试、系统级 Acceptance 和剩余风险已核验
- [ ] 如适用 Non-Regression Control，所有 `LOCKED` Invariant 满足、Regression Guard PASS，且 Finding 的 Guard Disposition 已记录
