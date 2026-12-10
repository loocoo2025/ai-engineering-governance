# 项目保障与评审节奏策略

> 本文件是项目保障节奏、强制触发事件、不可关闭控制项和独立 Session 触发条件的唯一权威来源。
>
> 本文件决定“何时必须执行某类保障活动”，不重新定义 C00～C06 的职责，不成为 Current Truth、Baseline、任务、Review Record 或运行路由的新 Owner。

---

## 1. 核心原则

```text
Role responsibility
!=
Assurance cadence
```

- 角色职责保持稳定；
- 项目可以配置各固定角色、阶段、质询、Expert、C04、测试和人工 Gate 的调用节奏；
- 节奏配置不能通过改名、合并称谓或更换 Model/Runtime/Harness/Session 绕过强制触发条件；
- “频率降低”不等于“适用要求失效”；
- Gate 可以预授权或自动执行，但不可关闭控制项不能被配置成不存在。

当前采用的 Profile 只在 `CURRENT_STATE.md` 记录；Profile 定义和不可关闭边界只在本文件维护。

固定岗位、动态 Profile、Interaction、通用授权、四条审核/裁决运行线和执行保障模式由 `ROLE_INTERACTION_EXECUTION_POLICY.md` 定义。本文件只决定何时必须触发保障活动。

---

## 2. 推荐 Profile

```text
LEAN
STANDARD
HIGH_ASSURANCE
CUSTOM
```

### LEAN

- 适用于低风险、小范围、短周期项目；
- 合并普通阶段检查，优先事件触发；
- 不降低正式 C04 独立性、Open Finding 关闭、Traceability、T0、Release 和权限边界。

### STANDARD

- 模板默认；
- 里程碑与事件共同触发保障活动；
- 普通实现增量由 Primary 连续执行，重大变化、Baseline、Finding 关闭和 Release 进入正式保障链。

### HIGH_ASSURANCE

- 适用于安全、合规、数据完整性或高风险控制项目；
- 可增加中间 C04、验证、证据和人工 Gate；
- 增加项必须有风险来源，不得为了形式无限增加文档或测试。

### CUSTOM

- 项目可以按风险配置；
- 每个 Override 必须记录适用范围、理由、Owner 和失效条件；
- 不得覆盖第 4 节不可关闭控制项。

---

## 3. 可配置节奏

以下项目允许配置为 `PER_TASK / PER_WORK_PACKAGE / PER_MILESTONE / ON_EVENT / MANUAL / NOT_APPLICABLE`：

- C00 状态汇总频率；
- C01 需求质询批次；
- C02 架构/设计复核批次；
- C03 实现工作包大小；
- C04 普通中间评审频率；
- C05 普通验证批次；
- C06 问题/变更汇总频率；
- PRD、SRS、架构、设计和测试设计的审批包粒度；
- Expert Escalation 的非强制咨询频率；
- 普通人工状态汇报频率。

配置 `NOT_APPLICABLE` 时必须说明该活动为何对当前范围不适用。不得把应执行的 C04 改名为“专家复核”，或把应执行的正式验证改名为“快速检查”来绕过本文件。

检查或裁决活动必须在执行前明确为 `INDEPENDENT_REVIEW / CONTEXTUAL_REVIEW / SELF_REVIEW / HUMAN_DETERMINATION`。选择 Contextual Review 或 Self Review 不会关闭本文件规定的正式 C04 触发事件；普通任务也不会因为完成 Self Review 就自动触发正式 C04。

---

## 4. 不可关闭控制项

以下控制在所有 Profile 下均不可配置为 `OFF / DISABLED / NOT_APPLICABLE`：

