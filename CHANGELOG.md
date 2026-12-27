# 变更日志

## [0.4.0] - 2026-12-27

- 增加可选 APLS 本地核对入口，区分规则结论与实际执行证据。默认保持 DOCUMENT_BASED，内置参考快照不变。
- 通过受信工具锁选择实现适配器。接口、证据和判定含义兼容时，采用项目可以独立升级工具或增加适配器，无需修改框架。
- 规则违规结论与判词、候选值或预期矛盾时返回证据不足。独立增量复审已关闭 F-GOV013-01。

## [0.3.2] - 2026-12-25

> 正式版本。发布内容以 v0.3.2 Tag 和 GitHub Release 绑定的精确 Commit 为准。独立 C04 已通过本次实质治理候选及直接回归。

- C01 使用适用的六要素质量属性场景和既有需求引用；C02 对新架构、实质变化及重要 ADR 采用 ADD 与轻量 ATAM，C04 在现有范围独立核验，C05 验证有依据的关键预测。
- 在既有产品限制依据规则上增加最小必要拦截：保证合法操作可达，按实际风险选择允许、提示、恢复/延后、确认或阻断，保留适用的强制保护及正确批准权；按交付环境双向验证。
- 复用既有角色、产物、ADR、ETC、评审、接受与测试制度，不增加角色、Gate、固定表单或未经批准的阈值，不要求回溯重做未变化架构。

## [0.3.1] - 2026-12-20

> 正式版本。发布内容以 v0.3.1 Tag 和 GitHub Release 绑定的精确 Commit 为准。

- 新增或收紧产品限制时反查依据。区分强制要求、客观技术限制、建议和假设，防止 AI 擅自设置目标环境无法满足的使用前提。
- 独立评审检查未经批准且妨碍约定功能的限制。按实际交付条件验证允许的操作能完成、必要的拒绝仍有效。沿用已有流程，不增加审批或表单。

## [0.3.0] - 2026-12-15

> 正式版本。发布内容以 v0.3.0 Tag 和 GitHub Release 绑定的精确 Commit 为准。

- 复用现有设计和验收依据，按风险选择验证范围，移除固定测试数量和普通任务的重复问答。
- 区分失败、结果未知与根因未知。仅在重复执行安全且策略允许时有限重试。
- 分开管理 AI 操作权限、调试权限和产品用户权限，验收实际效果。
- 多 Agent 继续默认关闭。区分只读协助、可复核的差异交付和正式子项目接受，保留并行写入隔离与独立 C04。
- 按一次明确批准生成各动作的独立合同并预检。压缩或升级后仅恢复必要上下文。

## [0.2.3] - 2026-12-10

> 正式版本。发布内容以 v0.2.3 Tag 和 GitHub Release 绑定的精确 Commit 为准。

- 拟以安全为由限制接口功能或改变生效条件时，先说明具体风险与影响，由项目负责人决定。验收确认已批准的可观察结果和实际生效证据。
- 缺资料只暂停直接依赖的工作。仍有批准依据的实现和离线验证继续，实板及真实环境证据在对应联调或验收需要时取得。
- 持续 C00 在当轮把已确认的变化写回权威文件，按依据更正过时引用并保留历史。会话压缩后按需核对当前任务所需的决定、授权和验收关口。

## [0.2.2] - 2026-11-29

> 正式版本。发布内容以 v0.2.2 Tag 和 GitHub Release 绑定的精确 Commit 为准。

- 正式追溯校验至少应识别一个 SYS / NFR / IF 需求。零识别时返回失败，并提示检查输入和 Markdown 格式。
- 治理升级先核对保障政策的强制 C04 触发项，再检查项目或目标 Manifest 的额外评审要求。
- PLC/MCU Profile 明确关键状态的成立证据、失效条件和证据不足时的动作许可，区分未知与已确认不成立。
- PLC Profile 增补目标 CPU 指令语义、PLC/HMI 联调、停机恢复、共享输出和台架证据的按需核查。

## [0.2.1] - 2026-10-29

> 正式版本；发布内容以 v0.2.1 Tag 和 GitHub Release 绑定的精确 Commit 为准。

### 评审减负
- 修正开发方法、Bug 闭环和实现验证中的无条件完整验证/全量 CI 表述，统一采用受影响验证、必要回归与有效证据复用。
- 明确阶段独立质询不自动形成正式 C04；同一精确 Target 可合并兼容的触发事件，任务层级不自动增加 Gate。
- S0/S1 立即报告并停止受影响推进；允许在冻结范围和已有预算内完成仍有效的独立检查，不机械地发现一个即结束，也不要求穷尽所有问题。
- 治理维护与等价检查实现的非触发边界按实际控制语义判断；不改变 Locked 声明/Guard 定义、独立性、Finding 关闭、权限或接受阈值。

