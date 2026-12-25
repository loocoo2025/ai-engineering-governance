# C04-GOV-012：ADD、ATAM 与最小必要产品拦截增量独立评审

评审日期：2026-12-25  
评审性质：正式治理候选增量 C04，非发布评审。

## 1. Review Readiness

```text
REVIEW_ID: C04-GOV-012
REVIEW_LINE: INDEPENDENT_REVIEW
INDEPENDENT_REVIEW_SUBTYPE: FORMAL_C04
REVIEWER_ROLE: C04
REVIEW_PURPOSE: 判断 CR-GOV-012 冻结治理候选及直接受影响范围是否满足批准的接受条件
REVIEW_SCOPE: CR-GOV-012_INCREMENTAL_AND_DIRECT_REGRESSION
REVIEW_TARGET: CR-GOV-012 local governance candidate
EXACT_GIT_COMMIT_OR_CONTROLLED_VERSION: dbbaf41765d1c98a36b9bd61da96409daa8e2fec
TARGET_TREE: 30cc1459643a55535d7f6067f598a5d50e55e92c
APPLICABLE_BASELINE: f0db92e146a3905c0602d78690aab787b3eb8084
TARGET_FROZEN: YES
INDEPENDENT_REVIEW_SESSION: /root/c04_gov012_dbbaf41
FORMAL_REVIEW_RECORD_LOCATION_DEFINED: YES
FORMAL_REVIEW_RECORD: 05_reviews/C04-GOV-012-add-atam-minimum-necessary-blocking-incremental.md
REVIEW_READINESS: READY
NOT_READY_REASONS: NOT_APPLICABLE
MISSING_INPUTS: NONE
```

依据 `PROJECT_ASSURANCE_CADENCE_POLICY.md` §5(4)，本次变更实质影响架构、需求、评审与验证治理语义，适用正式 C04。评审对象为本地精确候选，不构成正式版本发布、下游采用或 Baseline Adoption。

### 独立性与授权证据

```text
NEW_SESSION_ID: /root/c04_gov012_dbbaf41
NEW_SESSION_EVIDENCE: 独立创建本 Session，fork_turns=none
EXECUTION_OR_REMEDIATION_SESSION_IDS_EXCLUDED: /root
PRIVATE_CONTEXT_INHERITED: NO
CONTEXT_PACKAGE_MANIFEST: KM-GOV012 / CONTEXT.json
DISPATCH_REQUEST_ID: REQ-GOV012-DBBAF41-01
EXECUTION_SLOT: INDEPENDENT_REVIEWER_PRIMARY
RUNTIME: HARNESS_NATIVE
HARNESS: ChatGPT Work native independent agent
MODEL: 当前原生评审模型，不声明未核实的具体型号
REVIEW_TARGET_ACCESS: READ_ONLY
ALLOWED_WRITE_PATHS: NONE
GIT_WRITE_ALLOWED: NO
REMOTE_MUTATION_ALLOWED: NO
ENFORCEMENT_MODE: PROCEDURAL_FALLBACK
```

授权依据为 `OWNER.md` 所记录的项目负责人明确选择，以及对应的三个独立授权合同：

- `GOV012-C04-1`：INDEPENDENT_SESSION_CREATION。
- `GOV012-C04-2`：FORMAL_C04_DISPATCH。
- `GOV012-C04-3`：REAL_MODEL_INVOCATION。

`DISPATCHED.json` 记录三项授权各消费一次，剩余次数均为零。本评审仅执行该次授权，不进行额外委派、重试、整改或发布操作。

本环境采用程序性只读控制，不声称具有操作系统级写入隔离。替代措施为限定只读命令、直接读取不可变 Git 对象、禁止文件及 Git 写入，并在评审前后核对完整 Commit、Tree 和已跟踪工作树状态。剩余风险为工具层不能机械阻止未经授权的写入；本次未执行此类写入，也未发现 Target 或已跟踪状态遭修改的证据。

### Target 与评审包核验

| 检查 | 独立核验结果 |
|---|---|
| Target Commit | `dbbaf41765d1c98a36b9bd61da96409daa8e2fec` |
| Target Tree | `30cc1459643a55535d7f6067f598a5d50e55e92c` |
| 唯一 Parent | `f0db92e146a3905c0602d78690aab787b3eb8084` |
| 评审前 HEAD | 等于 Target |
| 评审前已跟踪工作树及索引 | Clean |
| `SHA256SUMS` | 8/8 匹配 |
| Target 来源文件 SHA-256 | 23/23 匹配不可变 Git 对象 |
| Baseline 已变更来源文件 SHA-256 | 11/11 匹配不可变 Git 对象 |
| `CHANGED_PATHS.txt` | 与独立生成的 Git 差异路径完全一致 |
| `delta.patch` | 与独立执行 `git diff <baseline> <target>` 的输出逐字节一致 |