1. Current Truth 冲突停止，以及保留决策由正确 Owner 批准；
2. `SUBAGENT_PERMISSION <= CALLER_PERMISSION`，以及远程、破坏性、Release 等重大副作用的明确授权；
3. 正式 C04 被发起时的 Review Readiness、精确不可变 Target、独立上下文和正式 Review Record；
4. 当前冻结 Review Scope 内任一 Open S0～S3 Finding 阻断 `PASS`，关闭后由新独立 C04 针对新精确 Target 验证；非阻断 Feedback / Advisory 不阻断；
5. 建立或实质修改正式需求 Baseline / 追溯关系时的 Traceability Gate；
6. 适用的 T0、Acceptance Criteria / Threshold、安全、合规、数据完整性验证，且不得为了通过而降低阈值；
7. Public / Production Release 的授权和证据 Gate；
8. 治理升级的 Readiness、精确源/目标、回滚 Anchor、产品事实保护和明确 Baseline Adoption 结果；
9. 正式 Baseline、Review、Release、治理迁移的不可变审计 Anchor，禁止改写历史制造成功状态。
10. 受控副作用动作的精确 Authorization Contract、原子消费、未知结果对账和 Action Class 不互推；
11. Dynamic Role Profile、Interaction Contract 和 `SUBAGENT_PERMISSION <= CALLER_PERMISSION` 共同限制执行范围；
12. `PROCEDURAL_FALLBACK` 不得冒充 `TOOL_ENFORCED`，降级时必须记录失去的机械控制和 Remaining Risk。
13. 多个并行 Writer 的独立 Git Worktree、同一 Local Working Directory 单 Writer、单 Output Write Lease 和冲突失败关闭；
14. Parent 正式接受 Child Package 时的精确 Child Anchor、有效独立 Review Evidence 和系统集成证据链；不得以父级摘要绕过子级或系统级适用 Gate。
15. 当前适用 `LOCKED` Invariant 的 Pre-C04 Non-Regression Guard；Guard 未运行或输入无效时不得开始正式判定，Guard 确认违反时不得 `PASS`。

“不可关闭”不等于“每次都要人工执行”。在 Current Truth、Autonomy Mode 和预授权范围内，可以自动检查、自动整改、自动复审或自动推进；命中负责人保留决策时才转人工。

保障活动必须服从风险与治理成本比例：关键且不可逆的问题优先预防；重要但可恢复的问题重点检测与修复；普通、低影响问题先登记后按需处理。不得为了证明“没有任何问题”扩大普通任务、C04、测试或 Relearn 的范围。

---

## 5. 正式 C04 的不可关闭触发事件

以下事件必须形成正式 C04：

1. 接受或替换包含实质性需求、系统边界、公共接口、架构、安全、合规或数据完整性变化的正式 Baseline；
2. 验证任一正式 C04 Finding 的关闭；
3. 接受 Public / Production Release Candidate；
4. 采用会实质改变启动、Owner、权限、评审、测试、追溯或 Baseline 控制语义的治理框架版本；纯执行维护的边界见本节下文。
5. Parent / Root 准备把 Child Acceptance Package 作为正式可信输入纳入 Parent Baseline 或系统集成 Gate。
6. 接受会新增、替代、删除或弱化 `LOCKED` Invariant、改变其适用条件，或新增、替代、删除、弱化其已登记必需 Regression Guard 定义或门禁效力的治理变更。

实质改变包括事实 Owner/批准权归属、权限上限、强制活动适用条件、Gate 的触发/阻断与接受标准，以及安全、数据完整性、追溯或 Baseline 保护效力的变化。只调整文档组织、检索效率或非强制汇总批次，且不改变必须获知的规则、适用控制及上述语义时，记录影响依据并做针对性机械检查或普通复核，不因治理文件/版本名称自动触发 C04。目标 Manifest 或项目批准要求仍可要求正式 C04；本例外不得用于免除本节其他事件。

未登记为 `LOCKED` 必需 Guard 的辅助测试，不因被称为“Guard”就自动触发第 6 项。等价检查实现维护仅限于既有 LOCKED 条目、已登记 Guard 定义/绑定、适用输入、覆盖义务、判定标准、退出码及门禁效力均不变，且有针对性验证证明的情形。不得原地改写 LOCKED 声明、Guard 定义或替代链；正式替代仍遵循 `NON_REGRESSION_CONTROL.md` 第 42.4 节。无法证明不改变受保护语义时，不使用该维护例外，按正式路径处理。

同一精确不可变 Target、兼容的判定标准和明确范围下，可以用一次 C04 覆盖多个已列明的触发事件；Review Record 必须说明各事件所需证据和接受条件如何得到覆盖，不能把一次普通代码 Review 当成所有 Gate 已通过。不同 Target 或缺失的系统集成/发布证据不得通过合并豁免。