### 可选附件
- 正式随包交付 `docs/profiles/PLC_ENGINEERING_PROFILE.md` 和 `MCU_ENGINEERING_PROFILE.md`，分别补充 PLC 扫描/现场维护及 MCU 时限/资源/并发约束。
- 两份 Profile 需项目明确采用并按需加载；升级不覆盖已有项目约束，不自动增加路由、RTOS、代码生成或测试负担。

## [0.2.0] - 2026-09-24

> 正式版本；发布内容以 v0.2.0 Tag 和 GitHub Release 绑定的精确 Commit 为准。

### 简化
- RC 后收口：动态事实在文件内外只维护一次；叙述引用状态，工具展示副本不成为新 Owner。
- 完成和发布规则移除无条件全量验证口径，按影响范围、风险和有效证据采用最小充分验证。
- 工作切片以首次上下文压缩前完成闭环为规划目标，不设新 Gate 或 Token 台账。
- 所有治理学习、升级和 Baseline Relearn 改为按需加载：先匹配目录级排除条件和最小路由，当前信息足够时立即停止。
- 治理升级改为“当前精确版本 + 目标精确版本 + 累计 Delta + 目标 Manifest”，不再逐版本重放、全仓重学或重审未变化文件。
- Dynamic Role Profile、Knowledge Manifest、Interaction / Authorization Contract、Task / Worktree 等控制只在触发条件成立或负责人选择采用时实例化。

### 评审与问题处置
- RC 后澄清：纯评审结果归档、引用状态与派生索引同步采用来源 Hash/差异及引用一致性检查，不因记录动作递归触发 C04；PASS 仍绑定原精确 Target。
- 后续评审包显式填写排除项；关闭复审聚焦原关闭条件与直接回归，按实际接受影响区分 Finding 与措辞偏好。
- C04 聚焦冻结 Review Scope 内与当前任务和核心接受条件相关的 Finding；实际发现的其他可信问题进入 Feedback，不自动阻断当前 `PASS`。
- 是否构成产品问题、是否修复、延期、接受风险或不处理，最终由正确 Human Project Owner / Decision Owner / Risk Owner 裁定。
- Non-Regression Guard 改为风险与成本成比例，仅保护重复、高影响、长期有效且可机械判断的关键问题。
- 增加 `No Baselined Code Without Recoverable Design Intent`：正式 Baseline 的新增或行为变更代码必须保留与风险相称的设计意图，普通实现代码不得成为关键系统语义的唯一隐式规范来源；Brownfield、Spike、紧急修复和生成代码按受控例外处理。

### 可选 APLS
- 在 `optional/apls/` 随附精确 Commit 固定的 APLS 0.1 说明书、Schema 与参考编译器。
- APLS 默认禁用；只有显式选择 `APLS_ENABLED` 才按需读取、构建或运行，不改变 C00～C06、Current Truth、权限或正式 Gate。

### 可选 Multi-agent
- `MULTI_AGENT_MODE` 默认 OFF，负责人可启用 AUTO_DELEGATE；Root 将独立切片交由 Subagent，保留强依赖工作并负责集成和必要验证。
- 复用既有任务、权限继承、独立 Worktree 和证据机制，不增加岗位，不把普通 Subagent 视为正式 C04。

## [0.1.9] - 2026-09-14

> 正式稳定版本；Tag、GitHub Release 与完整 Commit 必须保持一致。

### 新增
- 增加 Non-Regression Control 权威规则、机器可读 Invariant Contract、无第三方依赖验证器及其最小回归测试。
- 增加 Finding→Invariant→Regression Guard 闭环，以及 `REGRESSION_OF` 单调历史关系。
- 增加 C04 的 Current Change Validation 与 Non-Regression Validation 两个证据维度，最终 Gate Decision 仍保持 `PASS / CHANGES_REQUESTED`。
- 增加所有 `FRAMEWORK / PROJECT` Invariant 的 Supersession fail-closed 检查，禁止 `SUPERSEDED → PROPOSED` 产生错误 PASS。

### 变更
- Authorization Contract 补齐 `dispatch_limit`，并机械锁定 `ONE_INDEPENDENT_SESSION → dispatch_limit: 1 + NO_AUTOMATIC_RETRY`。
- 正式 C04、Finding 关闭和 Release 前必须运行适用 Locked Invariant Guard；无效验证为 `REVIEW_NOT_READY`，确认违反为 Finding。