评审包自足，冻结范围明确，正式记录位置已预先定义。未发现使判定标准不确定的 Current Truth 冲突。

## 2. Review Scope

### Core Acceptance Concerns

按冻结 `criteria.md` 四项标准评审：

1. ADD 与轻量 ATAM 在 C01、C02、C04、C05 中的适用性、需求驱动、权衡依据、风险比例及证据追溯。
2. 已批准的正常产品功能可达性、必要拒绝、最小有效处置及正确批准权，不弱化强制保护。
3. C03 实现、C04 独立判定及 C05 双向验证的一致性。
4. 变更范围、直接回归、适用 LOCKED Invariant、模板与链接、规则路由、事实所有权及候选发布边界。

### Knowledge Loading

从冻结 Git 对象读取 `AI_START_HERE.md`，按 `GOVERNANCE_ROUTER.yaml` 及 Engineering、Sessions、Assurance、Testing 对应路由选择适用权威来源。

重点核验需求与追溯、架构与设计、实现与验证、C04 判定、角色简报、NFR/ADR/架构评审模板、保障政策、授权与独立性合同、Non-Regression Contract 及既有升级 Manifest。对直接前代 CR-GOV-011 的正式评审记录执行定向回归核对。

未发现影响本轮正式判定的规则缺口。未继承实施者私有推理，未将实施者自检结论作为接受依据。

### Explicit Exclusions

- 未变更的历史治理主题及无直接关联的历史评审。
- 不适用的可选 APLS、PLC/MCU Profile 和其他可选集成。
- 实际产品代码、PLC/设备联调、现场测试及生产验收。
- 无关未跟踪文件。
- 下游项目采用、正式版本更新、发布操作和远程操作。

版本、Manifest 与发布元数据仅核对是否保持候选阶段要求的原有状态，不评审后续发布方案。以上排除项不豁免与本轮接受直接相关的必要规则、授权或证据。

## 3. Current Change Validation

### 3.1 ADD 与轻量 ATAM

**结果：PASS**

独立核验：

- `REQUIREMENTS_AND_TRACEABILITY.md` §6.3 从已批准功能、质量属性及约束识别 Architecture Drivers；六要素质量场景复用现有需求 ID 和追溯关系，没有引入通用产品需求或未经批准的阈值。
- `ARCHITECTURE_AND_DESIGN.md` §8.1 将 ADD 落实为驱动因素识别、设计概念比较、模块职责和接口分配、风险与验证依据，以及适用递归细化。普通低风险变化复用既有架构，不要求回溯重做。
- §8.2 适当纳入 ATAM 的质量场景、敏感点、权衡点、风险与证据，并明确区分推断、估计和已验证结果。
- 硬性安全、权限、合规、数据完整性和批准阈值不可通过其他质量属性得分抵消。需要改变产品要求或接受重大风险的事项仍由正确 Owner 裁定。
- NFR、ADR 和架构评审模板复用既有记录；不要求新增强制产物、固定场景数量、评分公式、完整会议或独立 Gate。
- C01 和 C05 通过既有需求及测试路由获取权威规则，C02 和 C04 Role Brief 的新增引用与其职责一致。

该变化符合风险比例和最小充分治理，不构成对已有架构的无条件重新设计。

### 3.2 最小必要产品拦截

**结果：PASS**

`ARCHITECTURE_AND_DESIGN.md` §§12.2–12.2.1 保留既有 `MANDATORY`、`TECHNICAL_LIMITATION`、`RECOMMENDATION`、`ASSUMPTION` 分类，并在此基础上明确五类处置适用边界：

- `ALLOW`：在批准条件、权限及适用不变量均满足时允许操作。
- `WARN`：非阻断提示，不转化为未经批准的强制确认。
- `RECOVER / DEFER`：仅在批准的响应语义与安全边界内恢复或延后。
- `CONFIRM`：具有批准依据且能够实际控制风险的必要确认。
- `BLOCK`：适用强制要求、真实必要技术前提或其他措施无法控制的已批准风险要求拒绝时，阻断受影响动作。

核验上述处置没有改变已有产品权限、AI 工作权限、调试权限、正式审批权或强制安全边界。

对于已批准产品行为的变化，§12.2 的项目负责人事前裁决及正式变更要求继续有效。§12.2.1 明确禁止以改善可用性为由默认放行不具备必要权限、安全状态或关键完整性证据的操作。

已上线的疑似过度限制仍通过 C06 区分实现缺陷与正式变更，在已有授权和批准语义内整改。未发现以反过度限制为由擅自扩大用户权限或取消必要保护的授权漏洞。

### 3.3 C03、C04 与 C05 的执行一致性

**结果：PASS**