同一边界和版本组合下的多个 Child Acceptance Package 可以组成一个冻结的 Parent Review Package；本触发不要求每个微小 Leaf Task 单独执行 Parent C04，也不允许 Parent C04 重复替代已经有效的 Child C04。

任务分解层级不等于 Gate 层级。普通任务结果汇总、内部依赖交接或目录层级变化，不因出现 Parent/Child 名称就触发第 5 项；只有实际纳入正式 Parent Baseline 或系统集成 Gate 的可信接受才触发。子级内部有效证据按范围复用，父级仍验证跨边界组合和系统接受条件。

以下事项不自动触发正式 C04：

- 编辑性文档修改；
- 不阻断接受的 Advisory / Observation；
- 普通实现增量；
- 不改变公共行为和 Acceptance Threshold 的局部重构；
- 纯术语、展示、Release Metadata 修改；
- 经影响分析证明不受上游变化影响的内容。

`INFORMAL_INDEPENDENT`、`CONTEXTUAL_REVIEW` 和 `SELF_REVIEW` 可以按风险或工作需要执行，但它们不替代上述正式 C04 触发，也不产生正式 C04 Gate Decision。

### 5.1 纯评审记录归档与机械检查

验证 Finding 的关闭由独立 C04 完成；Caller 保存已经形成的正式结论、同步其引用状态和派生索引，不构成再次验证关闭。

仅包含这些记录动作、未改变结论、Finding、关闭条件、精确 Target、授权或治理语义的 Commit，不因归档或状态登记本身再次触发正式 C04。Caller 应检查本次完整 Diff，确认没有混入实质变更，并按以下方式验证归档保真：

1. 收到结果时确定正式记录正文的起止边界，保留可追溯的原始返回内容；聊天前言不属于正文时，记录提取边界。
2. 在编辑前对选定正文计算 SHA-256，归档后按同一字节约定比对。若仅统一换行或末尾空行，必须声明规范化方式并对来源、归档采用同一方式；不得用事后生成的 Hash 冒充事前来源证据。
3. 验证 Review ID、精确 Target、Decision、Finding 状态及引用、索引与来源一致。Hash 只证明内容一致，不能替代对内容真实性或接受条件的判断。
4. 比对失败时先核对来源并修正复制错误；原 Reviewer 内容本身有误时保留原记录，单独记录 Caller Correction，不静默改写结论。

机械结果引用既有 Review Record，并保存在现有变更或审计记录中，无需新增治理文件。原 `PASS` 仍只绑定原精确 Target；后代记录 Commit 不获得新的 `PASS`。如混入实质变更、其他正式 C04 触发事件或项目明确要求，则按本节触发规则重新判断，不能仅凭“登记 Commit”名称豁免。

如果项目配置要求更高频率，可以增加 C04，但不得降低 C04 独立性或把辅助模型调用伪装成正式 C04。

正式 C04 的 Scope 默认限于当前 Task/Change、直接受影响 Owner、批准 Acceptance Criteria 和关键风险。治理升级只评审累计治理 Delta 与直接受影响的权威规则，不重新评审未变化历史；Public / Production Release 也只加载证明适用 Release Gate 所需的证据，而不是默认全文审计仓库。

---

## 6. Session 连续性与独立触发

默认：

```text
DEFAULT_SESSION_ACTION: CONTINUE_CURRENT_SESSION
```

只要当前 Role、授权、Review Target、独立性和上下文健康兼容，继续当前 Session。阶段变化本身不强制关闭用户面对的 C00 逻辑控制通道。

该默认仅适用于同一个 Task / Output Contract。写入 Worker 完成当前 Output 后，不得在同一物理 Session 接收新的无关 Output；新的 Leaf / Integration Work Package 使用新隔离 Worker Session。持续逻辑 C00 不受此限制，但不得直接混入多个子任务实现细节。

以下事件无条件要求新建独立 Session：

- 初次正式 C04；
- Finding 关闭或 Review Target 改变后的正式 C04 复审；
- 参与实现/整改的 Session 转入 Independent Reviewer Role；
- 其他现有权威规则明确要求角色或上下文独立的事件。