### 兼容
- 不改变 C00～C06、Current Truth、Baseline、Traceability、Testing Governance、Worktree 或 Release Owner。
- 不追溯改写历史 Review Record；不把所有 Finding 自动锁定；下游产品事实只进入项目自己的 Invariant 区域。

## [0.1.8] - 2026-09-13

> 正式稳定版本；Tag、GitHub Release 与完整 Commit 必须保持一致。

### 新增
- 增加官方 GitHub 主发布源与 Gitee 镜像配置，以及 C00 Session 启动时的只读稳定版本检查和中英文双语更新提醒。
- 增加用户导向的受控更新入口；负责人明确选择后复用既有跨版本升级协议，不进行后台静默自更新。
- 增加 `GOVERNANCE_ROUTER.yaml`、Startup/Engineering/Session Domain INDEX 和按语义拆分的原子规则文件。
- 增加可选 APLS C02 Design Allocation，固定官方发布源和精确受支持版本，并定义 Verified IR 下游合同。

### 变更
- `AI_START_HERE.md` 收缩为每个 Session 唯一完整必读的最小治理内核；其余治理知识按 Role、Task、Action、Gate、Risk 和已启用集成加载。
- 原工程总则和多会话大文件改为旧路径/旧章节兼容入口；历史引用继续有效，不再要求新任务全文加载。

### 兼容
- 更新检查不修改项目、不改变 Current Truth，也不授权 Breaking Change、Push、Release 或其他远程副作用。
- 既有项目默认 `DOCUMENT_BASED`，不会自动启用或依赖 APLS；C00～C06、C04 Decision Matrix、Traceability、Testing Governance 和 Release Gate 不变。

## [0.1.7] - 2026-09-11

> 正式稳定版本；Tag、GitHub Release 与完整 Commit 必须保持一致。

### 新增
- 增加 `SINGLE_PROJECT / MODULAR_PROJECT / FEDERATED_PROJECT` 三种项目结构模式和递归 Work Package 分解。
- 增加 Parent–Child Project Contract、Child Acceptance Package、System Integration Manifest 和当前 Project Structure Map。
- 增加单写入 Session、单活动 `LEAF_EXECUTION / INTEGRATION` Work Package、单 Output Contract、单 Git Worktree、单活动 Writer 的执行绑定。

### 变更
- 多个并行写入 Session 必须使用独立 Worktree 和 Branch；同一 Local Working Directory 同时只能有一个 Writer。
- Context Handoff 只接续当前未完成叶子/集成任务的最小上下文，并显式转移 Write Lease。
- Parent Review 改为依赖有效 Child Acceptance / Independent Review Evidence，聚焦接口、集成、系统级接受和组合风险；不默认重审所有 Child 内部细节。
- 分层 Testing Governance 复用仍有效的 Child Evidence，只补系统集成、Acceptance 与必要风险回归。

### 兼容
- 既有项目默认保持 `SINGLE_PROJECT`，不追溯重写历史任务、Review Record 或 Handoff。
- 不改变 C00～C06、Current Truth、C04 Decision Matrix、Traceability、风险驱动 Testing Governance、授权边界或 Release Gate。

## [0.1.6] - 2026-09-04

> 正式稳定版本；Tag、GitHub Release 与完整 Commit 必须保持一致。

### 新增
- 增加面向项目负责人的人机协作及审批可理解性权威规则，禁止在未解释路线、阶段、产物用途、风险、选项和授权边界时只询问“是否批准”。
- 增加通用反馈登记表和明细模板，支持疑问、体验问题、治理缺口、改进建议、疑似缺陷和现场报告先登记、后分类分流。
- 将 ETC（Easier To Change，更容易变更）升级为正式质量属性、设计输入和评审判据，定义 Stable Core、Variation Point 与 Change Amplification。

### 变更
- PRD、SRS、架构、详细设计、测试和 Review Template 增加可追溯的 ETC 输入、局限边界、替换性/兼容性验证和 C02/C04 检查。
- 通用 FB 当前状态改由 `12_issues/feedback/FEEDBACK_REGISTER.md` 唯一维护；现场反馈模板仅承载分流后的 FIELD 记录。
- Human Determination 的既有字段和授权语义保持兼容，并新增 5 项必填解释字段与输出前检查。
- 机器可读治理合同 Schema 升级为 `1.1`，新增审批可理解性约束和反馈工作流枚举。