- `IMPLEMENTATION_CI_AND_VALIDATION.md` §15 的新增内容要求 C03 实现既有合法路径，同时保留必要保护，不得将诊断失败、非关键依赖缺失、建议或临时开发限制泛化为产品全局禁用。
- `CURRENT_TRUTH_AUTHORITY_AND_REVIEW.md` §38.7.3 和 C04 Role Brief 要求独立核对适用的风险、权衡及允许和拒绝路径。原有 Readiness、Finding、Advisory、Severity 和二元 Gate Decision 保持不变。
- `AI_TESTING_GOVERNANCE_RULES.md` §2 要求在实际交付条件下核验合法操作确实完成及必要拒绝仍有效，复用现有证据，并按真实需求和风险决定必要回归。
- 对暂存、延后、降级或异步受理，验收依据仍为已批准的响应承诺，不能以中间状态冒充实际生效。
- ADD/ATAM 中需要验证的关键预测仍需具有合法测试来源；推断或模拟结果不能替代其未覆盖的真实验收证据。

没有新增超出批准范围的测试门、自动全量重测或无依据的成功判定。

### 3.4 独立规则场景推演

以下为 C04 对冻结规则的解释与一致性核验，并非实际产品运行测试。

| 场景 | 独立核验 |
|---|---|
| 用户有权修改普通参数，且非关键报表服务不可用 | 产品允许该合法操作继续，局部提示或记录故障；不得无依据全局禁用。符合。 |
| 用户请求越权操作，或必要安全状态证据缺失 | 必须拒绝受影响动作，用户确认不得绕过硬约束。符合。 |
| 已批准行为要求提供风险提示，AI 拟增加强制勾选或禁止提交 | 没有批准依据不得增加阻断；C03 保留合法路径，C04 可将实质违规认定为 Finding，C05 核验实际完成。符合。 |
| 已批准的高影响、不可逆操作需要确认 | 确认控制风险且具备批准依据时适用，不要求无理由重复确认。符合。 |
| 已批准的异步操作仅承诺受理 | 受理证据只证明受理；如果另外承诺实际生效，必须获取生效证据。符合。 |
| 有唯一业务键约束的写入请求实际成功，但响应丢失 | ADD 应追溯数据完整性驱动；ATAM 应分析重复副作用、查询与幂等方案取舍；§12.4 禁止在结果未知且存在重复副作用风险时盲目重试；C05 依据实际合同及风险验证，不以模拟代替生产证据。符合。 |

上述推演没有建立新产品需求，没有改变批准阈值，也没有将任何案例标记为已经完成产品验收。

### 3.5 范围、引用与候选版本边界

**结果：PASS**

独立 Git 差异确认本轮修改 11 个既有文件，新增 1 个 CR 记录：

- C02/C04 Role Brief；
- 需求、架构、实现、独立评审及测试权威规则；
- NFR、ADR 与架构评审模板；
- `CHANGELOG.md`；
- CR-GOV-012 变更记录。

没有修改执行合同、Router、角色枚举、Guard 定义、验证器、版本身份或 `UPGRADE_MANIFEST.yaml`。

核对新增内部 Markdown 引用的目标文件及标题锚点，未发现缺失或错指。C02/C04 简报、模板和实施验证规则与对应规范 Authority 一致，未形成需要重复维护的当前事实 Owner。

外部 SEI 链接属于方法参考，不作为本轮强制治理判定来源；未进行外部网站可用性验证。

`CHANGELOG.md` 将变化列为 Unreleased；冻结候选中的 CR 记录明确后续正式发布时才更新版本身份和升级 Manifest。现有 v0.3.1 正式版本身份保持不变，符合本轮候选边界。

### 3.6 机械检查

```text
git diff --check f0db92e146a3905c0602d78690aab787b3eb8084 dbbaf41765d1c98a36b9bd61da96409daa8e2fec
EXIT_CODE: 0

CHANGED_PATHS: MATCH
DELTA_PATCH: EXACT_MATCH
INTERNAL_MARKDOWN_REFERENCE_CHECK: PASS
```

本次不包含产品正式 SRS Baseline 或实例化追溯关系的修改，仅增加治理规则和模板说明。因此不运行产品需求实例的 Traceability Validator，也不据此宣称实际产品 Traceability Gate 已闭合。

没有新增或者修改可执行代码、测试工具、构建流程或运行机制。对于本次文本治理语义，独立规则核验、场景推演、Git 对象校验及现有非回退 Guard 已构成必要的最小充分验证；无需额外产品实验、原型或完整产品测试套件。

## 4. Non-Regression Validation

核对 `NON_REGRESSION_CONTRACT.yaml`、`NON_REGRESSION_CONTROL.md` 及本轮实际差异。

本次直接影响 C04 接受规则和架构评审模板，定向核验以下保护：

