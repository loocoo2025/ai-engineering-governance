# 长程智构｜AI 软件工程治理系统

面向长周期 AI 软件开发的模型无关、多智能体工程治理系统。

> **让 AI 从“会写代码”，走向“能持续交付”。**

AI Agent 擅长连续工作数小时，而软件项目往往持续数月。长程智构**不是提示词合集**，而是一套可复用、与 Harness 无关的工程控制体系。当多个 AI Agent 与人类在长周期内协作时，它用于保持需求、决策、实现、评审、测试和项目状态的一致性。

长程智构通过受治理的执行路径，解决需求漂移、过期决策、上下文丢失、Agent 冲突、完成状态不可验证、模型替换以及长期项目连续性问题：

```text
当前事实（Current Truth）
↓
主要执行者（Primary Executor）
↓
专家升级（Expert Escalation）
↓
独立评审（Independent Review）
↓
验证 / 发布（Verification / Release）
```

用户和 Agent **不需要**为每项任务读取所有模板文件，只需按照 `AI_START_HERE.md` 的路由加载足以完成当前任务的最小知识、任务相关 Current Truth 和工程产物；一旦信息足够就停止读取。后续发现实际冲突时先记录，再定位唯一 Owner、按需补读并调整。

框架服务于项目负责人，而不是取代负责人。人类可以在执行中及时纠正 AI 的过度读取、检查和可选流程；除关键安全、权限、不可逆操作与正式 Gate 边界外，不要求机械执行每一项可选控制。

当前已发布基线：**v0.4.0**

官方发布地址（机器可读权威值由 `FRAMEWORK_UPDATE_CONFIG.yaml` 维护）：