### 兼容与升级
- 不改变 Current Truth、C00～C06、C04 Decision Matrix、V 模型、ADR、Traceability、风险驱动 Testing Governance 或产品事实。
- 既有项目不追溯重写历史产物；以后新建或实质修改的产物按适用 ETC 场景补齐证据链。
- 正式采用时新增审批可理解性 Authority、反馈 Register / Template，并执行 Baseline Relearn；具体迁移要求见候选 Release Notes。

## [0.1.5] - 2026-08-29

> 正式稳定版本；Tag、GitHub Release 与完整 Commit 必须保持一致。

### 新增
- 增加岗位交互与可执行治理权威政策，以及对应的机器可读治理合同目录。
- 增加 Dynamic Role Profile、Knowledge Manifest、Rule Gap、Interaction Contract / Operation 和通用 Authorization 生命周期。
- 增加 `INDEPENDENT_REVIEW / CONTEXTUAL_REVIEW / SELF_REVIEW / HUMAN_DETERMINATION` 四条审核与裁决运行线。
- 增加只保留给 Human Project Owner 的 Formal Seal，以及 `PROCEDURAL_FALLBACK / TOOL_ENFORCED` 双执行保障模式。
- 增加正式 Task 状态转换矩阵和 C04 独立性证据字段。

### 变更
- 稳定分离规则扩展为 `Role != Model != Runtime != Harness != Session != Tool`；C00～C06 仍为固定标准岗位。
- 项目启动改为最小必要知识加载、按需检索和规则缺口失败关闭，不再要求每个岗位默认读取全部治理文件。
- 逻辑 C00 在 Model / Runtime / Harness 切换时保持连续；物理上下文根据证据执行 Knowledge Continuation Check 或 Baseline Relearn。
- Baseline Adoption 仍允许 C00 执行，但只限正确 Owner 对精确 Candidate 和 `BASELINE_ADOPTION` Action 完成预授权、必要 Gate 已通过且 Current Truth 未变化的情形。
- 新系统边界、公共接口、跨系统依赖、安全/数据完整性设计和重大不可逆架构取舍统一进入 Human Determination。

### 修复
- 独立 Session 请求改为分别表达 Session 创建、正式 C04 Dispatch 与真实 Model 调用的适用授权，并对 `NOT_APPLICABLE` 进行失败关闭校验。
- Dynamic Role Profile 机器合同补齐当前或适用 Gate 与适用事实 Owner 绑定及其就绪性校验。
- Requirement、Architecture、Design 与 Code Review Template 统一支持 Finding 的 `Default Route` 字段。

### 兼容与升级
- 不改变 Current Truth、One Fact One Owner、C00～C06 基本职责、V 模型、ADR、Testing Governance、Traceability、C04 Finding/Decision Matrix 或既有产品事实。
- 从 v0.1.4-beta.1 采用时必须增加两个新治理 Authority / Contract 文件，生成当前 Dynamic Role Profile / Knowledge Manifest，选择 Enforcement Mode，映射现有 Task 状态，并补齐当前 Interaction / Authorization。
- 本版本改变启动、权限、交互、Review Line、Task 和 Session 连续性语义；正式采用后 `BASELINE_RELEARN: REQUIRED`。
- `v0.1.5` 是稳定发布目标；已有项目采用时仍必须锁定精确 Tag 与完整 Commit，并按治理升级协议完成 Candidate、正式 C04、显式 Baseline Adoption 和 Baseline Relearn。

## [0.1.4-beta.1] - 2026-08-27
### 新增
- 增加可配置的保障/评审频率权威规则，并固定不可关闭控制与强制正式 C04 触发类别。
- 增加模型无关的外部 AI 交互配置，区分当前 Session 内 Auxiliary/Advisory 调用与新独立 Session 创建。
- 增加负责人决策包、Gate Package、Work Package、完整反馈闭环以及 Candidate Baseline 采用记录字段。

### 变更
- 建立持续逻辑 C00 控制通道；物理 Session 仍按上下文阈值和独立性触发受控交接。
- 正式 C04 可评审可检索、可复现的当前或历史精确 Commit，结论只适用于该精确目标。
- 明确 `GOVERNANCE_MIGRATION_COMMITTED -> READY_FOR_BASELINE_ADOPTION -> GOVERNANCE_UPGRADE_COMPLETE`，并限定 C04 后仅记录后代 Commit 的适用条件。
- 统一负责人审批说明、首次术语解释、阈值审批、四种决定结果、文档变更分类、影响范围复核与语义别名处理。
- Prerelease 升级必须显式选择精确 Tag 和 Commit，并保留稳定版本与回滚锚点。