当某项工作已经由权威规则或预授权决定为“必须独立执行”时，自动创建请求只允许使用以下封闭 Reason Code：

```text
FORMAL_C04_INITIAL
FORMAL_C04_REREVIEW
EXPERT_ESCALATION_WITH_SELF_CONTAINED_PACKAGE
INDEPENDENT_ADVISORY_ANALYSIS
BOUNDED_WORK_PACKAGE_EXECUTION
OTHER_PREAUTHORIZED_INDEPENDENT_SESSION
```

`OTHER_PREAUTHORIZED_INDEPENDENT_SESSION` 必须引用精确批准和触发规则，不得作为任意创建外部会话的逃生口。

`EXPERT_ESCALATION_WITH_SELF_CONTAINED_PACKAGE` 和 `INDEPENDENT_ADVISORY_ANALYSIS` 不是所有 Expert / Advisory 调用的默认模式。只有当前工作已明确要求独立性、最小输入包自足且处于授权范围时，才能使用这些 Reason Code；普通 Expert 咨询或辅助推理可以继续采用当前 Session 内 Tool Call。

`BOUNDED_WORK_PACKAGE_EXECUTION` 只适用于已经满足 Leaf / Integration Readiness、Output Contract、Workspace Binding 和授权要求的任务。它建立独立任务上下文，但不产生 C04、Expert 或其他 Gate 权威。

普通上下文交接、阶段切换、工具调用、当前 Session 内 Auxiliary/Advisory 调用、Knowledge Continuation、Baseline Relearn 或普通 Model/Runtime/Harness 替换，不因名称本身自动获得“外部独立 Session”资格。

---

## 7. 持续 C00 控制通道

C00 是项目负责人默认面对的逻辑控制通道：

```text
PROJECT_OWNER
<-> LOGICAL_C00_CONTROL_CHANNEL
    -> Primary work
    -> Expert / independent child Session
    -> formal C04 child Session
    <- controlled result returns to C00
```

同一物理 C00 会话持续运行时，按[当前事实规则第 36.7 节](modules/engineering/CURRENT_TRUTH_AUTHORITY_AND_REVIEW.md#367-同一会话中的当轮落盘)及时落盘和校正引用。上下文压缩后按[上下文接续规则第 8.1 节](AI_CONTEXT_RESET_AND_BASELINE_RELEARN_RULES.md#81-knowledge-continuation-不是-baseline-relearn)恢复当前任务所需事实。

物理 C00 Session 仍在以下情况切换为 `C00-vNext`：

- 达到强制上下文阈值；
- 出现事实遗忘、版本混淆或上下文完整性失效；
- 需要 Clean Context Reset / Baseline Relearn；
- 当前物理 Session 无法安全继续。

继续保留：

```text
60% -> 准备 HANDOFF
70% -> 不再接新的大型任务
80% -> 必须切换物理 Session
```

Harness 支持且权限允许时，C00 可以自动建立本地 `C00-vNext`、传递受控 HANDOFF/Baseline Anchor、校验接管并继续。逻辑控制通道不因此改变 Current Truth Owner。

---

## 8. 历史精确 Commit 作为 C04 Target

当前 Commit 或历史 Commit 均可成为正式 C04 Target，但必须同时满足：

```text
FULL_IMMUTABLE_COMMIT: PRESENT
TARGET_RETRIEVABLE: YES
TARGET_REPRODUCIBLE: YES
APPLICABLE_BASELINE: IDENTIFIED
REVIEW_PURPOSE: IDENTIFIED
INDEPENDENT_SESSION: YES
REVIEW_RECORD_LOCATION: DEFINED
```

`PASS` 只适用于被评审的精确 Commit，不自动适用于后代、分支尖端或当前 `HEAD`。只记录可移动 `HEAD` 仍然不满足正式评审条件。

---

## 9. Profile 变更

更换 Profile 或 Override 前必须说明：

- 为什么改变；
- 哪些活动频率变化；
- 哪些不可关闭项保持不变；
- 对当前 Gate、任务和证据的影响；
- 生效和失效边界。

Profile 变更是治理运行配置，不自动改变产品 Current Truth。当前选择只更新 `CURRENT_STATE.md`，历史变化进入对应治理变更/审计记录。