- `NRC-FWK-002`：已关闭 Finding 不原地重新打开；复发使用新 ID 与 `REGRESSION_OF`。
- `NRC-FWK-004`：保留当前变化与非回退验证两个证据维度，正式 Gate Decision 仍仅允许 `PASS / CHANGES_REQUESTED`。

此外核对授权、任务终态及替代链相关规则和 Guard 定义均未被本轮修改。既有验证器只提供全 Contract 执行入口，故使用其原有只读命令执行一次机械检查；这不构成全仓历史语义重审。

```text
REGRESSION_GUARD_COMMAND:
PYTHONDONTWRITEBYTECODE=1 python3 -B 09_quality/non_regression/validate_non_regression.py

EXACT_TARGET: dbbaf41765d1c98a36b9bd61da96409daa8e2fec
LOCKED_INVARIANTS_CHECKED: 5
GUARDS_EXECUTED: 22
REGRESSION_GUARD_EXIT_CODE: 0
REGRESSION_GUARD_RESULT: PASS
```

全部 Guard 通过。直接适用的 Finding 历史保护及正式 C04 双维度证据、二元结论均得到确认。未出现 LOCKED 声明、Guard、适用条件或判定标准弱化。

对直接前代 `C04-GOV-011-v0.3.1-incremental.md` 所保护的产品限制依据、实际交付条件、正确批准权及必要保护进行语义核验，相关要求保持有效。该前代评审无 Open Finding，本轮不涉及既有 Finding 的关闭复审。

```text
APPLICABLE_NON_REGRESSION_INVARIANTS: NRC-FWK-002, NRC-FWK-004
PRIOR_CLOSED_FINDINGS_STATUS: NOT_APPLICABLE
CURRENT_CHANGE_VALIDATION: PASS
NON_REGRESSION_VALIDATION: PASS
```

## 5. Finding Summary

```text
OPEN_IN_SCOPE_FINDINGS: 0
S0: 0
S1: 0
S2: 0
S3: 0
ADVISORIES: 0
```

未发现与冻结任务及正式接受条件直接相关、足以阻止当前 Target 被接受的缺陷、遗漏、矛盾或不可接受风险。

本轮没有需要另行登记的非阻断 Advisory，没有需要关闭的 Finding，也没有需由本 Session 裁定的 Exception 或 Risk Acceptance。

## 6. Post-Review Target Status

```text
PRE_REVIEW_HEAD: dbbaf41765d1c98a36b9bd61da96409daa8e2fec
POST_REVIEW_HEAD: dbbaf41765d1c98a36b9bd61da96409daa8e2fec
POST_REVIEW_TREE: 30cc1459643a55535d7f6067f598a5d50e55e92c

PRE_REVIEW_TRACKED_WORKTREE_AND_INDEX: CLEAN
POST_REVIEW_TRACKED_WORKTREE_AND_INDEX: CLEAN

git diff --quiet HEAD --: EXIT_CODE_0
git diff --cached --quiet HEAD --: EXIT_CODE_0

TARGET_MODIFIED_BY_REVIEWER: NO
FILE_WRITES_BY_REVIEWER: NONE
GIT_MUTATION: NONE
REMOTE_MUTATION: NONE
REMEDIATION_PERFORMED: NO
```

评审前后的精确 Target 和已跟踪工作树、索引状态一致。评审记录以完整 Markdown 返回 C00，由 Caller 执行预定位置的原样归档及归档保真核验。

## 7. Formal Decision

```text
REVIEW_READINESS: READY
ALL_APPLICABLE_MANDATORY_CHECKS_COMPLETED: YES
REQUIRED_EVIDENCE_COMPLETE: YES
ALL_APPLICABLE_EXCEPTIONS_APPROVED_BY_CORRECT_OWNER: NOT_APPLICABLE
CURRENT_CHANGE_VALIDATION: PASS
NON_REGRESSION_VALIDATION: PASS
OPEN_IN_SCOPE_FINDINGS: 0
FORMAL_DECISION: PASS
HUMAN_DECISION_REQUIRED_FOR_CURRENT_REVIEW: NO
```

**Decision Basis：** 冻结 Target 满足 CR-GOV-012 四项接受条件。ADD 与轻量 ATAM 适用边界明确；最小必要产品拦截保护正常合法操作并保留必要拒绝；C03、C04、C05 的执行与证据要求一致；本轮没有引入未经批准的需求、阈值、权限扩张或新的正式 Gate。适用非回退检查及机械校验通过。

本结论仅适用于精确候选 Commit `dbbaf41765d1c98a36b9bd61da96409daa8e2fec`。不自动覆盖任何后代 Commit，不构成正式版本发布授权、Formal Seal、Baseline Adoption、下游采用或真实产品验收结论。

正式独立 C04 本轮评审结束。