### 修复
- 统一启动顺序：始终先读 `AI_START_HERE.md`，启动提示不再维护竞争性阅读清单。

### 升级
- `v0.1.3` 项目直接使用既有治理升级协议；`v0.1.0`～`v0.1.2` 项目先以只读方式取得最新独立升级协议，再执行同一受控语义迁移；`UNKNOWN_LEGACY` 无法安全识别治理边界时停止。
- 本 Prerelease 不会被 `LATEST_STABLE_VERSION` 选中。采用时必须显式提供 `ALLOW_PRERELEASE: YES`、`TARGET_VERSION: v0.1.4-beta.1` 和发布后公布的完整精确 Commit，并验证 Tag、Release 元数据和 Commit 一致。
- 升级只改变治理体系，不自动改变项目所处 M5 或其他阶段，不重开已经完成的产品阶段，并保留 PRD、SRS、ADR、架构、代码、测试和产品 Current Truth。
- 本版本改变启动、Session、权限路由和保障频率语义，采用后 `BASELINE_RELEARN: REQUIRED`；采用前必须保留可回滚锚点。

## [0.1.3] - 2026-08-25
### 新增
- 将现有术语表扩展为中英文专有名词、缩写、编号前缀、治理角色、分级和受控状态索引。
- 增加可复用的跨版本治理升级执行协议，支持已知版本和 `UNKNOWN_LEGACY` 项目升级到精确指定版本或上游最新稳定版本。

### 变更
- 将治理模板升级记录扩展为完整执行流程：自动解析稳定 SemVer Tag、逐版本读取迁移信息、分类合并治理文件并形成独立本地 Commit。
- 增加只读 `UPGRADE_READINESS_GATE`，在工作区不干净、正式 C04 进行中、Current Truth 冲突、目标版本不可验证或存在未授权 Breaking Change 时停止升级。

## [0.1.2] - 2026-08-25
### 新增
- 增加最小 Review Decision Matrix 和正式 Review Readiness 前置状态。
- 为 Code Review 增加标准 Finding 记录、Severity、关闭状态和 Advisory 结构。

### 变更
- 分离 `QUESTION_PRIORITY / WORK_PRIORITY` P0～P3 与 `C04_FINDING_SEVERITY` S0～S3。
- 统一 Requirement、Architecture、Design 和 Code Review 的 Readiness、Finding、Advisory 与 `PASS / CHANGES_REQUESTED` 语义。
- 明确 Open Finding 阻断 `PASS`，非阻断项使用 Advisory / Observation / Future Improvement，正式 Exception 仍由现有 Decision / Risk Owner 批准。

## [0.1.1] - 2026-08-24
### 修复
- 澄清 `Role != Model != Harness != Tool`，明确高能力模型和工具调用不产生正式决策权或治理角色。
- 明确辅助调用不等于正式 C04，并规定子 Agent、子模型和工具不得扩大调用者授权。

## [0.1.0] - 2026-08-24
### 新增
- 增加 `Primary Executor + Expert Escalation + Independent Reviewer + Human Authority` 可配置执行路由。
- 增加 `SUPERVISED_AUTO` 默认 Autonomy Envelope、最小 Escalation Package 和模型替换恢复规则。
- 执行槽位增加 Model/Harness 双维配置，并完整定义 `MANUAL_GATE / SUPERVISED_AUTO / FULL_AUTO` 授权边界。
- 增加 Apache License 2.0、贡献指南、安全政策和 Full/Lite 开源采用指南。
- 准备独立干净历史的首次公开 Release Candidate。
### 变更
- C00～C06 与具体 Model/Harness 解耦；当前路由和授权只由 `CURRENT_STATE.md` 维护。
- P0/P1 默认先进入 Expert Escalation；修改 Current Truth、改变产品目标、降低 Acceptance Threshold、接受重大风险或执行未预授权重大 Gate/Release 时请求项目负责人。
- C04 强制使用全新独立上下文，并允许高能力 Reviewer fallback 而不改变评审标准。
- C04 形成 Finding 后停止且不得自行关闭，由 Primary Executor / C00 组织 Expert 整改和新独立 C04 复审。
- 旧项目迁移提示同步采用 Expert 优先、人工权威事项再转负责人的路由。
- 重写仓库首页与启动说明，明确框架定位、架构、五分钟入门、Agent 支持和 Full/Lite 差异。
### 修复
-