- GitHub（主发布源）：[loocoo2025/ai-engineering-governance](https://github.com/loocoo2025/ai-engineering-governance)
- Gitee（官方镜像）：[xiaoyingfengxue/ai-engineering-governance](https://gitee.com/xiaoyingfengxue/ai-engineering-governance)

框架通过 `00_project/governance/FRAMEWORK_UPDATE_CONFIG.yaml` 配置只读版本检查。新的物理 C00 Session 启动时可检查稳定版并以中英文双语提醒负责人；只有负责人明确选择升级后，才执行受控升级协议。检查不会静默修改文件，升级不会自动接受 Breaking Change、改变产品 Current Truth、Push 或 Release。

## 为什么需要长程智构

AI 编码 Agent 在单项任务中表现出色，但长周期项目通常会以一些可预见的方式失控：

- 聊天历史逐渐成为不可靠的事实来源；
- 同一状态被复制到多个文件并产生漂移；
- 替换后的模型重新打开已经确定的决策；
- 实现 Agent 评审或关闭自己的工作；
- 测试看似完整，却缺少从需求到证据的追溯；
- 旧项目将当前行为与过时意图混在一起；
- 常规技术决策频繁打断人类，而真正需要权威裁决的事项反而绕过了人类。

长程智构把这些失效模式转化为明确的事实所有权、工作路由、独立评审和证据规则。

## 核心技术亮点

| 核心机制 | 技术作用 | 解决的问题 |
|---|---|---|
| **Current Truth** | 为每一类关键事实确定唯一有效的当前答案；历史仍可追溯，但不再与现状竞争 | 项目事实冲突、过期决策被误用 |
| **One Fact, One Owner** | 每个动态事实只由一个权威文件维护，其他文档只引用、不复制 | 多处重复维护导致状态漂移 |
| **Knowledge Continuation / Baseline Relearn** | Model、Runtime、Harness 或上下文切换后，只重建当前任务所需的最小可信知识集，并保留其余事实的按需检索能力 | 新 Agent 重开已定决策、丢失项目约束、全量重学浪费上下文 |
| **Role != Model != Runtime != Harness != Session != Tool** | 将治理角色和批准权限与模型、运行时、Agent 环境、会话及工具能力解耦 | 更换执行单元或工具后发生越权、职责混乱 |
| **Conditional Executable Governance** | 在风险、跨 Session、正式评审或负责人选择时，才实例化 Dynamic Role Profile、Knowledge Manifest、Interaction、Authorization 等合同 | 关键控制无法机械执行，或低风险任务被合同成本淹没 |
| **Primary Executor + Expert Escalation** | 常规执行由主要执行者负责，复杂或高不确定问题按规则升级给专家 | 日常工作频繁打断人类，关键问题又缺少权威判断 |
| **Independent C04 Review** | 使用全新上下文和精确 Git Review Target 独立评审；评审者不能修改对象或关闭自己的 Finding | 自我评审、自我批准、评审目标漂移 |
| **端到端可追溯** | 建立“需求 → 架构 → 设计 → 代码 → 测试 → 证据”的闭环 | 声称完成却缺少可验证证据 |
| **Human-readable Approval** | 决定前先解释路线、阶段、产物用途、风险、选项和授权边界 | 负责人在信息不足时被要求只回答“是否批准” |
| **Feedback Register and Triage** | 疑问、体验问题、治理缺口、建议和疑似缺陷先登记，再分流到解释、BUG、FIELD 或 CR | 反馈在聊天中丢失或过早误分类 |
| **ETC / Change Amplification** | 从预计变化场景到稳定核心、变化点、局限设计、替换/兼容测试和独立评审建立证据链 | 一个局部变化牵动无关模块、事实副本和大范围回归 |
| **Brownfield Migration** | 先只读盘点和建立 As-Is 基线，再分批、受控迁移旧项目 | 当前行为与历史意图混杂，迁移过程不可控 |
| **Bounded Autonomy** | 通过 `SUPERVISED_AUTO`、`FULL_AUTO` 和人类 Gate 明确自动化边界 | 自动化缺少授权范围与停止条件 |
| **Multi-model Workflow** | 按职责路由主要执行者、专家和独立评审者，同时保持统一 Current Truth | 多模型协作互相覆盖、上下文漂移 |
| **Recursive Decomposition & Federated Governance** | 将大型系统递归拆成受控子项目、模块和叶子 Work Package，以精确合同和接受证据向上组合 | 单个 Session 被迫理解全部细节、并行写入冲突、父级重复全量评审 |
| **Progressive Governance Loading** | 最小启动内核通过 Router、Domain INDEX 和原子规则按任务加载知识 | 大型治理文件在每个 Session 重复消耗上下文 |
| **Optional APLS Design Allocation** | C02 将行为规格、详细设计、算法规格和 Target Profile 机械分配，并向下游交付 Verified IR | 行为语义被埋进实现文档、AI 对歧义自然语言自行猜测 |
| **Risk-proportional Non-Regression** | 只将重复、高影响、长期有效且可机械判断的问题转成 Locked Invariant 和 Guard | 关键问题反复回退，或为不可避免的小问题付出过高防御成本 |

## 架构

```mermaid
flowchart TD
    H[人类项目负责人] --> CT[当前事实 Current Truth]
    CT --> P[主要执行者 Primary Executor]
    P -. 复杂或不确定问题 .-> E[专家升级 Expert Escalation]
    E -->|受控建议| P
    P -->|精确 Review Target| R[独立评审 Independent Review]
    R -->|CHANGES_REQUESTED| P
    R -->|PASS| V[验证 Validation]
    V -->|证据与受控状态更新| CT
```

稳定规则是 `Role != Model != Runtime != Harness != Session != Tool`。角色定义权限、责任与 Gate 身份；模型提供推理能力；Runtime 执行 Agent Loop 和控制协议；Harness 承载编排与工具接入；Session 绑定具体上下文和授权；工具、CLI 和 API 是动作入口。改变或调用任一维度，不会自动取得其他维度的治理角色或批准权限。

## 五分钟开始使用

1. 选择 [Full 或 Lite 采用方式](docs/FULL_VS_LITE.md)。
2. 将选定模板复制或解压到新项目或已有项目中。
3. 在 `PROJECT_STRUCTURE_MAP.md` 选择 `SINGLE_PROJECT / MODULAR_PROJECT / FEDERATED_PROJECT`；既有未拆分项目使用 `SINGLE_PROJECT`。
4. 要求主要 Agent 首先完整阅读 `AI_START_HERE.md`，再严格遵循它维护的权威启动顺序；README 不维护另一份缩短清单。
5. 替换项目占位符，并在 `CURRENT_STATE.md` 中设置当前授权和必要的 Model/Runtime/Harness 路由；Dynamic Role Profile、Manifest 和机械 Enforcement 只在触发或负责人选择时采用。
6. 新项目从 C00/C01 开始；已有项目从旧项目只读盘点流程开始。
7. 如需声明式、可验证的行为规格，在 `CURRENT_STATE.md` 显式启用 `APLS_ENABLED`；默认项目保持 `DOCUMENT_BASED`。
8. 当前变化命中适用 Locked Invariant、既有 Guard 或发布 Manifest 要求时，运行对应 Non-Regression 检查；没有命中时不做全量防回退审查。

完整顺序见[快速开始](docs/QUICK_START.md)。

## Full Template 与 Lite

| 采用方式 | 适用场景 | 包含的治理能力 |
|---|---|---|
| **Full Template** | 长周期、受监管、多学科、高风险或旧项目系统 | 完整 C00～C06 工作流、V 模型产物、追溯、评审、测试治理、迁移、发布和运维结构 |
| **Lite** | 小团队、试点、低风险应用或框架评估 | 保留核心 Current Truth、事实所有权、角色路由、上下文重置、任务状态和独立评审文件，无需一开始采用完整目录树 |

Lite 是一种采用方式，不是第二套治理事实来源。项目可以从 Lite 开始，并在风险上升或周期变长时增加 Full Template 控制。

## 支持的 Agent

长程智构与模型和 Harness 无关。只要编码 Agent 能读取项目文件、维护 Git 感知的上下文并遵守明确的角色边界，就可以使用本系统，例如 Codex、OpenCode 等。

示例路由：

| 职责 | Model | Harness |
|---|---|---|
| 主要执行者 | DeepSeek（例如 V4 Flash High） | OpenCode |
| 专家 / 独立评审者 | GPT-5.6 Sol | Codex |
| 后备专家 / 评审者 | Kimi | OpenCode |

这些组合只是示例，不是强制要求。用户可以替换任意模型、Harness 或服务商，而不改变工程角色、治理边界或 Current Truth。

## 可选工控工程 Profile

- [PLC 工控程序专用约束](docs/profiles/PLC_ENGINEERING_PROFILE.md)：扫描与顺控、保持数据、输出仲裁、容量和现场维护。
- [单片机工控程序专用约束](docs/profiles/MCU_ENGINEERING_PROFILE.md)：裸机/RTOS 选择、中断与并发、资源、时限及故障恢复。

两份附件由项目选择采用，只补充平台工程要求，不增加通用岗位或 Gate。采用方式及最短指令见各文件第 0、8 节；已有项目定制约束保留并按需合并。

## 仓库结构

- `AI_START_HERE.md` — 每个 Session 唯一完整必读的最小治理内核。
- `00_project/governance/GOVERNANCE_ROUTER.yaml` — 根据 Role、Task、Action、Gate、Risk 和集成选择最小规则包。
- `00_project/governance/modules/` — Startup、Engineering 和 Session 的 Domain INDEX 与原子规则。
- `AI_ENGINEERING_RULES_V2.md`、`AI_CONVERSATION_ORCHESTRATION_RULES.md` — 旧路径和旧章节号的兼容入口。
- `00_project/governance/integrations/apls/` — 可选 APLS C02 Design Allocation 规则。
- [`09_quality/apls/verify_apls.py`](09_quality/apls/verify_apls.py) — 可选本地核对入口，需另行提供受信的 v1 工具，核对实现时另需匹配的适配器。使用说明见 [APLS 集成规则 §7.1](00_project/governance/integrations/apls/APLS_DESIGN_ALLOCATION_POLICY.md)。
- `optional/apls/` — 默认禁用的 APLS 说明书、Schema 和参考编译器固定快照；上游项目见 [loocoo2025/apls-language](https://github.com/loocoo2025/apls-language)。
- `00_project/governance/ROLE_INTERACTION_EXECUTION_POLICY.md` — 岗位、知识、交互、授权、审核/裁定运行线和执行保障模式。
- `00_project/governance/GOVERNANCE_EXECUTION_CONTRACTS.yaml` — 可供工具消费的治理合同字段和枚举。
- `00_project/governance/NON_REGRESSION_CONTRACT.yaml`、`09_quality/non_regression/` — 适用于关键、重复且值得机械防御问题的 Locked Invariant 与 Guard。
- `00_project/governance/PROJECT_DECOMPOSITION_AND_FEDERATION_POLICY.md` — 项目分解、父子事实、组合式评审和联邦集成规则。
- `00_project/governance/FRAMEWORK_UPDATE_CONFIG.yaml` — 官方 GitHub/Gitee 发布源、只读版本检查、中英文双语提醒和用户导向更新配置。
- `00_project/ai_context/` — 当前状态、结构图、Baseline、决策、任务、问题和角色简报。
- `01_product_requirements/` 至 `15_operations/` — 完整 Full Template 生命周期结构。
- `09_quality/traceability/` — 机械化追溯校验。
- `docs/` — 采用与使用指南。

## 贡献与安全

提交修改前请阅读[贡献指南](CONTRIBUTING.md)。安全问题请按[安全政策](SECURITY.md)私下报告；不要在公开 Issue 中提交凭据、客户数据、私有项目事实或内部基础设施信息。

## 许可证

本项目采用 [Apache License 2.0](LICENSE) 许可证。

第三方产品名称和商标仅用于识别和互操作。所有商标均归其各自所有者所有，本项目与这些厂商不存在隶属关系，也未获得其背书。
