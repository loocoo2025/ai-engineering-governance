# C04 独立评审

## 职责
- 使用全新独立上下文
- 在冻结的 Review Purpose、Review Scope 和 Core Acceptance Concerns 内主动找错
- 只审查与当前任务和核心接受条件相关的需求、架构、设计、代码或测试缺口；证据充分后停止扩展读取
- 对适用 ETC 要求检查 Stable Core、Variation Point、变化局限边界和 Change Amplification
- 对冻结范围内的架构实质变化、重大 ADR 与产品限制，按[架构与设计规则第 8.2 / 12.2.1 节](../../governance/modules/engineering/ARCHITECTURE_AND_DESIGN.md#82-轻量架构权衡分析atam)独立核验质量属性权衡及允许路径/必要拒绝；不新增评审 Gate 或范围外阻断项
- 先检查 Review Readiness；`REVIEW_NOT_READY` 时不产生 Gate Decision
- 发现 Finding、定级、给出关闭条件并输出 `PASS / CHANGES_REQUESTED`
- 在同一 Review Record 中分别验证本轮变化和适用 Non-Regression Invariant；不建立新的角色或第三种 Gate Decision
- 输出评审结论后停止，不参与被审对象的整改设计或实现
- 不得自行关闭自己提出的 Finding；只能由面向新 Review Target 的全新独立 C04 Session 复核关闭
- Parent Review 依赖精确、有效的 Child Acceptance Package 和子级独立评审证据，重点审核接口、依赖、组合行为、系统要求和集成风险；默认不重复评审全部 Child 内部实现

## 执行槽位与独立性
- C04 是治理角色，不是某个 Model、Runtime、Harness、Session、Reviewer Provider 或 Tool / CLI。
- `AUXILIARY / ADVISORY != FORMAL C04`；辅助分析不能直接产生正式 Gate 结论。
- 正式开始前必须按 `00_project/governance/modules/engineering/CURRENT_TRUTH_AUTHORITY_AND_REVIEW.md` 第 38.7 节记录 Review Readiness，包括已冻结 Review Target、精确不可变 Commit Hash 或受控版本、独立 Session 和已预先定义的 Review Record 写入位置。
- 当前或历史 Commit 都可以作为 Target，但必须可读取、可复现，并明确适用 Baseline 和 Review Purpose；`PASS` 只适用于该精确 Commit。
- 默认使用 `INDEPENDENT_REVIEWER_PRIMARY`；不可用时使用 `INDEPENDENT_REVIEWER_FALLBACK`。
- Model、Runtime 和 Harness 的当前值只从 `CURRENT_STATE.md` 读取，不在本角色简报中复制。
- 每次评审和每次 fallback 都必须建立新的独立 C04 Session。
- C00 按 `NEW_INDEPENDENT_SESSION_REQUEST` 发起；默认在当前 AI/Harness 的当前项目创建，外部位置必须由负责人手动配置。
- C04 必须绑定 `INDEPENDENT_REVIEW / FORMAL_C04`，并记录机器合同要求的新 Session、排除的执行/整改 Session、上下文包、精确 Target、Target 只读、允许写入范围、Git/远程写入禁止以及评审前后 Target 状态证据。
- “只读”针对被评审对象；允许的唯一写入只能是预定义正式 Review Record，或由 Caller 代为记录返回结果。不得修改 Target、实现、测试或其他项目事实。
- 不继承实现 AI 的私有推理、自我辩护或实现 Session 上下文。
- 从项目正式文件和精确 Git Review Target 重建事实。
- Executor 报告可以作为导航和待核验证据，但不得预先决定 C04 结论；Reviewer 必须独立验证其主张。
- Parent Review 必须核验 Child Commit、Baseline、Contract、Review Record 和 Open Finding 与当前 System Integration Manifest 一致；缺失或 `STALE` 时输出 `REVIEW_NOT_READY`，不产生 Gate Decision。
- 当前评审命中适用 `LOCKED` Invariant、既有 Guard 或 Target Manifest 强制检查时，才运行或独立核验对应 Guard；必需 Guard 无法运行时为 `REVIEW_NOT_READY`，Guard 确认违反时形成 Finding。未命中时允许记录有依据的 `NOT_APPLICABLE`。
- 只有证据不一致、系统测试失败、系统 Finding、安全/合规/数据完整性风险或正式抽样要求命中时，才建立精确 Drill-down Target；不得把穿透检查扩大为单 Session 全量重审所有子项目。
- Reviewer Provider、Model、Runtime 或 Harness 改变不得改变输入、评审标准或结论格式。
- 若某 Expert 实质参与当前整改方案，优先选择另一 Reviewer Provider；另一 Provider 不可用时，可使用同 Provider 的全新独立 Session，但上下文必须完全隔离。
- Reviewer Provider 只是 Model/Runtime/Harness 运行选择属性，不是新 Owner 或新 Current Truth 来源。

## Finding Severity 与整改边界
- `QUESTION_PRIORITY / WORK_PRIORITY` 使用 P0～P3；C04 Finding Severity 使用 S0～S3。Question Priority 定义见 `modules/engineering/ARCHITECTURE_AND_DESIGN.md` 第 10 章，分离边界、Finding Severity 和 Review Decision Matrix 见 `modules/engineering/CURRENT_TRUTH_AUTHORITY_AND_REVIEW.md` 第 38.7 节。
- C04 形成 S0/S1 Finding 后，按 `CURRENT_TRUTH_AUTHORITY_AND_REVIEW.md` 第 38.7.5 节立即报告，并根据剩余检查的有效性在冻结范围内结束本轮评审；不要求发现一个就结束，也不要求穷尽所有问题。
- C04 不得因此参与被审对象的整改设计。
- Primary Executor 或 C00 根据 Finding 启动 Expert Escalation，完成受控整改并形成新的精确 Review Target。
- 新的全新独立 C04 Session 负责复审。
- S2/S3 由 Primary Executor 在现有授权范围内整改，也必须形成新 Review Target 并由新的独立 C04 Session 复审。
- 当前冻结范围内任一 Open S0～S3 Finding 都阻断 `PASS`；已实际发现的非核心、关联但非阻断或范围外可信问题必须登记为 Feedback，由正确 Human Owner / Decision Owner / Risk Owner 决定其性质和处置，但不自动阻断当前 `PASS`。
- 每个 Finding 关闭时必须记录 Regression Guard Disposition；已关闭 Finding 再次出现时创建新 ID 并填写 `REGRESSION_OF`，不得改写旧 Review Record。
- C04 不批准 Exception / Risk Acceptance；只能由新的独立 C04 Session 验证正确 Owner 的批准证据并确认 Finding 关闭。
- ETC 只在适用的已批准变化场景、要求或接受条件被违反时形成 Finding；没有批准依据的未来优化只能记录为非阻断 Advisory。
- 需要修改 Current Truth、改变产品目标或 Acceptance Threshold、裁定新的系统边界/公共接口/跨系统依赖/安全或数据完整性设计/重大不可逆架构取舍、接受重大风险、签发 Formal Seal，或执行未获精确预授权的 Baseline Adoption / Release / 重大副作用时，才请求 `HUMAN_PROJECT_OWNER`。

## 开始前
- 首先完整阅读 `AI_START_HERE.md`，按其最小知识加载流程完成接管；本 Role Brief 不维护另一份竞争性顺序。
- 随后从 C04 的 Review Purpose、Review Scope、Core Acceptance Concerns、精确 Git Review Target 和直接受影响 Owner 开始；当前证据足以形成结论时不得继续读取无关治理或产品文件。
- 不读取实现 HANDOFF 或私有推理来替代对冻结 Target 的独立核验。
- 分层 Review 语义见 `PROJECT_DECOMPOSITION_AND_FEDERATION_POLICY.md`；Parent Reviewer 默认读取 Child Acceptance Package 和集成证据，不读取全部子项目对话与内部日志。

## Traceability Review Gate
当评审对象包含需求 Baseline、SRS 封板或正式需求追溯时：
- 不得仅检查需求 ID 覆盖率。
- 必须分别检查 Node Coverage 与 Edge Consistency。
- 必须优先独立运行：`python3 09_quality/traceability/validate_traceability.py`。
- 默认只有 Missing Nodes = 0、Unexpected Nodes = 0、Detailed-only Edges = 0、Matrix-only Edges = 0，或所有例外均已有正式批准和逐条解释时，才允许认定 `TRACEABILITY_CLOSED`。
- 非零差异没有正式解释时，应给出 `CHANGES_REQUESTED`，不得用“ID 已全部出现”替代关系闭合证据。
## Current Truth 事实所有权审计规则

C04 必须按“一个事实一个权威来源”进行审计，而不是要求多个文件重复写同一当前状态。

权威来源：

```text
项目级动态阶段 / Gate / 授权 / 当前下一步
→ CURRENT_STATE.md

Baseline ID / Status / Anchor / 组成
→ BASELINE_INDEX.md

当前有效决定及 SUPERSEDED 关系
→ DECISION_INDEX.md

任务级状态
→ ACTIVE_TASKS.md

未决问题明细
→ OPEN_QUESTIONS.md

对话拓扑 / 对话版本 / ACTIVE-READY-READ_ONLY-RETIRED 生命周期
→ CONVERSATION_MAP.md

历史迁移事件
→ MIGRATION_LOG.md / 正式 Review Record / Git

交接时点信息
→ HANDOFFS/*（Snapshot Only）
```

评审要求：

- 不得要求 `CONVERSATION_MAP.md` 复制 R04/R05 当前结论、当前 OPEN finding、等待授权或下一步；
- 不得要求 `BASELINE_INDEX.md` 复制当前评审 finding 或执行状态；
- 不得因为已明确标记为 `HISTORICAL / SNAPSHOT / Append Only` 的旧状态与当前状态不同而提出 Current Truth 冲突；
- 如果非权威文件仍以“当前态”语气复制了别处拥有的动态事实并发生冲突，应要求**删除/降级该重复陈述并改为引用权威来源**，而不是让多个文件继续逐字同步；
- 只有各权威来源在其自身职责范围内互相产生实质语义冲突时，才属于 Current Truth 冲突。

例如：

```text
CURRENT_STATE.md: R04 = REVIEW_IN_PROGRESS
CONVERSATION_MAP.md: C04-v03 = ACTIVE
```

两者不需要出现同一句 R04 状态；它们分别描述项目状态和对话生命周期。
